#!/usr/bin/env python3
"""Where every law in the repo comes from, and whether the source has changed since we copied it.

data/registry/sources.json is the registry: one entry per official source with its publisher, links, licence,
how often it changes, the command that rebuilds it, and how to check it for changes. The build
scripts record what they fetched (edition, date, sha256) with `record`; the two pages in sources/
are written from the registry every time: README.md thanks each source and gives its terms, and
details.md lists every one with its date and how it is refreshed.

  python3 tools/sources.py check [--github-output FILE]   ask each source whether it changed (stdlib only)
  python3 tools/sources.py record <id> key=value ...       a build script notes what it fetched
  python3 tools/sources.py render [--check]                rewrite sources/ (or fail if it is out of date)
  python3 tools/sources.py branch <id>                     the branch a GitHub source is published on today
  python3 tools/sources.py text-hash <constitution.html>   hash of the NJ Constitution's text, not the page

`check` prints one line per source and, with --github-output, writes `changed=<ids>` and
`builds=<scripts>` for .github/workflows/refresh-laws.yml. It never edits anything.
"""
import argparse
import csv
import datetime
import hashlib
import html.parser
import json
import os
import re
import sys
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REGISTRY = os.path.join(ROOT, "data", "registry", "sources.json")
DOC = os.path.join(ROOT, "sources", "details.md")
THANKS = os.path.join(ROOT, "sources", "README.md")
LOCUS = "https://huggingface.co/datasets/LocalLaws/LOCUS-v1"
UA = "law-source-check/1.0 (python urllib)"


def load():
    with open(REGISTRY, encoding="utf-8") as f:
        return json.load(f)


def save(reg):
    with open(REGISTRY, "w", encoding="utf-8") as f:
        json.dump(reg, f, ensure_ascii=False, indent=2)
        f.write("\n")


