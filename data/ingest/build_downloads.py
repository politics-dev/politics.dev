#!/usr/bin/env python3
"""Pack the laws into a few files to download, so nobody has to clone the repo to use its data.

  python3 data/ingest/build_downloads.py --out <empty folder>             every place
  python3 data/ingest/build_downloads.py --out <empty folder> us-oh us    only these states, or the nation

It writes one Parquet file per state and per kind of law, one row per section:

  official-us.parquet      the Constitution, the U.S. Code, federal regulations and court rules
  official-us-oh.parquet   a state's own laws, and those of its towns that come from the town itself
  local-us-oh.parquet      its city and county codes, from LOCUS
  SHA256SUMS               checksums
  README.md                what is in them, how to read them and whom to thank: the release shows it as its notes

Rows are sorted by id in small groups, so DuckDB can read one section over the web without downloading
the rest. .github/workflows/downloads.yml runs this and drafts a dated release with the files.
Needs the whole repo checked out, and pyarrow.
"""
import argparse
import collections
import csv
import datetime
import hashlib
import multiprocessing
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import paths  # noqa: E402
import pdlib as P  # noqa: E402

COLUMNS = ("id", "place", "place_name", "code", "code_name", "citation", "heading", "chapter", "text", "as_of", "source", "licence")
LATEST = "https://github.com/politics-dev/politics.dev/releases/latest/download"
GROUP = 2000        # sections per row group: what a reader has to fetch to get at one of them
csv.field_size_limit(10 ** 9)


def tocs(folder):
    for d, dirs, files in os.walk(folder):
        dirs.sort()
        if "toc.tsv" in files:
            yield os.path.join(d, "toc.tsv")


def official_page(text, sid):
    """The official page a section of a chapter file names on its id line, or ""."""
    at = text.find(f"<sub>[{sid}](")
    line = text[at:text.find("\n", at)] if at >= 0 else ""
    return line.partition("[official page](")[2].removesuffix(")</sub>")


def file_of(cache, path):
    """(front matter, whole text, its sections or None) of a law file; the last one is kept, because a chapter's sections follow each other."""
    if path not in cache:
        with open(path, encoding="utf-8", newline="") as f:
            text = f.read()
        cache.clear()
        cache[path] = (P.split_front_matter(text)[0] or {}, text, P.section_blocks(text) if "\n" + P.LOCAL_MARK in text else None)
    return cache[path]


def listed(folder, code):
    """Every section of a code, as (folder its path starts from, entry): from its toc.tsv files, or for a short code
    without one (a constitution, Cherry Hill's zoning) from data/registry/index.json."""
    found = False
    for toc in tocs(folder):
        for e in P.read_toc(toc):
            found = True
            yield os.path.dirname(toc), e
    if not found:
        for e in P.load_index(ROOT).values():
            if e["code"] == code:
                yield ROOT, e


def full_code(folder, code):
    """Sections of a code from an official source: (id, code, citation, heading, chapter, text, as_of, source)."""
    cache, seen = {}, set()
    for at, e in listed(folder, code):
        if e["id"] in seen:
            continue
        seen.add(e["id"])
        front, text, blocks = file_of(cache, os.path.join(at, e["path"]))
        if e.get("anchor"):
            body, source = blocks[e["id"]][1], official_page(text, e["id"]) or front.get("source")
        else:
            body, source = P.split_front_matter(text)[1].strip("\n"), front.get("source")
        yield e["id"], e["code"], e["citation"], e["title"], e["article"] or "", body, front.get("as_of"), source


def local_code(folder, code):
    """Sections of a LOCUS code, from its chapter or part files."""
    for name in sorted(os.listdir(folder)):
        if name.endswith(".md") and name not in ("README.md", "LICENSE.md"):
            front, _, blocks = file_of({}, os.path.join(folder, name))
            for sid, (heading, body) in (blocks or {}).items():
                yield sid, code, "", heading, front.get("chapter") or "", body, front.get("as_of"), front.get("source")


def group_of(place, chain):
    """The file a place's laws go in: its state's, or the nation's."""
    return next((a for a in chain if a.count("-") == 1), "us")


def write(job):
    out, name, codes, names = job
    import pyarrow as pa
    import pyarrow.parquet as pq
    rows = []
    for c in codes:
        folder = os.path.join(ROOT, c["folder"])
        got = local_code(folder, c["code"]) if c["source"] == "locus" else full_code(folder, c["code"])
        for sid, code, citation, heading, chapter, text, as_of, source in got:
            rows.append((sid, c["place"], names[c["place"]], code, c["name"], citation, heading, chapter, text,
                         str(as_of or c["edition"] or ""), str(source or ""), c["licence"]))
    if not rows:
        return name, 0, 0, 0
    rows.sort(key=lambda r: r[0])
    path = os.path.join(out, name)
    table = pa.table({col: pa.array([r[i] for r in rows], pa.string()) for i, col in enumerate(COLUMNS)})
    pq.write_table(table, path, compression="zstd", compression_level=9, row_group_size=GROUP, write_page_index=True)
    return name, len(rows), sum(len(r[8].split()) for r in rows), os.path.getsize(path)


