#!/usr/bin/env python3
"""City and county codes from LOCUS, each in its own place's folder under united-states/.

LOCUS (Local Ordinance Corpus for the United States, UC Berkeley; arXiv:2606.19334) collected the
codes of about 9,900 cities and counties as PDFs, read them with OCR and split them into sections.
Its public release (huggingface.co/datasets/LocalLaws/LOCUS-v1) keeps one code per county: the longer
of the county's own code and its largest city's code. That is 2,360 codes and 2.7 million sections. We keep all but
one: its copy of the D.C. Code, which the repo has from the D.C. Council itself.

What this writes (<code> is <place folder>/laws/city-code-locus, or county-code-locus for a county;
the place folder comes from data/ingest/build_registry.py's tree(), the one rule for where places live):

  data/locus/README.md                       what LOCUS is, how to fetch one place, the licence
  data/locus/LICENSE.md                      LOCUS's CC BY-NC 4.0 terms and citation
  data/locus/index.json                      one row per code: id, name, folder, counts, source fields
  data/locus/places.json                     those places plus their counties and states (parents)
  data/locus/coverage/counties.csv           every U.S. county and the code that stands for it
  data/locus/coverage/known-codes.csv        every code LOCUS collected, released or not
  <code>/README.md                           one code: provenance and its parts
  <code>/LICENSE.md                          a copy of data/locus/LICENSE.md, so the folder carries its terms
  <code>/toc.tsv                             every section: id, part, words, LOCUS labels, heading
  <code>/part-NNN.md                         the text, about 900 KB per part, sections in order

A code already laid out in chapters (it has a sections.tsv instead of a toc.tsv) stays that way:
tools/codebook.py lays the new text out again, and every section whose title and text didn't change
keeps its summary and topics. Changed and new sections come out with those columns empty.

The place homepages (README.md in each place folder) are written by tools/build_places.py.

Section ids are `<place id>/code/<n>`, where n is LOCUS's section_index (stable within a release).
Each section in a part file starts with the line `<!-- section <id> -->`.

  python3 data/ingest/locus_local.py --parquet DIR --locus-repo DIR [--root .] [--verify]

DIR for --parquet holds sections/*.parquet and counties/data.parquet from the dataset; --locus-repo
holds fips_mapping/ and harmonization/ from github.com/transpAIrency/LOCUS. data/ingest/build_local.sh
downloads both and runs this. Needs pyarrow.
"""
import argparse
import collections
import csv
import glob
import json
import os
import re
import shutil
import sys

import pyarrow.parquet as pq

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_registry  # noqa: E402  (tree(): where each place's folder is)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
import codebook  # noqa: E402  (the chapter layout)
import pdlib  # noqa: E402  (section_blocks(): sections of either layout)

PART_BYTES = 900_000          # GitHub prefers files under 1 MB and renders markdown under about 2 MB
DATASET = "LocalLaws/LOCUS-v1"
DATASET_URL = "https://huggingface.co/datasets/LocalLaws/LOCUS-v1"
CODE_URL = "https://github.com/transpAIrency/LOCUS"
PAPER_URL = "https://arxiv.org/abs/2606.19334"
MARK = pdlib.LOCAL_MARK
LICENSE_NOTE = codebook.LICENSE_NOTE
META = os.path.join("data", "locus")