def get(url, method="GET", timeout=60):
    req = urllib.request.Request(url, method=method, headers={"User-Agent": UA, "Accept-Encoding": "identity"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.headers, (r.read() if method == "GET" else b"")


class _Text(html.parser.HTMLParser):
    """Visible text of headings and paragraphs, one block per element."""

    def __init__(self):
        super().__init__()
        self.blocks, self._buf, self._depth = [], [], 0

    def handle_starttag(self, tag, attrs):
        if tag in ("p", "h1", "h2", "h3", "h4", "li"):
            self._depth += 1
        if tag == "br" and self._depth:
            self._buf.append(" ")

    def handle_endtag(self, tag):
        if tag in ("p", "h1", "h2", "h3", "h4", "li") and self._depth:
            self._depth -= 1
            if not self._depth:
                self.blocks.append(" ".join("".join(self._buf).split()))
                self._buf = []

    def handle_data(self, data):
        if self._depth:
            self._buf.append(data)


def nj_constitution_text(page):
    p = _Text()
    p.feed(page)
    blocks = p.blocks
    start = next((i for i, b in enumerate(blocks) if b.startswith("(Updated Through")), None)
    end = next((i for i, b in enumerate(blocks) if b.startswith("CLE for Legislative")), len(blocks))
    if start is None:
        raise ValueError("no '(Updated Through ...)' heading on the page")
    return "\n".join(blocks[start:end])


# ---------------------------------------------------------------- checks, one per kind of source

def check_uscode(src):
    _, body = get("https://uscode.house.gov/download.html")
    m = re.search(r"xml_uscAll@([^\"']+?)\.zip", body.decode("utf-8", "replace"))
    if not m:
        return "error", "could not find the release point on uscode.house.gov/download/download.shtml"
    now = m.group(1)
    return ("changed", f"new release point {now} (we have {src.get('version')})") if now != src.get("version") \
        else ("same", f"release point {now}")


def check_ecfr(src):
    _, body = get("https://www.ecfr.gov/api/versioner/v1/titles.json")
    titles = {str(t["number"]): t for t in json.loads(body)["titles"]}
    moved = [f"title {t} amended {titles[t]['latest_amended_on']} (we have {d})"
             for t, d in sorted((src.get("titles") or {}).items(), key=lambda x: int(x[0]))
             if t in titles and (titles[t].get("latest_amended_on") or "") > d]
    return ("changed", "; ".join(moved)) if moved else ("same", "no loaded title amended since we fetched it")


def check_last_modified(src):
    headers, _ = get(src["download"], method="HEAD")
    lm = headers.get("Last-Modified", "")
    if not lm:
        return "error", "the server sent no Last-Modified header"
    return ("changed", f"file republished {lm} (we have {src.get('last_modified')})") if lm != src.get("last_modified") \
        else ("same", f"last modified {lm}")


def check_nj_constitution(src):
    _, body = get(src["download"])
    text = nj_constitution_text(body.decode("utf-8", "replace"))
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    head = text.split("\n", 1)[0]
    if digest != src.get("sha256"):
        return "changed", f"the text changed ({head})"
    return "same", head


def check_documents(src):
    _, body = get(src["home"])
    ids = sorted(set(re.findall(r"DocumentCenter/View/(\d+)", body.decode("utf-8", "replace"))), key=int)
    new = [i for i in ids if i not in set(src.get("documents") or [])]
    if new:
        return "changed", "new documents on the page: " + ", ".join(f"https://chnj.gov/DocumentCenter/View/{i}" for i in new)
    return "same", f"{len(ids)} documents, none new"


def check_huggingface(src):
    """A dataset on the Hugging Face Hub: compare the latest commit of its main branch with ours."""
    repo = src["check"]["dataset"]
    _, body = get(f"https://huggingface.co/api/datasets/{repo}")
    info = json.loads(body)
    now, when = info.get("sha", ""), (info.get("lastModified") or "")[:10]
    if not now:
        return "error", "the Hub sent no revision"
    return ("changed", f"new revision {now[:7]} of {repo}, {when} (we have {str(src.get('version'))[:7]})") \
        if now != src.get("version") else ("same", f"revision {now[:7]}, {when}")


def newest_branch(listing, wanted):
    """(branch, commit) for a branch name, from `git ls-remote` output. `<date>` in the name stands for any
    YYYY-MM-DD and picks the latest: the D.C. Council starts a new publication/<date> branch now and then,
    and its default branch can stay on the old one. Its publication/<date>.<date> snapshots don't match."""
    shape = re.compile("refs/heads/(" + re.escape(wanted).replace(re.escape("<date>"), r"\d{4}-\d{2}-\d{2}") + ")")
    found = [(m.group(1), line.split()[0]) for line in listing.splitlines()
             for m in [shape.fullmatch(line.split()[1])] if m]
    if not found:
        raise ValueError(f"no branch named {wanted}")
    return max(found)


def github_branch(src):
    import subprocess
    out = subprocess.run(["git", "ls-remote", "--heads", f"https://github.com/{src['check']['repo']}.git"],
                         capture_output=True, text=True, timeout=120, check=True).stdout
    return newest_branch(out, src["check"]["branch"])


def check_github_commit(src):
    """A public GitHub repository: compare the latest commit of the branch it is published on with ours."""
    branch, now = github_branch(src)
    where = f"{src['check']['repo']}, branch {branch}"
    return ("changed", f"new commit {now[:7]} of {where} (we have {str(src.get('version'))[:7]})") \
        if now != src.get("version") else ("same", f"commit {now[:7]} of {where}")


CHECKS = {"uscode-release": check_uscode, "ecfr-titles": check_ecfr, "last-modified": check_last_modified,
          "nj-constitution-text": check_nj_constitution, "new-documents": check_documents,
          "huggingface-dataset": check_huggingface, "github-commit": check_github_commit}


def cmd_check(args):
    reg = load()
    changed, builds, lines = [], [], []
    for src in reg["sources"]:
        kind = (src.get("check") or {}).get("kind", "manual")
        if kind not in CHECKS:
            state, note = "manual", src.get("check", {}).get("note", "checked by hand")
        else:
            try:
                state, note = CHECKS[kind](src)
            except Exception as e:  # a site being down is not a reason to fail the whole run
                state, note = "error", f"{type(e).__name__}: {e}"
        lines.append(f"{src['id']:<22} {state:<8} {note}")
        if state == "changed":
            changed.append(src["id"])
            if src.get("refresh_build") and src["refresh_build"] not in builds:
                builds.append(src["refresh_build"])
    print("\n".join(lines))
    if args.github_output:
        with open(args.github_output, "a", encoding="utf-8") as f:
            f.write(f"changed={','.join(changed)}\n")
            f.write(f"builds={' '.join(builds)}\n")
            f.write("summary<<EOF_SUMMARY\n" + "\n".join(lines) + "\nEOF_SUMMARY\n")
    return 0


def cmd_record(args):
    reg = load()
    src = next((s for s in reg["sources"] if s["id"] == args.id), None)
    if src is None:
        sys.exit(f"no source {args.id!r} in data/registry/sources.json")
    for kv in args.pairs:
        k, _, v = kv.partition("=")
        if k in ("titles", "documents"):
            v = json.loads(v)
        src[k] = v
    save(reg)
    render(reg)


def anchor(heading):
    """The anchor GitHub gives a markdown heading."""
    return re.sub(r"[^\w\- ]", "", heading.strip().lower()).replace(" ", "-")


def and_list(xs):
    return " and ".join(xs) if len(xs) < 3 else ", ".join(xs[:-1]) + " and " + xs[-1]


def thanks():
    """sources/README.md: who gathered the text, what came from each of them, and that their terms come with it."""
    with open(os.path.join(ROOT, "data", "ingest", "corpora.json"), encoding="utf-8") as f:
        corpora = json.load(f)
    names = {}
    with open(os.path.join(ROOT, "data", "registry", "places.tsv"), encoding="utf-8") as f:
        for r in csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE):
            names[r["id"]] = r["name"]
    with open(os.path.join(ROOT, "data", "registry", "codes.tsv"), encoding="utf-8") as f:
        locus = sum(r["source"] == "locus" for r in csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE))
    states = {key: sorted(names[f"us-{st}"] for st, s in corpora["states"].items() if s["from"] == key) for key in corpora["datasets"]}
    out = ["# Sources and thanks", "",
           "Every law here was gathered by someone else first. Thank you to all of them: this repo is mostly their work.", "",
           "**What you may do.** Use, share and build on everything in this repo for non-commercial purposes, with credit",
           "([CC BY-NC 4.0](../LICENSE)). Each source's own terms carry over to the text that came from it, so where they ask",
           "for something, do that too. Where a source allows more than we do, you can go to it and take the text on its terms.", "",
           "The words of a law belong to everyone (Georgia v. Public.Resource.Org, 590 U.S. 255 (2020)). These terms are about the",
           "collections, the scans and what was added to them.", "",
           "| Thank you to | What came from them | Their terms |", "| --- | --- | --- |",
           f"| [LOCUS]({LOCUS}), by Peskoff, Barrow, Vu and Davenport at UC Berkeley ([paper](https://arxiv.org/abs/2606.19334)) | "
           f"{locus:,} city and county codes | [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) |"]
    big = max(states, key=lambda k: len(states[k]))
    for key, d in corpora["datasets"].items():
        what = f"The statutes of {len(states[key])} states: all but the ones named in this table" if key == big else f"The statutes of {and_list(states[key])}"
        out.append(f"| [{d['name']}]({d['home']}) | {what} | [{d['license']}]({d['license_url']}) |")
    out += ["| The [Office of the Law Revision Counsel](https://uscode.house.gov), the [Office of the Federal Register](https://www.ecfr.gov) and the "
            "[Government Publishing Office](https://www.govinfo.gov) | The U.S. Code, the federal court rules, every federal regulation and the Constitution | Public domain |",
            "| The [New Jersey Legislature](https://njleg.gov), the [Council of the District of Columbia](https://code.dccouncil.gov) and the "
            "[Township of Cherry Hill](https://chnj.gov) | New Jersey's statutes and constitution, the D.C. Code and Cherry Hill's zoning ordinance | Public domain |", "",
            "The collections copied the states' laws from each state's official site, and most sections link to their page there. Thank you as well",
            "to the legislatures and code revisers who publish them.", "",
            "## Credit lines to copy", ""]
    for key, d in corpora["datasets"].items():
        out.append(f"- {d['credit'].replace('cic-code-{st}', 'cic-code repositories')}")
    out += [f"- LOCUS v1.1 (Peskoff, Barrow, Vu and Davenport, UC Berkeley), CC BY-NC 4.0, {LOCUS}",
            "- politics.dev, CC BY-NC 4.0, https://github.com/politics-dev/politics.dev", "",
            "We changed the layout of these texts (folders, section ids, tables of contents), took out website menus, repaired broken letters and",
            "wrote the summaries. The words of each section are as the source had them; where a copy stops early, a line under it says so.", "",
            "## What some states ask", ""]
    for st, s in sorted(corpora["states"].items(), key=lambda kv: names[f"us-{kv[0]}"]):
        if s.get("asks"):
            out.append(f"- **{names[f'us-{st}']}:** {s['asks']}")
    out += ["", "## What we made", "",
            "The tools, the summaries, and every proposal and vote: [CC BY-NC 4.0](../LICENSE). Opening a pull request means you",
            "agree to publish yours under it.", "",
            "[details.md](details.md) lists every source with its date, what it covers and how it is refreshed. `data/registry/codes.tsv` gives the",
            "source and terms of each code. Did we miss someone, or get a credit wrong? Open an issue.", "",
            "<sub>Written by `python3 tools/sources.py render`; edit `data/ingest/corpora.json` or that script, not this page.</sub>"]
    return "\n".join(out) + "\n"


