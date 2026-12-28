#!/usr/bin/env python3
"""Build the two lists everything else is generated from: data/registry/places.tsv and codes.tsv.

places.tsv  one row per place: id, name, level, parent, state, geoid, and `folder`, the place's
            folder in the Atlas+ layout (united-states/states/<state>/counties/<county>/towns/<town>).
codes.tsv   one row per code of law: its id, place, its folder (<place folder>/laws/<code>), its
            source (data/registry/sources.json), its licence and edition.

tools/paths.py reads both: places.tsv to know which folders may hold proposals, codes.tsv to turn a
section id into a folder. tools/sources.py render writes the two pages in sources/. Rebuild after adding places or codes:

    python3 data/ingest/build_registry.py          # writes both lists, prints anything odd
    python3 data/ingest/build_registry.py --check  # fails if the lists are out of date
"""
import fnmatch
import json
import os
import re
import subprocess
import sys
import unicodedata

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(ROOT, "data", "registry")
NATION = "united-states"


def J(*p):
    return os.path.join(ROOT, *p)


_tracked = None


def folder_exists(rel):
    """True if the folder is on disk or tracked by git. A sparse clone (and CI) leaves most code
    folders out of the working tree, but git still knows them."""
    global _tracked
    if os.path.isdir(J(rel)):
        return True
    if _tracked is None:
        _tracked = set()
        try:
            out = subprocess.run(["git", "-C", ROOT, "ls-files", "-z", "--", NATION],
                                 capture_output=True, check=True).stdout.decode("utf-8")
        except (OSError, subprocess.CalledProcessError):
            out = ""
        for f in out.split("\0"):
            d = os.path.dirname(f)
            while d and d not in _tracked:
                _tracked.add(d)
                d = os.path.dirname(d)
    return rel in _tracked


def slug(name):
    s = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode().lower()
    s = s.replace("&", " and ").replace("'", "").replace(".", "")
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def short(name):
    """'Camden County, NJ' -> 'Camden County'; 'Washington city, D.C.' -> 'Washington city'."""
    return re.sub(r",\s*(?:[A-Z]{2}|D\.C\.)$", "", name).strip()


def merge_places(*lists):
    """{id: place} from several places.json lists; a later list wins, except that a place with laws
    is never replaced by a bare entry for it (a state named only as a parent)."""
    out = {}
    for lst in lists:
        for p in lst:
            if p["id"] in out and out[p["id"]].get("has_laws") and not p.get("has_laws"):
                continue
            out[p["id"]] = dict(out.get(p["id"], {}), **p)
    return out


def load_places():
    lists = []
    for rel in (("data", "locus", "places.json"), ("data", "registry", "places.json")):
        with open(J(*rel), encoding="utf-8") as f:
            lists.append(json.load(f))
    return merge_places(*lists)


def tree(places):
    """{place id: folder} for places given as {id: {"name", "level", "parent"}}. The one rule for
    where a place lives: united-states/states/<state>/counties/<county>/towns/<town>, names slugged."""
    memo = {}

    def folder(pid, seen=()):
        if pid in memo:
            return memo[pid]
        p = places[pid]
        if pid in seen:
            raise SystemExit(f"cycle in parents at {pid}")
        if p["level"] == "national":
            f = NATION
        else:
            par = folder(p["parent"], seen + (pid,))
            kind = {"state": "states", "county": "counties"}.get(p["level"], "towns")
            f = f"{par}/{kind}/{slug(p['name'] if p['level'] == 'state' else short(p['name']))}"
        memo[pid] = f
        return f
    return {pid: folder(pid) for pid in places}


def code_folder(place_folder, place_level):
    """Where a LOCUS code sits inside its place's folder."""
    return place_folder + "/laws/" + ("county-code-locus" if place_level == "county" else "city-code-locus")


