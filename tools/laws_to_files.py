#!/usr/bin/env python3
"""Write the law data as plain files agents can read like code.

Reads data/sections/*.jsonl (and amendment text in data/sources/) and writes:

  data/registry/index.json          id -> path, citation, title, status (the featured sections)
  data/registry/places.json         place id -> name, level, parent place
  data/sparse-checkout.txt          what the recommended clone leaves out
  <code folder>/README.md           table of contents for one code
  <code folder>/<section>.md        one file per section, text verbatim
  <Cherry Hill>/laws/amendments/    text of later amending ordinances

Code folders come from data/registry/codes.tsv (tools/paths.py code_dir), e.g. us-nj/statutes ->
united-states/states/new-jersey/laws/statutes. Re-running it rewrites the folders it writes from the
data (NJ statutes 40-55d/, Cherry Hill zoning/ and amendments/), so fix text in the ingest step or in
the law file through a reviewed pull request, not both.

Other layers write their own code folders and are left alone: the national layer (data/ingest/
us_national.py), the New Jersey layer (data/ingest/nj_laws.py), the D.C. Code (dc_code.py) and LOCUS
(locus_local.py). Their section files are picked up from their front matter, so index.json and the
README of a code both share (the NJ statutes README) cover everything. Place homepages are
tools/build_places.py's.

Usage: python3 tools/laws_to_files.py [--root .]
"""
import argparse
import collections
import json
import os
import re
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pdlib as P  # noqa: E402
import paths  # noqa: E402

LEVEL_ORDER = {"national": 0, "state": 1, "county": 2, "local": 3}

FRONT_KEYS = ["id", "citation", "title", "place", "code", "article", "as_of", "status", "amended_by", "source"]


def slug_section(section):
    """'40:55D-1' -> '40-55D-1'; '202' -> '202'. Safe on every OS."""
    return re.sub(r"[^A-Za-z0-9.-]+", "-", section).strip("-")


def yaml_scalar(v):
    s = str(v)
    if s == "" or re.search(r"[:#\[\]{}&*!|>'\"%@`,]|^\s|\s$", s):
        return json.dumps(s, ensure_ascii=False)
    return s


def front_matter(d):
    out = ["---"]
    for k in FRONT_KEYS:
        if k not in d or d[k] in (None, "", []):
            continue
        v = d[k]
        if isinstance(v, list):
            out.append(f"{k}:")
            out.extend(f"  - {yaml_scalar(x)}" for x in v)
        else:
            out.append(f"{k}: {yaml_scalar(v)}")
    out.append("---")
    return "\n".join(out)


def clean_text(t):
    # Keep the words verbatim; only trim trailing spaces on each line and
    # collapse runs of 3+ blank lines, so diffs stay readable.
    lines = [ln.rstrip() for ln in t.replace("\r\n", "\n").split("\n")]
    t = "\n".join(lines).strip("\n")
    return re.sub(r"\n{3,}", "\n\n", t)


def section_folder(root, code_id, sec):
    """The code's folder; NJ statutes go one level deeper by chapter (40:55D -> 40-55d)."""
    base = paths.code_dir(code_id, root)
    if not base:
        sys.exit(f"{code_id}: not a code in {paths.CODES_TSV}; add it with data/ingest/build_registry.py")
    folder = os.path.join(root, base)
    if code_id == "us-nj/statutes":
        folder = os.path.join(folder, sec.split("-")[0].replace(":", "-").lower())
    return folder


def edition_free(text):
    return re.sub(r"^(as_of|source): .*$", "", text, flags=re.M)