def details(reg):
    out = ["# Every source, with its date", "",
           "Who gathered these texts, and on what terms: [README.md](README.md). This page is written from",
           "`data/registry/sources.json` by `tools/sources.py`; edit that file, not this one.", "",
           "**Keeping it current.** Each week `.github/workflows/refresh-laws.yml` runs `python3 tools/sources.py check`,",
           "rebuilds any source that changed with the command listed below, and opens a pull request for a maintainer",
           "to review. Only sections whose words changed are touched: a section that is the same in the new edition",
           "keeps the `as_of` and `source` of the edition it was first copied from. Anyone can run the same commands",
           "locally (they need `curl`, `python3` and `pip install lxml`; the LOCUS codes need `pip install pyarrow`).", "",
           "| Source | Publisher | Covers | Edition we have | Fetched | Updates |",
           "| --- | --- | --- | --- | --- | --- |"]
    for s in reg["sources"]:
        covers = ", ".join(f"`{c}`" for c in s.get("covers", []))
        out.append(f"| [{s['name']}](#{anchor(s['name'])}) | {s['publisher']} | {covers} | {s.get('edition', '')} | "
                   f"{(s.get('fetched_at') or '')[:10]} | {s.get('updates', '')} |")
    for s in reg["sources"]:
        out += ["", f"## {s['name']}", ""]
        out.append(f"- **Id:** `{s['id']}`")
        out.append(f"- **Publisher:** {s['publisher']}")
        out.append(f"- **Where:** {s['home']}" + (f" (download: {s['download']})" if s.get("download") and s["download"] != s["home"] else ""))
        if s.get("format"):
            out.append(f"- **Format:** {s['format']}")
        out.append(f"- **Covers:** " + ", ".join(f"`{c}`" for c in s.get("covers", [])))
        if s.get("chosen_in"):
            out.append(f"- **What is loaded:** {s['chosen_in']}")
        out.append(f"- **Edition we have:** {s.get('edition', 'unknown')}" + (f", fetched {s['fetched_at'][:10]}" if s.get("fetched_at") else ""))
        if s.get("sha256"):
            out.append(f"- **sha256 of what we fetched:** `{s['sha256']}`" + (f" ({s['sha256_of']})" if s.get("sha256_of") else ""))
        out.append(f"- **How often it changes:** {s.get('updates', 'unknown')}")
        out.append(f"- **How we check:** {s.get('check', {}).get('note', 'by hand')}")
        out.append(f"- **Refresh:** `{s['refresh']}`")
        out.append(f"- **Licence:** {s.get('license', '')}")
        if s.get("notes"):
            out.append(f"- **Notes:** {s['notes']}")
    return "\n".join(out).rstrip() + "\n"