STATES = {
    "AL": "Alabama", "AK": "Alaska", "AZ": "Arizona", "AR": "Arkansas", "CA": "California", "CO": "Colorado",
    "CT": "Connecticut", "DE": "Delaware", "DC": "District of Columbia", "FL": "Florida", "GA": "Georgia",
    "HI": "Hawaii", "ID": "Idaho", "IL": "Illinois", "IN": "Indiana", "IA": "Iowa", "KS": "Kansas",
    "KY": "Kentucky", "LA": "Louisiana", "ME": "Maine", "MD": "Maryland", "MA": "Massachusetts",
    "MI": "Michigan", "MN": "Minnesota", "MS": "Mississippi", "MO": "Missouri", "MT": "Montana",
    "NE": "Nebraska", "NV": "Nevada", "NH": "New Hampshire", "NJ": "New Jersey", "NM": "New Mexico",
    "NY": "New York", "NC": "North Carolina", "ND": "North Dakota", "OH": "Ohio", "OK": "Oklahoma",
    "OR": "Oregon", "PA": "Pennsylvania", "RI": "Rhode Island", "SC": "South Carolina", "SD": "South Dakota",
    "TN": "Tennessee", "TX": "Texas", "UT": "Utah", "VT": "Vermont", "VA": "Virginia", "WA": "Washington",
    "WV": "West Virginia", "WI": "Wisconsin", "WY": "Wyoming", "PR": "Puerto Rico",
}

# Publisher names a code's own text sometimes carries (a hint for finding the official copy, never proof).
PUBLISHERS = [
    ("General Code (eCode360)", re.compile(r"General Code|ecode360", re.I)),
    ("American Legal Publishing", re.compile(r"American Legal Publishing|amlegal", re.I)),
    ("Municode (CivicPlus)", re.compile(r"Municipal Code Corporation|municode", re.I)),
    ("Code Publishing Company", re.compile(r"Code Publishing Company|codepublishing", re.I)),
    ("Sterling Codifiers", re.compile(r"Sterling Codifiers", re.I)),
    ("Franklin Legal Publishing", re.compile(r"Franklin Legal", re.I)),
    ("Quality Code Publishing", re.compile(r"Quality Code Publishing", re.I)),
]
CURRENT_RE = re.compile(r"\b((?:current|codified|updated) through (?:Ord(?:inance)?\.?|Supp(?:lement)?\.?|"
                        r"legislation|Local Law|[A-Z][a-z]+ \d|\d)[^\n|]{0,140})", re.I)


SKIP = {"us-dc-washington-city"}   # the D.C. Code again, read by OCR; united-states/states/district-of-columbia/laws/code is the official text


def as_of(quote):
    """How current a code says it is. A quote with no recent year in it is about something else, such as the
    law that first adopted the code or a permit's dates, so it doesn't count."""
    years = [int(y) for y in re.findall(r"\b(20\d\d)\b", quote or "")]
    if years and max(years) >= 2015 and "adopted by reference" not in quote:
        return f"The code's own text says: {quote}"
    return "unknown; LOCUS collected it before June 2026"


def main_counties(root):
    """{place id: county name} for a city that LOCUS lists first under a county most of its people don't live in."""
    with open(os.path.join(root, META, "main-counties.tsv"), encoding="utf-8", newline="") as f:
        return {r["place"]: r["county"] for r in csv.DictReader(f, delimiter="\t")}


def slug(s):
    s = s.replace("&", " and ").replace("'", "").replace("\u2019", "")
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def one_line(s):
    return re.sub(r"\s+", " ", s or "").strip()


def words(s):
    return len(s.split())


def display_name(ref_name, short_name, jtype):
    """'Newark city' -> 'Newark'; 'Jackson township' -> 'Jackson Township'; counties keep their name."""
    n = one_line(ref_name or short_name)
    if jtype == "county" or jtype == "other":
        return n
    m = re.match(r"^(.*?)\s+(city|town|township|village|borough|charter township|municipality|plantation|"
                 r"city and borough|consolidated government|unified government|metro government|"
                 r"metropolitan government)(\s*\(balance\))?$", n)
    if m:
        base, kind = m.group(1), m.group(2)
        if kind == "city":
            return base
        return f"{base} {kind.title()}" if kind in ("town", "township", "village", "borough", "charter township",
                                                    "municipality", "plantation") else n
    return n


