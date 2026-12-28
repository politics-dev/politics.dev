#!/usr/bin/env python3
"""Fetch the law you need into a sparse clone, and say where it is.

The clone AGENTS.md recommends leaves out the big folders (data/sparse-checkout.txt): the LOCUS city
and county codes and the section folders of the full codes. This adds the ones you name to the
checkout, so you never build a path by hand.

    python3 tools/get.py us-nj-newark                  # a place: its homepage and every code it has
    python3 tools/get.py us-nj-newark/code/412         # a section: the folder its file is in
    python3 tools/get.py us/usc/42                     # a code or a title: its folder
    python3 tools/get.py us/usc/42/1983 us-nj/statutes/40:55D-62   # several at once

A place's own codes are fetched whole, except the very big ones (the U.S. Code, federal regulations,
a state's statutes, the D.C. Code): for those it lists each title's toc.tsv, and you fetch the
title or section you need. Needs only Python 3 and git.
"""
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paths  # noqa: E402
import pdlib as P  # noqa: E402

ROOT = paths.ROOT
WHOLE_CODE_LIMIT = 20_000_000   # bytes of text: fetch a code whole only below this (a LOCUS code is 1-10 MB)


def fetch(folders):
    """Add folders (repo-relative) to the sparse checkout. Returns the ones still missing."""
    return P.ensure_folders(ROOT, sorted({f.strip("/") for f in folders if f}))


def tracked_size(folder):
    """Bytes git tracks under a folder (works for folders left out of the checkout)."""
    r = subprocess.run(["git", "-C", ROOT, "ls-tree", "-r", "-l", "HEAD", "--", folder],
                       capture_output=True, text=True)
    total = 0
    for line in r.stdout.splitlines():
        size = line.split()[3] if len(line.split()) > 3 else "-"
        total += int(size) if size.isdigit() else 0
    return total


def for_place(pid):
    folder = paths.place_folder(pid)
    rows = [(code, r) for code, r in paths.codes().items() if r["place"] == pid]
    out, notes = [folder], []
    for code, r in rows:
        if tracked_size(r["folder"]) <= WHOLE_CODE_LIMIT:
            out.append(r["folder"])
        else:
            tocs = subprocess.run(["git", "-C", ROOT, "ls-files", "--", f"{r['folder']}/*toc.tsv",
                                   f"{r['folder']}/*/toc.tsv"], capture_output=True, text=True).stdout.split()
            notes.append(f"{code} ({r['name']}) is too big to fetch whole: {len(tocs)} toc.tsv files list its "
                         f"sections, starting at {r['folder']}/. Fetch a title or a section by its id.")
    return out, notes


def for_id(key, index):
    """Folders for a code id or a section id, or None if it names nothing."""
    d = paths.code_dir(key)
    if d and (os.path.isdir(os.path.join(ROOT, d)) or tracked_size(d)):
        return [d]
    e = index.get(key)
    if e is None:
        folder = index.local_folder_for(key)
        return [folder] if folder else None
    return [os.path.dirname(e["path"])]


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__.strip())
        return 0 if argv else 2
    index = P.load_index(ROOT)
    ids = {pid for pid in paths.place_folders().values()}
    folders, notes, bad = [], [], []
    for key in argv:
        if paths.malformed(key) or not P.SAFE_ID_RE.match(key):
            bad.append(key)
            continue
        if key in ids:
            f, n = for_place(key)
            folders += f
            notes += n
            continue
        f = for_id(key, index)
        if f:
            folders += f
            e = index.get(key)
            if e:
                notes.append(f"{key}: {e['path']}" + (f" (section `{e['anchor']}` inside it)" if e.get("anchor") else ""))
        else:
            bad.append(key)
    missing = fetch(folders)
    for f in sorted(set(folders)):
        print(("missing  " if f in missing else "here     ") + f + "/")
    for n in notes:
        print(n)
    for b in bad:
        print(f"not found: {b} (a place id from data/registry/places.tsv, a code id from data/registry/codes.tsv, "
              "or a section id)", file=sys.stderr)
    return 1 if bad or missing else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