def load_jsonl(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    args = ap.parse_args()
    root = os.path.abspath(args.root)
    src_dir = os.path.join(root, "data", "sections")
    amend_dir = os.path.join(root, paths.code_dir("us-nj-cherry-hill/amendments", root))
    # Code folders other layers write (every code in the registry except LOCUS's), scanned for featured sections.
    # Not here: LOCUS codes, and the states data/ingest/state_code.py loads, which it lists itself.
    own = os.path.join(root, "data", "ingest", "states")
    state_files = {f[:2] for f in (os.listdir(own) if os.path.isdir(own) else []) if re.fullmatch(r"[a-z]{2}\.json", f)}
    law_dirs = sorted({os.path.join(root, c["folder"]) for c in paths.codes(root).values()
                       if c.get("source") != "locus" and c["place"][3:] not in state_files})

    # Rewrite only the folders this script builds from data/sections; other layers' files stay.
    own_folders = {amend_dir}
    for name in sorted(os.listdir(src_dir)):
        if name.endswith(".jsonl"):
            for r in load_jsonl(os.path.join(src_dir, name)):
                own_folders.add(section_folder(root, r["code"]["id"], r["section"]))
    prev = {}   # a section whose words did not change keeps its old as_of and source (smaller refresh diffs)
    for folder in own_folders:
        if os.path.isdir(folder):
            for fn in os.listdir(folder):
                if fn.endswith(".md") and fn != "README.md":
                    prev[os.path.join(folder, fn)] = P.read(os.path.join(folder, fn))
            shutil.rmtree(folder)

    index = []
    codes = collections.OrderedDict()
    places = collections.OrderedDict()
    written = set()   # files this script writes; every other section file under laws/ is another layer's

    for name in sorted(os.listdir(src_dir)):
        if not name.endswith(".jsonl"):
            continue
        rows = load_jsonl(os.path.join(src_dir, name))
        # Group units into sections, keeping source order.
        sections = collections.OrderedDict()
        for r in rows:
            code_id = r["code"]["id"]
            sec_key = (code_id, r["section"])
            sections.setdefault(sec_key, []).append(r)

        for (code_id, sec), units in sections.items():
            first = units[0]
            place = first["jurisdiction"]["id"]
            code = first["code"]
            places.setdefault(place, first["jurisdiction"])
            code_short = code_id.split("/", 1)[1] if "/" in code_id else code_id
            folder = section_folder(root, code_id, sec)
            os.makedirs(folder, exist_ok=True)
            fname = slug_section(sec) + ".md"
            rel = os.path.relpath(os.path.join(folder, fname), root)

            sec_id = f"{code_id}/{sec}"
            title = first.get("section_title") or re.sub(r"\s*\(part \d+ of \d+\)$", "", first.get("title") or "")
            article = first["path"][0] if len(first["path"]) >= 2 else None
            if code_id == "us-nj/statutes":
                article = first["path"][1] if len(first["path"]) > 2 else None
            amended = []
            for u in units:
                for a in u.get("amended_by") or []:
                    o = a.get("ordinance")
                    if o and o not in amended:
                        amended.append(o)
            status = "amended_after_source" if any(u["status"] == "amended_after_source" for u in units) else "as_of_source"
            raw_cite = first.get("citation_full") or first.get("citation") or ""
            prefix = raw_cite.split("§")[0].strip() if "§" in raw_cite else ""
            citation = f"{prefix} § {sec}".strip() if "§" in raw_cite else re.sub(r"/.*$", "", raw_cite) or sec
            if "§" not in raw_cite:
                citation = re.sub(r"\s*\(part \d+ of \d+\)$", "", raw_cite)
            fm = {
                "id": sec_id,
                "citation": citation,
                "title": title,
                "place": place,
                "code": code_id,
                "article": article,
                "as_of": code.get("as_of"),
                "status": status,
                "amended_by": amended,
                "source": first["source"]["url"],
            }

            heading = (f"§ {sec}" if "§" in raw_cite else sec) + f". {title}"
            body = [front_matter(fm), "", f"# {heading}", ""]
            if status == "amended_after_source":
                links = ", ".join(f"[Ordinance {o}](../amendments/{o}.md)" for o in amended) if place == "us-nj-cherry-hill" else ", ".join(amended)
                body += [
                    f"> **Out of date in part.** This section was changed after the {code.get('as_of')} edition by {links}.",
                    "> The text below is the edition text. Check the amendment before relying on it.",
                    "",
                ]
            if first.get("history"):
                body += [f"*History:* {first['history']}", ""]
            for u in units:
                body += [clean_text(u["text"]), ""]
            text = "\n".join(body).rstrip() + "\n"
            old = prev.get(os.path.join(root, rel))
            if old is not None and edition_free(old) == edition_free(text):
                text = old
            with open(os.path.join(root, rel), "w", encoding="utf-8") as f:
                f.write(text)
            written.add(os.path.join(root, rel))

            entry = {
                "id": sec_id,
                "path": rel,
                "citation": citation,
                "title": title,
                "place": place,
                "code": code_id,
                "article": article,
                "status": status,
                "words": sum(u.get("word_count") or 0 for u in units),
            }
            index.append(entry)
            codes.setdefault(code_id, {"code": code, "place": first["jurisdiction"], "folder": paths.code_dir(code_id, root), "sections": []})["sections"].append(entry)

    # Amending ordinances (Cherry Hill) as readable files.
    amend_path = os.path.join(root, "data", "sources", "us-nj-cherry-hill-zoning-amendments.jsonl")
    amendments = []
    if os.path.exists(amend_path):
        adir = amend_dir
        os.makedirs(adir, exist_ok=True)
        for a in load_jsonl(amend_path):
            o = a["ordinance"]
            fm = ["---", f"id: {a['id']}", f"title: {yaml_scalar(a['title'])}", "amends:"]
            fm += [f"  - {x}" for x in a.get("amends", [])]
            fm += [f"source: {a['source']['url'] if isinstance(a.get('source'), dict) else a.get('source')}", "---"]
            note = a.get("note") or ""
            text = clean_text(a["text"])
            body = "\n".join(fm) + f"\n\n# {a['title']}\n\n"
            if note:
                body += f"> {note}\n\n"
            body += text + "\n"
            with open(os.path.join(adir, f"{o}.md"), "w", encoding="utf-8") as f:
                f.write(body)
            amendments.append((o, a["title"], a.get("amends", [])))

    data_order = {e["id"]: i for i, e in enumerate(index)}
    # Section files that other layers wrote (the national layer, the rest of the NJ statutes, the D.C. Code),
    # read from their front matter. LOCUS codes keep their own toc.tsv (data/ingest/locus_local.py).
    scanned = []
    for tdir in law_dirs:
        if not os.path.isdir(tdir):
            continue
        for dp, _, fns in os.walk(tdir):
            for fn in fns:
                path = os.path.join(dp, fn)
                if not fn.endswith(".md") or fn in ("README.md", "MAP.md", "CHAPTERS.md") or path in written:
                    continue
                with open(path, encoding="utf-8") as f:
                    head = f.read(4096)
                end = head.find("\n---", 4)
                if end > 0 and re.search(r"^index: toc$", head[:end], re.M):
                    continue   # a section of a full code: listed in its code's toc.tsv, not in index.json
                fm, body = P.split_front_matter(head if end > 0 and len(head) < 4096 else P.read(path))
                if not fm or not fm.get("id") or not fm.get("code") or not fm.get("place"):
                    continue
                words = int(fm["words"]) if str(fm.get("words", "")).isdigit() else len(body.split())
                scanned.append({
                    "id": fm["id"],
                    "path": os.path.relpath(path, root),
                    "citation": fm.get("citation") or fm["id"],
                    "title": fm.get("title") or "",
                    "place": fm["place"],
                    "code": fm["code"],
                    "article": fm.get("article") or None,
                    "status": fm.get("status") or "as_of_source",
                    "words": words,
                })
    index += scanned
    ids = collections.Counter(e["id"] for e in index)
    dupes = [i for i, n in ids.items() if n > 1]
    if dupes:
        sys.exit(f"duplicate section ids: {dupes[:5]}")

    def natural(s):
        return [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", str(s))]

    def code_key(code):
        kind = code.split("/")[1] if "/" in code else code
        rank = {"constitution": 0, "usc": 1, "statutes": 1, "cfr": 2}.get(kind, 3)
        return (rank, natural(code))

    def section_key(e):
        tail = e["id"][len(e["code"]) + 1:]
        if e["code"].endswith("/constitution"):
            return ({"preamble": 0, "pmbl": 0, "art": 1, "amend": 2}.get(tail.split("-")[0], 3), natural(tail))
        return (0, natural(tail))

    # A code built only from data/sections keeps the source order; a code other layers add to
    # (us-nj/statutes) is sorted by section number.
    for e in scanned:
        if e["code"] in codes:
            codes[e["code"]]["sections"].append(e)
    mixed = {c for c, v in codes.items() if any(x["id"] not in data_order for x in v["sections"])}
    for c in mixed:
        codes[c]["sections"].sort(key=section_key)

    # Per-code table of contents for the codes built here (with any sections other layers add).
    for code_id, c in codes.items():
        lines = [f"# {c['code']['title']}", ""]
        if code_id in mixed:
            lines += ["Selected acts of the code, grouped by act, in section order. The place's README lists them by topic.", ""]
        elif c["code"].get("part"):
            lines += [c["code"]["part"], ""]
        lines += [
            f"Place: {c['place']['display']} (`{c['place']['id']}`). Code id: `{code_id}`. Edition: {c['code'].get('as_of')}.",
            "",
        ]
        if c["code"].get("as_of_note"):
            lines += [c["code"]["as_of_note"], ""]
        if os.path.exists(os.path.join(root, c["folder"], "toc.tsv")):
            more = "[CHAPTERS.md](CHAPTERS.md) lists every chapter and " if os.path.exists(os.path.join(root, c["folder"], "CHAPTERS.md")) else ""
            lines += [f"The whole code is in this folder: {more}[toc.tsv](toc.tsv) lists every section with its id and file. "
                      "This page lists only the featured acts.", ""]
        if any(s["status"] == "amended_after_source" for s in c["sections"]):
            lines += ["Sections marked ⚠ were changed after this edition; see the amendment linked inside the file.", ""]
        cur_article = None
        for s in c["sections"]:
            if s["article"] != cur_article:
                cur_article = s["article"]
                lines += ["", f"## {cur_article or 'Sections'}", ""]
            rel = os.path.relpath(os.path.join(root, s["path"]), os.path.join(root, c["folder"]))
            mark = " ⚠" if s["status"] == "amended_after_source" else ""
            lines.append(f"- [{s['citation']}. {s['title']}]({rel}){mark} · {s['words']:,} words")
        text = re.sub(r"\n{3,}", "\n\n", "\n".join(lines)).rstrip() + "\n"
        with open(os.path.join(root, c["folder"], "README.md"), "w", encoding="utf-8") as f:
            f.write(text)

    # Full codes (the whole US Code, the eCFR, the court rules, the NJ statutes, the D.C. Code) list every
    # section in the toc.tsv of their folders; sections outside the featured acts are not in index.json.
    # toc.tsv paths are relative to its folder; here they are made relative to the repo root.
    full = collections.OrderedDict()   # code id -> rows
    for tdir in law_dirs:
        for dp, dns, fns in os.walk(tdir):
            dns.sort()
            if "toc.tsv" in fns:
                rows = list(P.read_toc(os.path.join(dp, "toc.tsv")))
                reld = os.path.relpath(dp, root).replace(os.sep, "/")
                for r in rows:
                    r["path"] = f"{reld}/{r['path']}"
                if rows:
                    full[rows[0]["code"]] = rows
    toc_places = {r["place"] for rows in full.values() for r in rows}

    level_of = {pid: LEVEL_ORDER.get(str(j.get("level", "")).lower(), 3 if j.get("county") else 1) for pid, j in places.items()}
    level_of.setdefault("us", 0)
    index.sort(key=lambda e: (level_of.get(e["place"], 1), e["place"], code_key(e["code"]),
                              (0, data_order[e["id"]]) if e["code"] not in mixed and e["id"] in data_order
                              else (1, section_key(e))))

    with open(os.path.join(root, paths.INDEX_JSON), "w", encoding="utf-8") as f:
        json.dump(index, f, ensure_ascii=False, indent=1)
        f.write("\n")

    # Places and their level, so the leaderboard can filter town / county / state / national.
    level_map = {"city": "local", "town": "local", "township": "local", "village": "local", "borough": "local",
                 "county": "county", "state": "state", "country": "national", "national": "national"}
    # Each place points to the place that contains it (town -> county -> state -> nation), so the
    # site can show a town's proposals under its county and state too.
    rows = collections.OrderedDict()

    def put(pid, name, level, parent, has_laws=False):
        r = rows.setdefault(pid, {"id": pid, "name": name, "level": level, "parent": parent, "has_laws": False})
        if has_laws:  # a place with its own laws names itself; others only fill in a placeholder
            r.update(name=name, level=level, parent=parent, has_laws=True)

    put("us", "United States", "national", None, has_laws=any(e["place"] == "us" for e in index))
    if "us-dc" in toc_places:   # the D.C. Code (data/ingest/dc_code.py): D.C. sits at state level
        put("us-dc", "District of Columbia", "state", "us", has_laws=True)
    for pid, j in places.items():
        level = level_map.get(str(j.get("level", "")).lower(), "local")
        st = str(j.get("state") or "").lower()
        state_id = f"us-{st}" if st else "us"
        parent = "us"
        if level == "local":
            parent = state_id
            if j.get("county"):
                county_id = f"{state_id}-{re.sub(r'[^a-z0-9]+', '-', j['county'].lower()).strip('-')}-county"
                put(county_id, f"{j['county']} County, {j.get('state')}", "county", state_id)
                parent = county_id
            if state_id not in rows and state_id != "us":
                put(state_id, j.get("state") or state_id, "state", "us")
        elif level == "county":
            parent = state_id
        put(pid, j.get("display") or j.get("name") or pid, level, parent, has_laws=True)
    order = {"national": 0, "state": 1, "county": 2, "local": 3}
    place_rows = sorted(rows.values(), key=lambda r: (order[r["level"]], r["id"]))
    with open(os.path.join(root, "data", "registry", "places.json"), "w", encoding="utf-8") as f:
        json.dump(place_rows, f, ensure_ascii=False, indent=1)
        f.write("\n")

    # The sparse checkout AGENTS.md recommends: everything except LOCUS's code folders and the section folders
    # of the full codes, but with the folders that hold featured sections (index.json) kept.
    sparse, keep, excl = ["/*", "!/united-states/**/laws/*-locus/", "!/united-states/states/*/laws/statutes/*/"], [], collections.OrderedDict()
    for code, rows in full.items():
        base = os.path.dirname(rows[0]["path"])
        while base and not os.path.exists(os.path.join(root, base, "toc.tsv")):
            base = os.path.dirname(base)
        depths = {len(os.path.relpath(os.path.dirname(r["path"]), base).split(os.sep)) for r in rows
                  if os.path.dirname(r["path"]) != base}
        if not depths:
            continue   # sections sit next to the toc (the court rules): small enough to keep
        excl.setdefault((os.path.dirname(base), min(depths)), []).append(base)
        featured = {e["path"] for e in index if e["path"].startswith(base + "/")}
        keep += sorted({f"/{base}/" + "/".join(os.path.relpath(os.path.dirname(pth), base).split(os.sep)[:min(depths)]) + "/"
                        for pth in featured if os.path.dirname(pth) != base})
    for (parent, depth), bases in excl.items():   # one line for a family of codes (every title of the US Code)
        sparse += [f"!/{parent}/*/" + "*/" * depth] if len(bases) > 1 else [f"!/{bases[0]}/" + "*/" * depth]
    with open(os.path.join(root, paths.SPARSE_TXT), "w", encoding="utf-8") as f:
        f.write("\n".join(sparse + keep) + "\n")

    print(f"indexed {len(index):,} sections ({len(scanned):,} from other layers), wrote {len(amendments)} amendments, {len(codes)} codes from data/sections")


if __name__ == "__main__":
    main()