NOTES = """# US laws, from town codes to Congress ({date})

{sections:,} sections and {words:,} words of US law, one row per section, from [politics.dev](https://github.com/politics-dev/politics.dev):

- **official**: {o_sections:,} sections. The U.S. Constitution, the whole U.S. Code, every federal regulation, the federal court rules, the D.C. Code
  and the statutes of {states} states.
- **local**: {l_sections:,} sections of {l_codes:,} city and county codes, from UC Berkeley's LOCUS.

**For non-commercial use, with credit (CC BY-NC 4.0).** Each source's own terms carry over to the text that came from it: they are listed below,
and the `licence` column has them for every row.

**Not legal advice, and not the official text.** Copies can be old or miss a section. `as_of` says how old each one is and `source` where it is
from: check there before you rely on it.

## Read one section without downloading it all

```sql
-- DuckDB: fetches only the few hundred kilobytes that hold the row
SELECT citation, heading, text FROM '{base}/official-us-oh.parquet' WHERE id = 'us-oh/statutes/19/1923.04';
```

```python
import pandas as pd
ohio = pd.read_parquet("{base}/official-us-oh.parquet")      # one state, whole
```

Columns: `id`, `place`, `place_name`, `code`, `code_name`, `citation`, `heading`, `chapter`, `text`, `as_of`, `source`, `licence`.

## Thank you

{credits}

More about every source: [sources/](https://github.com/politics-dev/politics.dev/blob/main/sources/README.md). `SHA256SUMS` lists a checksum for every file.
"""

CREDITS = """- Federal law: the Office of the Law Revision Counsel (U.S. Code) and the eCFR. New Jersey: the New Jersey Legislature. D.C.: the Council of the District of Columbia.
{corpora}
- City and county codes: [LOCUS](https://huggingface.co/datasets/LocalLaws/LOCUS-v1), UC Berkeley, CC BY-NC 4.0."""


def credit_lines():
    sys.path.insert(0, os.path.join(ROOT, "data", "ingest"))
    import state_code
    c = state_code.corpora()
    lines = []
    for ds, d in c["datasets"].items():
        states = [st.upper() for st, v in c["states"].items() if v["from"] == ds]
        lines.append(f"- {', '.join(states)}: [{d['name']}]({d['home']}), [{d['license']}]({d['license_url']}).")
    return CREDITS.format(corpora="\n".join(lines))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", required=True, help="an empty folder outside the repo")
    ap.add_argument("--jobs", type=int, default=os.cpu_count())
    ap.add_argument("only", nargs="*", help="us, or states such as us-oh")
    args = ap.parse_args()
    out = os.path.abspath(args.out)
    if os.path.exists(out) and os.listdir(out):
        sys.exit(f"{out} is not empty")
    places = P.load_places(ROOT)
    names = collections.defaultdict(str, {pid: p["name"] for pid, p in places.items()})
    files = collections.defaultdict(list)
    for code, c in paths.codes(ROOT).items():
        c = dict(c, code=code)
        group = group_of(c["place"], [c["place"]] + P.ancestors(places, c["place"]))
        if args.only and group not in args.only:
            continue
        if not os.path.isdir(os.path.join(ROOT, c["folder"])):
            sys.exit(f"{c['folder']} is not here: this needs the whole repo checked out")
        files[f"{'local' if c['source'] == 'locus' else 'official'}-{group}.parquet"].append(c)
    os.makedirs(out, exist_ok=True)
    big_first = sorted(files, key=lambda f: (f != "official-us.parquet", not f.startswith("local"), f))
    done = {}
    with multiprocessing.Pool(args.jobs) as pool:
        for name, n, words, size in pool.imap_unordered(write, [(out, f, files[f], dict(names)) for f in big_first], chunksize=1):
            done[name] = (n, words, size)
            print(f"{name:28} {n:9,} sections {words:12,} words {size / 1e6:8.1f} MB", flush=True)
    done = {k: v for k, v in sorted(done.items()) if v[0]}
    total = [sum(v[i] for v in done.values()) for i in range(3)]
    official = sum(v[0] for k, v in done.items() if k.startswith("official"))
    states = sum(1 for k in done if k.startswith("official-us-") and k != "official-us-dc.parquet")
    with open(os.path.join(out, "README.md"), "w", encoding="utf-8") as f:
        f.write(NOTES.format(date=datetime.date.today().isoformat(), sections=total[0], words=total[1],
                             o_sections=official, l_sections=total[0] - official, states=states, base=LATEST,
                             l_codes=sum(len(v) for k, v in files.items() if k.startswith("local")), credits=credit_lines()))
    with open(os.path.join(out, "SHA256SUMS"), "w", encoding="utf-8") as f:
        for name in [*done, "README.md"]:
            with open(os.path.join(out, name), "rb") as g:
                f.write(f"{hashlib.file_digest(g, 'sha256').hexdigest()}  {name}\n")
    print(f"{len(done)} files, {total[0]:,} sections, {total[1]:,} words, {total[2] / 1e9:.2f} GB in {out}")


if __name__ == "__main__":
    main()