def render(reg=None, check=False):
    stale = []
    for path, text in ((THANKS, thanks()), (DOC, details(reg or load()))):
        old = open(path, encoding="utf-8").read() if os.path.exists(path) else ""
        if old == text:
            continue
        stale.append(os.path.relpath(path, ROOT))
        if not check:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
    if check and stale:
        sys.exit(f"out of date: {', '.join(stale)}; run python3 tools/sources.py render")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check")
    c.add_argument("--github-output")
    r = sub.add_parser("record")
    r.add_argument("id")
    r.add_argument("pairs", nargs="*")
    sub.add_parser("render").add_argument("--check", action="store_true")
    b = sub.add_parser("branch")
    b.add_argument("id")
    t = sub.add_parser("text-hash")
    t.add_argument("html")
    args = ap.parse_args()
    if args.cmd == "check":
        sys.exit(cmd_check(args))
    if args.cmd == "record":
        cmd_record(args)
    elif args.cmd == "render":
        render(check=args.check)
    elif args.cmd == "branch":
        print(github_branch(next(s for s in load()["sources"] if s["id"] == args.id))[0])
    elif args.cmd == "text-hash":
        text = nj_constitution_text(open(args.html, encoding="utf-8").read())
        print(hashlib.sha256(text.encode("utf-8")).hexdigest())


if __name__ == "__main__":
    main()