def build():
    places = load_places()
    with open(J("data", "locus", "index.json"), encoding="utf-8") as f:
        local = {e["id"]: e for e in json.load(f)}
    problems = []
    folders = tree(places)

    rows, by_folder = [], {}
    for pid in sorted(places):
        p = places[pid]
        f = folders[pid]
        if f in by_folder:
            problems.append(f"two places share {f}: {by_folder[f]} and {pid}")
        by_folder[f] = pid
        state = pid[3:5] if p["level"] != "national" else ""
        geoid = local.get(pid, {}).get("geoid", "")
        rows.append([pid, p["name"], p["level"], p.get("parent") or "", state, geoid, f])
    multi = [e["id"] for e in local.values() if len(e.get("counties") or []) > 1]
    under_state = [r[0] for r in rows if r[2] == "local" and places[r[3]]["level"] == "state"]

    with open(J("data", "registry", "sources.json"), encoding="utf-8") as f:
        sources = json.load(f)["sources"]

    def covers(c, folder_):
        f = folder_.rstrip("/") + "/"
        if any(ch in c for ch in "*?["):
            return fnmatch.fnmatchcase(f, c)   # fnmatch's * also crosses "/", which ** relies on
        return f.startswith(c)

    def source_for(folder_):
        best = None
        for s in sources:
            for c in s.get("covers", []):
                if covers(c, folder_) and (not best or len(c) > len(best[1])):
                    best = (s, c)
        return best[0] if best else None

    with open(J("data", "ingest", "corpora.json"), encoding="utf-8") as f:
        corpora = json.load(f)
    terms = {f"{st}-statutes": corpora["datasets"][x["from"]]["license"].replace(" ", "-") for st, x in corpora["states"].items()}

    def licence(s):
        if s and s["id"] == "locus":
            return "CC-BY-NC-4.0"
        return terms.get(s["id"], "public-domain") if s else "public-domain"

    codes = []

    def add(code, place, name):
        folder_ = places_folder[place] + "/laws/" + code.split("/", 1)[1].replace("/", "-")
        s = source_for(folder_)
        codes.append([code, place, name, folder_, s["id"] if s else "", licence(s),
                      str(s.get("edition", "")) if s else ""])

    places_folder = {r[0]: r[6] for r in rows}
    add("us/constitution", "us", "Constitution of the United States")
    add("us/usc", "us", "United States Code")
    add("us/cfr", "us", "Code of Federal Regulations")
    add("us/rules", "us", "Federal court rules")
    add("us-nj/constitution", "us-nj", "New Jersey Constitution")
    add("us-nj/statutes", "us-nj", "New Jersey Statutes")
    add("us-dc/code", "us-dc", "D.C. Code")
    add("us-nj-cherry-hill/zoning", "us-nj-cherry-hill", "Cherry Hill Township Zoning Ordinance")
    add("us-nj-cherry-hill/amendments", "us-nj-cherry-hill", "Cherry Hill zoning amendments")
    states = {st: {"statutes": x["name"]} for st, x in corpora["states"].items()}      # taken from an open collection
    own = J("data", "ingest", "states")
    for f in os.listdir(own) if os.path.isdir(own) else []:                            # or loaded from the official site
        if re.fullmatch(r"[a-z]{2}\.json", f):
            with open(J("data", "ingest", "states", f), encoding="utf-8") as h:
                states[f[:2]] = {kind: x["name"] for kind, x in json.load(h)["codes"].items()}
    for st in sorted(states):
        for kind in sorted(states[st]):
            if os.path.isfile(J(places_folder[f"us-{st}"], "laws", kind, "README.md")):
                add(f"us-{st}/{kind}", f"us-{st}", states[st][kind])
    for pid in sorted(local):
        e = local[pid]
        folder_ = code_folder(places_folder[pid], places[pid]["level"])
        if e.get("folder") != folder_:
            problems.append(f"{pid}: data/locus/index.json says {e.get('folder')}, the tree says {folder_}")
        s = source_for(folder_)
        codes.append([e["code"], pid, e["name"], folder_, s["id"] if s else "", licence(s), e.get("edition", "")])
    for c in codes:
        if not folder_exists(c[3]):
            problems.append(f"{c[0]}: folder {c[3]} is missing")
    notes = [f"{len(rows):,} places, {len(codes):,} codes",
             f"{len(multi)} codes cover more than one county; each sits under its parent county in places.json",
             f"{len(under_state)} towns have no county and sit directly under their state: {', '.join(under_state[:6])}, …"]
    return rows, codes, problems, notes


def tsv(head, rows):
    for r in rows:
        for v in r:
            if "\t" in str(v) or "\n" in str(v):
                raise SystemExit(f"tab or newline in {r}")
    return "\t".join(head) + "\n" + "".join("\t".join(str(v) for v in r) + "\n" for r in rows)


def main():
    rows, codes, problems, notes = build()
    files = {
        "places.tsv": tsv(["id", "name", "level", "parent", "state", "geoid", "folder"], rows),
        "codes.tsv": tsv(["code", "place", "name", "folder", "source", "licence", "edition"], codes),
    }
    for n in notes:
        print(n)
    for p in problems:
        print("PROBLEM:", p)
    if "--check" in sys.argv:
        stale = [n for n, text in files.items()
                 if not os.path.exists(os.path.join(OUT, n)) or open(os.path.join(OUT, n), encoding="utf-8").read() != text]
        if stale or problems:
            print("Out of date: " + ", ".join(stale) if stale else "", file=sys.stderr)
            sys.exit(1)
        print("Registry is up to date.")
        return
    os.makedirs(OUT, exist_ok=True)
    for n, text in files.items():
        with open(os.path.join(OUT, n), "w", encoding="utf-8") as f:
            f.write(text)
    print(f"Wrote data/registry/places.tsv and codes.tsv")
    if problems:
        sys.exit(1)


if __name__ == "__main__":
    main()
