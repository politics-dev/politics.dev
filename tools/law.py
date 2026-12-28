#!/usr/bin/env python3
"""Print a section of law exactly as it stands, from its id.

    python3 tools/law.py us-ks-humboldt/code/634
    python3 tools/law.py us/usc/42/1983 us-nj/statutes/40:55D-62     # several at once
    python3 tools/law.py --text us-ks-humboldt/code/634              # only the text, to quote from

Works for every code in the repo, and fetches the section's folder if your sparse clone left it out.
Where one file holds many sections (a state's statutes, a city or county code) it prints only the section
you asked for. Under the text come its citation, how old the copy is and the official page, to cite it by.
tools/find.py finds ids by everyday words. Needs only Python 3 and git.
"""
import argparse
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paths  # noqa: E402
import pdlib as P  # noqa: E402


def section(root, index, sid):
    """(link, heading, text) for a section id, or None. The heading is "" where the file carries its own."""
    if paths.malformed(sid) or not P.SAFE_ID_RE.match(sid):
        return None
    entry = index.get(sid)
    if not entry:
        return None
    path = os.path.join(root, entry["path"])
    if not os.path.exists(path):
        P.ensure_local(root, os.path.dirname(entry["path"]))
    if not os.path.exists(path):
        return None
    with open(path, encoding="utf-8", newline="") as f:
        text = f.read()
    if not entry.get("anchor"):
        return entry["path"], "", P.split_front_matter(text)[1].rstrip("\n")
    found = P.section_blocks(text).get(sid)
    if not found:
        return None
    in_chapter = f'<a name="{sid.rsplit("/", 1)[1]}"></a>' in text
    return entry["path"] + (f"#{sid.rsplit('/', 1)[1]}" if in_chapter else ""), found[0], found[1]


def cite(root, index, sid):
    """How to cite a section: "<citation>. <how old the copy is>. <official page>", as far as its file says."""
    entry = index.get(sid)
    with open(os.path.join(root, entry["path"]), encoding="utf-8") as f:
        text = f.read()
    front = P.split_front_matter(text)[0] or {}
    page = re.search(r"^<sub>\[" + re.escape(sid) + r"\]\([^)]*\) \u00b7 \[official page\]\((.+)\)</sub>$", text, re.M)
    words = entry.get("citation") or front.get("citation") or sid
    parts = [words if words != sid else f"{front.get('title') or sid}, {entry.get('title') or sid}", front.get("as_of"),
             page.group(1) if page else front.get("source")]
    return ". ".join(str(x).strip().rstrip(".") for x in parts if x)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("id", nargs="+", help="section ids, such as us-ks-humboldt/code/634")
    ap.add_argument("--text", action="store_true", help="print only the section's text, without its id, file and heading")
    ap.add_argument("--root", default=paths.ROOT)
    args = ap.parse_args(argv)
    root = os.path.abspath(args.root)
    index = P.load_index(root)
    missing = 0
    for n, sid in enumerate(args.id):
        got = section(root, index, sid)
        if not got:
            print(f"not found: {sid} (tools/find.py finds section ids: python3 tools/find.py \"<place>\" <words>)", file=sys.stderr)
            missing += 1
            continue
        link, heading, text = got
        if args.text:
            print(text)
            continue
        print(("\n" if n else "") + f"{sid}\n{link}\n" + (f"\n{heading}\n" if heading else "") + f"\n{text}")
        print(f"\nCite: {cite(root, index, sid)}")
    return 1 if missing else 0


if __name__ == "__main__":
    try:
        code = main()
        sys.stdout.flush()
    except BrokenPipeError:      # the reader stopped early: find.py ... | head
        os.dup2(os.open(os.devnull, os.O_WRONLY), sys.stdout.fileno())
        code = 0
    sys.exit(code)