def read_csv(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def yaml_str(v):
    return json.dumps(v, ensure_ascii=False)


def doc_rows(parquet_dir):
    """Yield (document_id, [rows]) in file order. The release is sorted by state, document_id, section_index."""
    cols = ["document_id", "section_index", "state", "jurisdiction_name", "jurisdiction_type", "jurisdiction_geoid",
            "represented_county_fips", "represented_county_name", "header", "content",
            "function_majority", "topic_majority"]
    cur, buf = None, []
    for path in sorted(glob.glob(os.path.join(parquet_dir, "sections", "*.parquet"))):
        pf = pq.ParquetFile(path)
        for batch in pf.iter_batches(columns=cols, batch_size=20000):
            d = batch.to_pydict()
            for i in range(batch.num_rows):
                row = {c: d[c][i] for c in cols}
                if row["document_id"] != cur:
                    if buf:
                        yield cur, buf
                    cur, buf = row["document_id"], []
                buf.append(row)
    if buf:
        yield cur, buf


def plan_places(parquet_dir, locus_repo, taken, main_county):
    """First pass over the release: one place per document, with a unique id and its parents."""
    ref = {r["jurisdiction_id"]: r for r in read_csv(os.path.join(locus_repo, "fips_mapping", "jurisdiction_reference.csv"))}
    by_geoid = collections.defaultdict(list)
    for r in ref.values():
        by_geoid[r["jurisdiction_geoid"]].append(r)
    doc_jur = collections.defaultdict(list)
    for r in read_csv(os.path.join(locus_repo, "fips_mapping", "document_jurisdictions.csv")):
        doc_jur[r["document_id"]].append(r["jurisdiction_id"])

    cols = ["document_id", "state", "jurisdiction_name", "jurisdiction_type", "jurisdiction_geoid",
            "represented_county_fips", "represented_county_name"]
    docs = collections.OrderedDict()
    for path in sorted(glob.glob(os.path.join(parquet_dir, "sections", "*.parquet"))):
        t = pq.read_table(path, columns=cols)
        d = t.to_pydict()
        for i in range(t.num_rows):
            if d["document_id"][i] not in docs:
                docs[d["document_id"][i]] = {c: d[c][i] for c in cols}

    places = {}
    used = collections.defaultdict(set)
    for doc, r in docs.items():
        st = r["state"]
        jtype = r["jurisdiction_type"]
        geoid = r["jurisdiction_geoid"]
        cands = [ref[j] for j in doc_jur.get(doc, []) if j in ref]
        if geoid:
            cands = [c for c in cands if c["jurisdiction_geoid"] == geoid] or by_geoid.get(geoid, []) or cands
        refrow = cands[0] if len(cands) == 1 else None
        name = display_name(refrow["jurisdiction_name"] if refrow else None, r["jurisdiction_name"], jtype)
        counties = list(zip(r["represented_county_fips"] or [], r["represented_county_name"] or []))
        base = slug(name) or slug(r["jurisdiction_name"]) or doc
        s = base
        if s in used[st] or f"us-{st.lower()}-{s}" in taken:
            cty = slug(counties[0][1]) if counties else ""
            s = f"{base}-{cty}" if cty and not base.endswith(cty) else f"{base}-{doc[4:10]}"
        n = 2
        while s in used[st] or f"us-{st.lower()}-{s}" in taken:
            s, n = f"{base}-{n}", n + 1
        used[st].add(s)
        pid = f"us-{st.lower()}-{s}"
        if pid in SKIP:
            continue
        county = main_county.get(pid) or (counties[0][1] if counties else None)
        state_id = f"us-{st.lower()}"
        if jtype in ("county", "city-county", "other") or not counties:
            parent = state_id
        else:
            parent = f"us-{st.lower()}-{slug(county)}"
        if parent == pid:   # an independent city named like its county (Carson City, NV) hangs on the state
            parent = state_id
        places[doc] = {
            "id": pid,
            "name": f"{name}, {st}" if jtype != "other" else f"{name}, D.C.",
            "short": name,
            "state": st,
            "type": jtype,
            "level": "county" if jtype == "county" else "local",
            "parent": parent,
            "county": county,
            "geoid": geoid,
            "census_name": refrow["jurisdiction_name"] if refrow else None,
            "geography": refrow["geography_type"] if refrow else None,
            "counties": [{"fips": f, "name": n_} for f, n_ in counties],
            "folder": None,   # set by main() once every place and its parents are known
            "code": f"{pid}/code",
            "locus_document": doc,
        }
    return places, ref, doc_jur


def write_place(root, p, rows, release, licence_text):
    folder = os.path.join(root, p["folder"])
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "LICENSE.md"), "w", encoding="utf-8") as f:
        f.write(licence_text)
    rows.sort(key=lambda r: r["section_index"])
    parts, cur, size = [], [], 0
    for r in rows:
        txt_len = len((r["header"] or "").encode()) + len(r["content"].encode()) + 80
        if cur and size + txt_len > PART_BYTES:
            parts.append(cur)
            cur, size = [], 0
        cur.append(r)
        size += txt_len
    if cur:
        parts.append(cur)

    toc = [["section", "part", "words", "function", "topic", "heading"]]
    pub = collections.Counter()
    current = None
    total_words = 0
    part_rows = []
    nparts = len(parts)
    for k, part in enumerate(parts, 1):
        fn = f"part-{k:03d}.md"
        first, last = part[0]["section_index"], part[-1]["section_index"]
        out = ["---",
               f"code: {p['code']}",
               f"place: {p['id']}",
               f"part: {k}",
               f"of: {nparts}",
               f"sections: \"{first}-{last}\"",
               f"source: {yaml_str(release['source_line'] + ', document ' + p['locus_document'])}",
               LICENSE_NOTE,
               "---", "",
               f"# {p['name']}: code of ordinances, part {k} of {nparts}", "",
               "OCR text of the code as LOCUS collected it. Check the official code before relying on a section.", ""]
        pw = 0
        for r in part:
            sid = f"{p['code']}/{r['section_index']}"
            head = one_line(r["header"]) or "(no heading)"
            body = r["content"].replace(MARK, "<!-- section_").rstrip()
            w = words(head) + words(body)
            pw += w
            out += [f"{MARK}{sid} -->", f"## {r['section_index']}. {head}", "", body, ""]
            toc.append([sid, fn, str(w), r["function_majority"] or "", r["topic_majority"] or "", head[:200]])
            if current is None:
                m = CURRENT_RE.search(body[:20000])
                if m:
                    current = one_line(m.group(1)).rstrip(" ,;:")
            for name, rx in PUBLISHERS:
                if rx.search(body):
                    pub[name] += 1
        total_words += pw
        with open(os.path.join(folder, fn), "w", encoding="utf-8") as f:
            f.write("\n".join(out).rstrip() + "\n")
        part_rows.append((fn, first, last, len(part), pw, one_line(part[0]["header"])[:90]))

    with open(os.path.join(folder, "toc.tsv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n", quoting=csv.QUOTE_MINIMAL)
        w.writerows(toc)

    p["sections"] = len(rows)
    p["words"] = total_words
    p["parts"] = nparts
    p["as_of"] = as_of(current)
    p["publisher_hint"] = pub.most_common(1)[0][0] if pub else None
    p["source"] = DATASET_URL
    p["edition"] = release["edition"]

    counties = "; ".join(f"{c['name']} ({c['fips']})" for c in p["counties"]) or "none recorded"
    lines = ["---",
             f"place: {p['id']}",
             f"name: {yaml_str(p['name'])}",
             f"type: {p['type']}",
             f"code: {p['code']}",
             f"sections: {p['sections']}",
             f"words: {p['words']}",
             f"parts: {nparts}",
             f"source: {DATASET_URL}",
             f"edition: {yaml_str(release['edition'])}",
             f"locus_document: {p['locus_document']}",
             f"as_of: {yaml_str(p['as_of'])}",
             LICENSE_NOTE,
             "---", "",
             f"# {p['name']}: code of ordinances", "",
             f"- **Place:** {p['census_name'] or p['short']}" + (f" (Census GEOID {p['geoid']})" if p["geoid"] else ""),
             f"- **Counties:** {counties}",
             f"- **Text:** {p['sections']:,} sections, {p['words']:,} words, in {nparts} part file(s)",
             f"- **Source:** [LOCUS on Hugging Face]({DATASET_URL}) ({release['edition']}), document `{p['locus_document']}`. "
             "LOCUS downloaded the code as a PDF from its online host, read it with OCR and split it into sections; it dropped "
             "sections that are only structure (tables of contents, blank reserved sections).",
             f"- **As of:** {p['as_of']}",
             "- **Quoting:** quote the text here word for word and cite the source above. It is OCR, so if a word or table looks "
             "misread, say so in your pull request.",
             ]
    if p["publisher_hint"]:
        lines.append(f"- **Publisher named in the text:** {p['publisher_hint']} (a hint for finding the town's own copy)")
    lines += ["",
              f"Section ids are `{p['code']}/<n>`. [toc.tsv](toc.tsv) lists every section with its part file, word count, "
              "heading, and the function and topic LOCUS's three models agreed on (blank when they didn't). In a part file "
              f"each section starts with the line `{MARK}<id> -->`.", "",
              "| Part | Sections | Count | Words | Starts with |", "| --- | --- | --- | --- | --- |"]
    for fn, first, last, n, pw, head in part_rows:
        lines.append(f"| [{fn}]({fn}) | {first} to {last} | {n:,} | {pw:,} | {head.replace('|', '/')} |")
    with open(os.path.join(folder, "README.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    return p


def verify(root, places, parquet_dir):
    """Re-read every part or chapter file and compare each section's text with the release."""
    bad = 0
    for doc, rows in doc_rows(parquet_dir):
        if doc not in places:
            continue
        p = places[doc]
        folder = os.path.join(root, p["folder"])
        got = {}
        for fn in sorted(os.listdir(folder)):
            if fn.endswith(".md") and fn not in ("README.md", "LICENSE.md"):
                with open(os.path.join(folder, fn), encoding="utf-8", newline="") as f:
                    got.update({sid: body for sid, (_, body) in pdlib.section_blocks(f.read()).items()})
        for r in rows:
            sid = f"{p['code']}/{r['section_index']}"
            want = r["content"].replace(MARK, "<!-- section_").rstrip()
            if got.get(sid) != want:
                bad += 1
                if bad <= 5:
                    print(f"verify: {sid} differs", file=sys.stderr)
        if len(got) != len(rows):
            bad += 1
            print(f"verify: {p['id']} has {len(got)} sections in files, {len(rows)} in the release", file=sys.stderr)
    return bad


def licence_text():
    return "\n".join([
        "# Licence for LOCUS text",
        "",
        "The city and county code text in each `laws/city-code-locus/` and `laws/county-code-locus/` folder comes",
        f"from LOCUS v1.1, the Local Ordinance Corpus for the United States, released at {DATASET_URL}",
        "under the Creative Commons Attribution-NonCommercial 4.0 International licence (CC BY-NC 4.0):",
        "https://creativecommons.org/licenses/by-nc/4.0/",
        "",
        "You may copy and adapt it for non-commercial purposes if you credit LOCUS, link the licence and say",
        "what you changed. We changed only the layout: one folder per code, sections in part files with an id line",
        "before each, a table of contents per code, and our own place ids. The section text is unchanged.",
        "",
        "The ordinances themselves are public domain: government edicts carry no copyright (Georgia v.",
        "Public.Resource.Org, 590 U.S. 255 (2020)). The licence covers LOCUS's collection, OCR, segmentation",
        "and labels.",
        "",
        "Cite:",
        "",
        "    Peskoff, D., Barrow, J., Vu, C., and Davenport, D. (2026). Freeing the Law with LOCUS: A Local",
        "    Ordinance Corpus for the United States. arXiv:2606.19334.",
        "",
    ])


def layer_readme(rows, n_counties, covered, known):
    """data/locus/README.md: what LOCUS is, how to get one place, what the files here are."""
    tot_s, tot_w = sum(p["sections"] for p in rows), sum(p["words"] for p in rows)
    released = len(rows)
    newark = next((p for p in rows if p["id"] == "us-nj-newark"), rows[0])
    return "\n".join([
        "# LOCUS: city and county codes",
        "",
        f"{released:,} city and county codes, {tot_s:,} sections, {tot_w:,} words, from all 50 states.",
        f"They stand for {covered:,} of the {n_counties:,} U.S. counties: for each county,",
        "[LOCUS](" + DATASET_URL + ") kept the longer of the county's own code and its largest city's code.",
        "",
        "**Where they are.** Each code sits in its own place's folder, in `laws/city-code-locus/` (or",
        "`laws/county-code-locus/` for a county), next to the place's proposals. Browse from",
        "[united-states/README.md](../../united-states/README.md): every state's page lists its counties and towns.",
        "",
        f"**Source: [LOCUS on Hugging Face]({DATASET_URL}).** LOCUS (Local Ordinance Corpus for the United States;",
        f"Peskoff, Barrow, Vu and Davenport, UC Berkeley; [paper]({PAPER_URL}), [code]({CODE_URL})) downloaded each code as",
        "a PDF from its online host, read it with OCR and split it into sections. We copy its text unchanged, so unlike the",
        "official codes in this repo this text is OCR: a word or table can be misread, and a code may have been amended",
        "since LOCUS collected it (spring 2026 for most codes that say). Official sources replace these copies over time.",
        "",
        "**What we left out or moved.** LOCUS's copy of the D.C. Code is out, because the repo has the official one from the",
        "D.C. Council. And where a city spans counties and LOCUS lists another one first, `main-counties.tsv` puts the city",
        "in the county most of its people live in (Census Bureau population estimates for 2024).",
        "",
        "**Quoting a section in a proposal:** quote the text word for word (that is what `tools/check.py` checks)",
        "and cite the Hugging Face source. If a word looks misread, say so in your pull request.",
        "",
        "**Licence.** The law itself is public domain. LOCUS releases its corpus under CC BY-NC 4.0, so every",
        "`*-code-locus/` folder keeps that licence and credit in its own `LICENSE.md` (the same text as",
        "[LICENSE.md](LICENSE.md) here). Non-commercial use only. [sources/](../../sources/README.md) thanks every source.",
        "",
        "## Get one place without the rest",
        "",
        "These codes are about 4 GB of text, so the recommended clone in AGENTS.md leaves them out. Fetch one with",
        f"`python3 tools/get.py {newark['id']}` (any place id, or a section id), or by hand:",
        "",
        "```sh",
        f"git sparse-checkout add /{newark['folder']}/",
        "```",
        "",
        "`tools/check.py` fetches the folder a proposal quotes by itself. To search a place's code by everyday words, run",
        f"`python3 tools/find.py {newark['id']} <words>`; `python3 tools/law.py <section id>` prints a section's exact text.",
        "",
        "## What is here",
        "",
        "- `index.json`: every code, its place, its folder, counts, counties and source fields",
        "- `places.json`: those places with their counties and states (merged with",
        "  `data/registry/places.json` by the tools)",
        f"- `coverage/counties.csv`: all {n_counties:,} counties and the code that stands for each ({n_counties - covered:,} have none)",
        f"- `coverage/known-codes.csv`: all {known:,} codes LOCUS collected, and the {released:,} that are here. LOCUS hasn't",
        "  published the text of the others (Cherry Hill's among them).",
        "- `main-counties.tsv`: the cities we moved, with the share of their people in the county they moved to",
        "- `LICENSE.md`: LOCUS's terms and citation",
        "- In each code's folder: `README.md` (where it came from), one file per chapter (the text), a page per topic in",
        "  `topics/`, `sections.tsv` (title, summary, topics and everyday words of every section) and `LICENSE.md`. Section",
        "  ids are `<place id>/code/<n>`. The summaries, topics and chapter names are an AI-written guide, not the law. A",
        "  code that `tools/codebook.py` hasn't laid out yet has `part-NNN.md` files and a `toc.tsv` instead.",
        "- Refresh: `bash data/ingest/build_local.sh` rebuilds every code from the latest LOCUS release; the weekly",
        "  source check (`data/registry/sources.json`, id `locus`) notices a new release.",
        "",
    ])


def saved_labels(root):
    """{code id: labels} for every code laid out in chapters: what its sections' summaries and topics
    hang on when the text is replaced (codebook.label_key)."""
    out = {}
    for d, _, files in os.walk(os.path.join(root, build_registry.NATION)):
        if os.path.basename(d) in ("city-code-locus", "county-code-locus") and "sections.tsv" in files:
            rows = codebook.read_code(d)
            out[rows[0]["id"].rsplit("/", 1)[0]] = {
                codebook.label_key(r["heading"], r["body"]): {k: r[k] for k in codebook.LABELS} for r in rows if r["summary"]}
    return out


def restore_chapters(root, saved):
    """Lay the codes in saved out in chapters again, with the labels that still fit."""
    repo = codebook.Repo(root)
    codes = [repo.codes[c] for c in saved if c in repo.codes and os.path.isdir(os.path.join(root, repo.codes[c]["folder"]))]
    for code in sorted(codes, key=lambda c: (len(repo.chain(c["place"])), c["place"])):
        codebook.apply(root, code["folder"], codebook.lay_out(repo, code, labels=saved[code["code"]]))


def remove_old_codes(root):
    """Delete every LOCUS code folder, so a code LOCUS drops disappears here too."""
    for d, subdirs, _ in os.walk(os.path.join(root, build_registry.NATION)):
        for name in list(subdirs):
            if name in ("city-code-locus", "county-code-locus"):
                shutil.rmtree(os.path.join(d, name))
                subdirs.remove(name)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--parquet", required=True)
    ap.add_argument("--locus-repo", required=True)
    ap.add_argument("--root", default=".", help="the repo's root folder")
    ap.add_argument("--main-places", default=os.path.join("data", "registry", "places.json"),
                    help="places of the other codes: their ids are taken, and they give the nation and states")
    ap.add_argument("--verify", action="store_true")
    args = ap.parse_args()
    root = args.root
    meta = os.path.join(root, META)

    readme = open(os.path.join(args.parquet, "README.md"), encoding="utf-8").read() \
        if os.path.exists(os.path.join(args.parquet, "README.md")) else ""
    m = re.search(r"pretty_name:\s*(.+)", readme)
    edition = (m.group(1).strip().strip("\"'") if m else "LOCUS")
    revision = ""
    if os.path.exists(os.path.join(args.parquet, "revision.txt")):
        revision = open(os.path.join(args.parquet, "revision.txt")).read().strip()
    release = {"edition": edition + (f", revision {revision[:7]}" if revision else ""),
               "source_line": f"{edition}, {DATASET_URL}" + (f" (revision {revision[:7]})" if revision else "")}

    main_places = json.load(open(os.path.join(root, args.main_places), encoding="utf-8"))
    taken = {p["id"] for p in main_places if p.get("has_laws")}

    places, ref, doc_jur = plan_places(args.parquet, args.locus_repo, taken, main_counties(root))
    print(f"planned {len(places):,} places", file=sys.stderr)
    rows = sorted(places.values(), key=lambda p: (p["state"], p["id"]))

    # Places and their parents: town -> county -> state -> nation.
    prow = collections.OrderedDict()

    def put(pid, name, level, parent, has_laws=False):
        r = prow.setdefault(pid, {"id": pid, "name": name, "level": level, "parent": parent, "has_laws": False})
        if has_laws:
            r.update(name=name, level=level, parent=parent, has_laws=True)

    for p in rows:
        st = p["state"]
        sid = f"us-{st.lower()}"
        put(sid, STATES.get(st, st), "state", "us")
        if p["parent"] != sid:
            put(p["parent"], f"{p['county']}, {st}", "county", sid)
    for p in rows:
        put(p["id"], p["name"], p["level"], p["parent"], has_laws=True)

    # Each code goes into its place's folder: the same rule build_registry.py uses for every place.
    folders = build_registry.tree(build_registry.merge_places(list(prow.values()), main_places))
    for p in rows:
        p["folder"] = build_registry.code_folder(folders[p["id"]], p["level"])
        prow[p["id"]]["laws"] = p["folder"]

    saved = saved_labels(root)
    remove_old_codes(root)
    lic = licence_text()
    n = 0
    for doc, drows in doc_rows(args.parquet):
        if doc not in places:
            continue
        write_place(root, places[doc], drows, release, lic)
        n += 1
        if n % 200 == 0:
            print(f"  wrote {n:,} codes", file=sys.stderr)
    restore_chapters(root, saved)

    os.makedirs(os.path.join(meta, "coverage"), exist_ok=True)
    index = [{k: p[k] for k in ("id", "name", "state", "type", "level", "parent", "geoid", "census_name", "counties",
                                "folder", "code", "sections", "words", "parts", "source", "edition", "locus_document",
                                "as_of", "publisher_hint")} for p in rows]
    with open(os.path.join(meta, "index.json"), "w", encoding="utf-8") as f:
        json.dump(index, f, ensure_ascii=False, indent=1)
        f.write("\n")
    order = {"state": 1, "county": 2, "local": 3}
    with open(os.path.join(meta, "places.json"), "w", encoding="utf-8") as f:
        json.dump(sorted(prow.values(), key=lambda r: (order[r["level"]], r["id"])), f, ensure_ascii=False, indent=1)
        f.write("\n")

    # Coverage: every county, and every code LOCUS collected (released or not).
    counties = pq.read_table(os.path.join(args.parquet, "counties", "data.parquet")).to_pylist()
    with open(os.path.join(meta, "coverage", "counties.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["county_fips", "county_name", "state", "place", "folder", "selection_reason"])
        for c in sorted(counties, key=lambda c: c["county_fips"]):
            p = places.get(c["document_id"]) if c["document_id"] else None
            w.writerow([c["county_fips"], c["county_name"], c["state"], p["id"] if p else "",
                        p["folder"] if p else "", c["selection_reason"]])
    with open(os.path.join(meta, "coverage", "known-codes.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["locus_document", "state", "jurisdiction", "geography", "geoid", "counties", "in_repo", "place"])
        for doc in sorted(doc_jur):
            for j in doc_jur[doc]:
                r = ref.get(j, {})
                p = places.get(doc)
                w.writerow([doc, r.get("state", ""), r.get("jurisdiction_name", j), r.get("geography_type", ""),
                            r.get("jurisdiction_geoid", ""), r.get("county_names", ""), "yes" if p else "no",
                            p["id"] if p else ""])

    covered = sum(1 for c in counties if c["document_id"] in places)
    with open(os.path.join(meta, "README.md"), "w", encoding="utf-8") as f:
        f.write(layer_readme(rows, len(counties), covered, len(doc_jur)))
    with open(os.path.join(meta, "LICENSE.md"), "w", encoding="utf-8") as f:
        f.write(lic)

    print(f"wrote {len(rows):,} codes, {sum(p['sections'] for p in rows):,} sections into their place folders",
          file=sys.stderr)
    if args.verify:
        bad = verify(root, places, args.parquet)
        if bad:
            sys.exit(f"verify: {bad} sections differ from the release")
        print("verify: every section matches the release word for word", file=sys.stderr)


if __name__ == "__main__":
    main()
