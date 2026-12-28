#!/usr/bin/env python3
"""Write the New Jersey state layer (united-states/states/new-jersey/laws/) from the Legislature's own publications.

  Statutes:     STATUTES.TXT inside https://pub.njleg.gov/statutes/STATUTES-TEXT.zip (bulk text of the
                New Jersey General and Permanent Statutes). Acts chosen in data/ingest/nj_baseline.json.
  Constitution: https://njleg.gov/constitution (the 1947 Constitution with every amendment).

Writes united-states/states/new-jersey/laws/statutes/<chapter>/<section>.md (one file per section, every section of the statutes:
the featured acts carry `act:`, the rest `index: toc`), united-states/states/new-jersey/laws/statutes/toc.tsv, a README per chapter,
united-states/states/new-jersey/laws/statutes/CHAPTERS.md, united-states/states/new-jersey/laws/constitution/*.md and united-states/states/new-jersey/laws/README.md. The Municipal Land Use Law (40:55D) is not written here: it comes from
data/sections/ through tools/laws_to_files.py, which also writes united-states/states/new-jersey/laws/statutes/README.md for the
whole code. Run tools/laws_to_files.py afterwards to refresh data/registry/index.json.

A section whose words did not change keeps its old as_of and source, so a refresh only touches the
sections the new edition changed.

Usage: python3 -I nj_laws.py --statutes-zip STATUTES-TEXT.zip --constitution constitution.html \
           --config data/ingest/nj_baseline.json [--out united-states/laws-nj]
"""
import argparse
import collections
import json
import os
import re
import shutil
import sys
import zipfile

from lxml import html as lhtml

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))   # the repo root

STATUTES_URL = "https://pub.njleg.gov/statutes/STATUTES-TEXT.zip"
CONSTITUTION_URL = "https://njleg.gov/constitution"
# A section heading at the start of a line: 10:4-6, 2A:18-61.1, 34:11-56a, 34:11-56a4.1, 52:27D-25ll.
# (The older pattern in nj_statutes.py misses numbers like 34:11-56a1 and merges them into the section
# before; it is only used for 40:55D, which has none.)
HEAD = re.compile(r"^(\d+[A-Z]?:\d+[A-Z]*-\d+[A-Za-z]*\d*(?:\.\d+[A-Za-z]*\d*)*)\.?\s+(\S.*)$")
HIST = re.compile(r"^(L\.\s?\d{4}|Amended|Repealed|Source:|L\.\d{4})")
ROMAN = {"I": 1, "V": 5, "X": 10, "L": 50}
TOPIC_NAMES = collections.OrderedDict([
    ("government", "Government and elections"), ("civil-rights", "Civil rights"), ("zoning", "Zoning and land use"),
    ("housing", "Housing"), ("environment", "Environment"), ("transport", "Transport"),
    ("business", "Work, business and consumers"), ("health", "Health"), ("public-safety", "Public safety"),
    ("education", "Education"), ("taxes", "Taxes"), ("other", "Other state issues"),
])
PREV = {}


# ---------------------------------------------------------------- helpers

def ws(s):
    return re.sub(r"\s+", " ", s or "").strip()


def nwords(s):
    return len(s.split())


def yaml_scalar(v):
    s = str(v)
    if s == "" or re.search(r"[:#\[\]{}&*!|>'\"%@`,]|^\s|\s$|^-", s):
        return json.dumps(s, ensure_ascii=False)
    return s


def front_matter(d):
    out = ["---"] + [f"{k}: {yaml_scalar(v)}" for k, v in d.items() if v not in (None, "", [])] + ["---"]
    return "\n".join(out)


def edition_free(text):
    return re.sub(r"^(as_of|source): .*$", "", text, flags=re.M)


def write(path, text, keep_edition=True):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    text = re.sub(r"\n{3,}", "\n\n", text).rstrip() + "\n"
    old = PREV.get(path)
    if keep_edition and old is not None and edition_free(old) == edition_free(text):
        text = old
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def natural(s):
    return [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", s)]


def chapter_of(num):
    return num.rsplit("-", 1)[0]


def folder_of(num):
    return num.split("-")[0].replace(":", "-").lower()   # 40:55D-1 -> 40-55d (same as tools/laws_to_files.py)


def slug(num):
    return re.sub(r"[^A-Za-z0-9.-]+", "-", num).strip("-")


def gh_anchor(heading):
    h = re.sub(r"[^\w\- ]", "", heading.strip().lower())
    return h.replace(" ", "-")


def roman(s):
    total, prev = 0, 0
    for ch in reversed(s):
        v = ROMAN[ch]
        total = total - v if v < prev else total + v
        prev = max(prev, v)
    return total


def layer_file(path):
    """True for a section file this script wrote before (it has an `act:`, or `index: toc` for the rest of the statutes)."""
    try:
        head = open(path, encoding="utf-8").read(2000)
    except OSError:
        return False
    return head.startswith("---\n") and re.search(r"^(act: |index: toc$)", head.split("\n---", 1)[0], re.M) is not None


# ---------------------------------------------------------------- statutes

def parse_statutes(zip_path):
    with zipfile.ZipFile(zip_path) as z:
        txt = z.read("STATUTES.TXT").decode("cp1252", errors="replace")
    lines = txt.replace("\r\n", "\n").split("\n")
    m = re.search(r"\(UPDATED THROUGH\s+(.+?)\)", "\n".join(lines[:5]))
    as_of = ws(m.group(1)) if m else None
    secs, cur, title = [], None, ("", "")
    for line in lines:
        tm = re.match(r"^TITLE\s+(\d+[A-Z]?)\s+(.*)$", line)
        if tm:
            title = (tm.group(1), ws(tm.group(2)))
        # Headings start at the margin; a few carry one stray space (" 24:6I-41  Class 4 cannabis ...").
        # Body lines start with a tab or several spaces, even when they repeat the section number.
        m = HEAD.match(line[1:] if line[:1] == " " and line[1:2].isdigit() else line)
        if m and not line.startswith("\t") and not line.startswith("  ") and re.search(r"\breallocated\b", m.group(2)):
            cur = None   # an editor's line such as "34:13A-31 has been reallocated to 34:11A-14", not a section
            continue
        if m and not line.startswith("\t") and not line.startswith("  ") and not (cur and cur["num"] == m.group(1)):
            cur = {"num": m.group(1), "catch": ws(m.group(2)).rstrip(".").strip(), "body": [], "title": title}
            secs.append(cur)
        elif cur is not None:
            if re.match(r"^TITLE\s+\d+[A-Z]?\s", line):
                cur = None
                continue
            cur["body"].append(line)
    # The same number twice in a row is the section's own first line ("2C:39-5. Unlawful possession of
    # weapons. a. Machine guns. ..."), which the loop above kept as body text. Numbers the Legislature
    # codified twice for different sections stay apart; build_statutes refuses them if picked.
    for s in secs:
        paras = [ws(p) for p in s["body"]]
        paras = [p for p in paras if p]
        hist = []
        while paras and HIST.match(paras[-1]):
            hist.insert(0, paras.pop())
        if not paras:   # "L.1934, c.174 ... saved from repeal. [This act ...]": the note is all there is
            paras, hist = hist, []
        s["paras"], s["history"] = paras, " ".join(hist)
        del s["body"]
    return as_of, secs


def select(secs, spec):
    if ".." in spec:
        a, b = spec.split("..")
        if chapter_of(a) != chapter_of(b):
            sys.exit(f"range {spec}: both ends must be in one chapter")
        c = chapter_of(a)
        return [s for s in secs if chapter_of(s["num"]) == c and natural(a) <= natural(s["num"]) <= natural(b)]
    return [s for s in secs if s["num"].startswith(spec)]


def build_statutes(secs, as_of, cfg, out_dir):
    seen, written, by_act = {}, [], collections.OrderedDict()
    for act in cfg["acts"]:
        picked = []
        for spec in act["include"]:
            got = select(secs, spec)
            if not got:
                sys.exit(f"{act['name']}: {spec} matched no sections")
            picked += got
        drop = {s["num"] for spec in act.get("exclude", []) for s in select(secs, spec)}
        picked = [s for s in picked if s["num"] not in drop]
        if act.get("kept_in"):
            by_act[act["name"]] = {"act": act, "sections": picked}
            continue
        # The Legislature has codified a few numbers twice (48:3-89 is both an energy section and a
        # securities one filed out of place). Keep the one that sits in the act's own run of sections.
        seen_here, kept = set(), []
        for s in picked:
            if s["num"] in seen_here:
                print(f"note: {act['name']}: a second section numbered {s['num']} ({s['catch'][:60]}) is left out",
                      file=sys.stderr)
                continue
            seen_here.add(s["num"])
            kept.append(s)
        picked = kept
        by_act[act["name"]] = {"act": act, "sections": picked}
        for s in picked:
            if s["num"].startswith("40:55D-"):
                sys.exit(f"{act['name']}: 40:55D comes from data/sections/; mark the entry kept_in")
            if s["num"] in seen:
                sys.exit(f"{s['num']} is in both {seen[s['num']]} and {act['name']}")
            seen[s["num"]] = act["name"]
    lower = collections.Counter((folder_of(n), slug(n).lower()) for n in seen)
    clash = [k for k, v in lower.items() if v > 1]
    if clash:
        sys.exit(f"file names that differ only by case (breaks macOS and Windows clones): {clash[:5]}")

    for name, info in by_act.items():
        act = info["act"]
        if act.get("kept_in"):
            continue
        for s in info["sections"]:
            body = "\n\n".join(s["paras"]) or "[No text in source]"
            words = nwords(" ".join(s["paras"]))
            fm = front_matter(collections.OrderedDict([
                ("id", f"us-nj/statutes/{s['num']}"), ("citation", f"N.J.S.A. {s['num']}"), ("title", s["catch"]),
                ("place", "us-nj"), ("code", "us-nj/statutes"), ("article", name), ("act", name),
                ("topic", act["topic"]), ("as_of", as_of), ("status", "as_of_source"), ("words", words),
                ("source", STATUTES_URL),
            ]))
            lines = [fm, "", f"# {s['num']}. {s['catch']}", ""]
            if s["history"]:
                lines += [f"*History:* {s['history']}", ""]
            lines.append(body)
            path = os.path.join(out_dir, "statutes", folder_of(s["num"]), slug(s["num"]) + ".md")
            write(path, "\n".join(lines))
            written.append({"num": s["num"], "words": words, "act": name})
    return written, by_act


def title_label(s):
    t, name = s["title"]
    return f"Title {t}. {name.title()}" if t else ""


def build_rest(secs, as_of, by_act, out_dir):
    """Every other section of the statutes, listed only in statutes/toc.tsv (front matter `index: toc`), plus the
    toc itself, a README per chapter folder and statutes/CHAPTERS.md. A number codified twice keeps its plain id for
    the section an act picked (or the first one); the other gets `-second`."""
    picked = {}   # id(section dict) -> act name
    for name, info in by_act.items():
        for s in info["sections"]:
            picked[id(s)] = name
    taken = {s["num"] for name, info in by_act.items() for s in info["sections"]}
    ordinal = {2: "second", 3: "third", 4: "fourth", 5: "fifth", 6: "sixth"}
    extra, rows, rest = collections.Counter(), [], 0
    for s in secs:
        num = s["num"]
        act = picked.get(id(s))
        if act:
            sid = num
        elif num in taken:
            extra[num] += 1
            sid = f"{num}-{ordinal.get(extra[num] + 1, str(extra[num] + 1))}"
        else:
            sid = num
            taken.add(num)
        words = nwords(" ".join(s["paras"]))
        chap = chapter_of(num)
        article = by_act[act]["act"]["name"] if act else f"{title_label(s)}, chapter {chap.split(':', 1)[1]}".lstrip(", ")
        path = os.path.join(out_dir, "statutes", folder_of(num), slug(sid) + ".md")
        rel = os.path.relpath(path, REPO)
        cite = f"N.J.S.A. {num}" + (f" (the {sid.rsplit('-', 1)[1]} section {num})" if sid != num else "")
        rows.append({"id": f"us-nj/statutes/{sid}", "path": rel, "citation": cite, "title": s["catch"], "place": "us-nj",
                     "code": "us-nj/statutes", "article": article, "status": "as_of_source", "words": words,
                     "chapter": chap, "folder": folder_of(num), "title_no": s["title"][0], "title_name": s["title"][1],
                     "act": act})
        if act or num.startswith("40:55D-"):
            continue   # written above, or by tools/laws_to_files.py (the Municipal Land Use Law)
        fm = front_matter(collections.OrderedDict([
            ("id", f"us-nj/statutes/{sid}"), ("citation", cite), ("title", s["catch"]),
            ("place", "us-nj"), ("code", "us-nj/statutes"), ("article", article), ("as_of", as_of),
            ("status", "as_of_source"), ("words", words), ("index", "toc"), ("source", STATUTES_URL),
        ]))
        lines = [fm, "", f"# {num}. {s['catch']}", ""]
        if s["history"]:
            lines += [f"*History:* {s['history']}", ""]
        lines.append("\n\n".join(s["paras"]) or "[No text in source]")
        write(path, "\n".join(lines))
        rest += 1
    lower = collections.Counter((r["folder"], os.path.basename(r["path"]).lower()) for r in rows)
    clash = [k for k, v in lower.items() if v > 1]
    if clash:
        sys.exit(f"file names that differ only by case (breaks macOS and Windows clones): {clash[:5]}")
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
    from pdlib import write_toc
    write_toc(os.path.join(out_dir, "statutes", "toc.tsv"), rows)
    folders = collections.OrderedDict()
    for r in rows:
        folders.setdefault(r["folder"], []).append(r)
    by_title = collections.OrderedDict()
    for folder, rs in folders.items():
        if folder != "40-55d":   # laws_to_files.py writes the Municipal Land Use Law's folder
            cl = [f"# N.J.S.A. {rs[0]['chapter']}", "",
                  f"New Jersey Statutes, {title_label({'title': (rs[0]['title_no'], rs[0]['title_name'])})}, chapter "
                  f"{rs[0]['chapter'].split(':', 1)[1]}. Code id: `us-nj/statutes`. {len(rs):,} sections, "
                  f"{sum(r['words'] for r in rs):,} words. Edition: updated through {as_of}. "
                  "[All chapters](../CHAPTERS.md).", ""]
            for r in rs:
                star = f" · featured: {r['act']}" if r["act"] else ""
                cl.append(f"- [{r['citation']}. {r['title']}]({os.path.basename(r['path'])}) · {r['words']:,} words{star}")
            write(os.path.join(out_dir, "statutes", folder, "README.md"), "\n".join(cl), keep_edition=False)
        by_title.setdefault((rs[0]["title_no"], rs[0]["title_name"]), []).append((folder, rs))
    ml = ["# New Jersey Statutes: every chapter", "",
          f"All {len(rows):,} sections of the New Jersey Statutes ({sum(r['words'] for r in rows):,} words), from the Legislature's "
          f"bulk statutes file, updated through {as_of}. One folder per chapter; [toc.tsv](toc.tsv) lists every section with "
          "its id and file. Featured acts are listed in [README.md](README.md).", ""]
    for (tno, tname), chs in by_title.items():
        ml += ["", f"## Title {tno}. {tname.title()}", "", "| Chapter | Sections | Words |", "| --- | ---: | ---: |"]
        for folder, rs in chs:
            link = f"README.md#{gh_anchor(rs[0]['act'])}" if folder == "40-55d" and rs[0]["act"] else f"{folder}/README.md"
            ml.append(f"| [{rs[0]['chapter']}]({link}) | {len(rs):,} | {sum(r['words'] for r in rs):,} |")
    write(os.path.join(out_dir, "statutes", "CHAPTERS.md"), "\n".join(ml), keep_edition=False)
    return rows, rest


# ---------------------------------------------------------------- constitution

def build_constitution(path, out_dir):
    root = lhtml.parse(path).getroot()
    els = [e for e in root.iter() if e.tag in ("h3", "h4", "p")]
    start = next((i for i, e in enumerate(els) if e.tag == "h3" and "Updated Through" in e.text_content()), None)
    if start is None:
        sys.exit("constitution page: no '(Updated Through ...)' heading; the page layout changed")
    m = re.search(r"Updated Through (.+?)\)", ws(els[start].text_content()))
    as_of = "Updated through " + m.group(1).replace("Amendments Adopted", "amendments adopted").replace(", ", " ")
    files = []   # [{"id", "article", "art_name", "section", "paras"}]
    cur = {"id": "preamble", "article": None, "art_name": "Preamble", "section": None, "paras": []}
    files.append(cur)
    art = art_name = None
    for e in els[start + 1:]:
        text = ws(e.text_content())
        if e.tag == "h3":
            parts = [ws(t) for t in e.itertext() if ws(t)]
            m = re.match(r"^Article ([IVXL]+)\b\s*(.*)$", parts[0]) if parts else None
            if not m:
                break   # the site's footer starts here
            art = m.group(1)
            art_name = ws(" ".join([m.group(2)] + parts[1:]))
            cur = {"id": f"art-{roman(art)}", "article": art, "art_name": art_name, "section": None, "paras": []}
            files.append(cur)
        elif e.tag == "h4":
            m = re.match(r"^Section ([IVXL]+)$", text)
            if not m or art is None:
                break
            cur = {"id": f"art-{roman(art)}-sec-{roman(m.group(1))}", "article": art, "art_name": art_name,
                   "section": m.group(1), "paras": []}
            files.append(cur)
        elif text:
            if re.search(r"(effective|amended|added|adopted|repealed|renumbered)[^.]*\d{4}\.?$", text, re.I) and \
                    re.match(r"^(Article|Paragraph|Section|Amended|Added|Former)", text) and len(text) < 600:
                text = f"*Note:* {text}"
            cur["paras"].append(text)
    files = [f for f in files if f["paras"]]
    if len(files) < 30:
        sys.exit(f"constitution page: only {len(files)} parts found; the page layout changed")
    cdir = os.path.join(out_dir, "constitution")
    rows = []
    for f in files:
        if f["article"] is None:
            cite, title, head = "N.J. Const. pmbl.", "Preamble", "Preamble"
        elif f["section"] is None:
            cite = f"N.J. Const. art. {f['article']}"
            title, head = f["art_name"], f"Article {f['article']}. {f['art_name']}"
        else:
            cite = f"N.J. Const. art. {f['article']}, § {roman(f['section'])}"
            title = f"{f['art_name']}, Section {f['section']}"
            head = f"Article {f['article']}, Section {f['section']}. {f['art_name']}"
        words = nwords(" ".join(p for p in f["paras"] if not p.startswith("*Note:*")))
        fm = front_matter(collections.OrderedDict([
            ("id", f"us-nj/constitution/{f['id']}"), ("citation", cite), ("title", title), ("place", "us-nj"),
            ("code", "us-nj/constitution"), ("article", None if f["article"] is None else f"Article {f['article']}. {f['art_name']}"),
            ("act", "Constitution of the State of New Jersey (1947)"), ("topic", "government"), ("as_of", as_of),
            ("status", "as_of_source"), ("words", words), ("source", CONSTITUTION_URL),
        ]))
        write(os.path.join(cdir, f["id"] + ".md"), "\n".join([fm, "", f"# {head}", "", "\n\n".join(f["paras"])]))
        rows.append({"id": f["id"], "head": head, "words": words})
    lines = ["# Constitution of the State of New Jersey (1947)", "",
             f"Place: New Jersey (`us-nj`). Code id: `us-nj/constitution`. Edition: {as_of}. Source: the New Jersey "
             f"Legislature, {CONSTITUTION_URL}.", "",
             "One file per article, or per section where an article has sections. Lines marked *Note:* are the "
             "Legislature's notes on when a part was added or amended, not constitutional text. The Constitution is "
             "amended only by a public question the voters approve (Article IX).", ""]
    lines += [f"- [{r['head']}]({r['id']}.md) · {r['words']:,} words" for r in rows]
    write(os.path.join(cdir, "README.md"), "\n".join(lines), keep_edition=False)
    return rows, as_of


# ---------------------------------------------------------------- state README

def cite_range(sections):
    nums = sorted((s["num"] for s in sections), key=natural)
    if len(nums) == 1:
        return f"N.J.S.A. {nums[0]}"
    return f"N.J.S.A. {nums[0]} to {nums[-1]}"


def build_readme(out_dir, by_act, written, const_rows, const_as_of, as_of, rows=()):
    tot_sec = len(written) + sum(len(i["sections"]) for i in by_act.values() if i["act"].get("kept_in"))
    tot_words = sum(w["words"] for w in written) + sum(
        nwords(" ".join(" ".join(s["paras"]) for s in i["sections"])) for i in by_act.values() if i["act"].get("kept_in"))
    const_words = sum(r["words"] for r in const_rows)
    lines = [
        "# New Jersey: the state layer", "",
        f"New Jersey's state law: the Constitution and all {len(rows):,} sections of the statutes, "
        f"{len(rows) + len(const_rows):,} files and {sum(r['words'] for r in rows) + const_words:,} words, text verbatim from the "
        "New Jersey Legislature's own publications. Place id: `us-nj`. Where each source comes from and how to refresh it: "
        "[sources/](" + os.path.relpath(os.path.join(REPO, "sources", "details.md"), out_dir) + ").", "",
        f"Featured below by topic: {len(by_act)} acts ({tot_sec:,} sections, {tot_words:,} words), picked because they decide how "
        "New Jersey towns govern, tax, zone, build and police, and the rights people have at work, at home and at the polls. "
        "Featured sections are also listed in `data/registry/index.json`; the picks live in `data/ingest/nj_baseline.json`.", "",
        "- **Statutes** ([statutes/README.md](statutes/README.md) for the featured acts, [statutes/CHAPTERS.md](statutes/CHAPTERS.md) "
        "for every chapter): code id `us-nj/statutes`, cited as N.J.S.A. `statutes/toc.tsv` lists every section with its id "
        f"and file. Edition: the Legislature's bulk statutes file, updated through {as_of}.",
        f"- **Constitution** ([constitution/README.md](constitution/README.md)): code id `us-nj/constitution`, "
        f"{len(const_rows)} files, {const_words:,} words. Edition: {const_as_of[:1].lower() + const_as_of[1:]}.", "",
        "New sections a proposal adds use the code id (`New: us-nj/statutes`).", "",
    ]
    for topic, tname in TOPIC_NAMES.items():
        acts = [(n, i) for n, i in by_act.items() if i["act"]["topic"] == topic]
        if not acts:
            continue
        lines += [f"## {tname}", "", "| Act | Where | Sections | Words |", "| --- | --- | ---: | ---: |"]
        for name, info in acts:
            secs = info["sections"]
            words = nwords(" ".join(" ".join(s["paras"]) for s in secs))
            lines.append(f"| **{name}**<br>{info['act']['what']} | [{cite_range(secs)}](statutes/README.md#{gh_anchor(name)}) "
                         f"| {len(secs):,} | {words:,} |")
        lines.append("")
    write(os.path.join(out_dir, "README.md"), "\n".join(lines), keep_edition=False)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--statutes-zip", required=True)
    ap.add_argument("--constitution", required=True, help="the HTML of https://njleg.gov/constitution")
    ap.add_argument("--config", required=True)
    ap.add_argument("--out", default="united-states/states/new-jersey/laws")
    args = ap.parse_args()
    cfg = json.load(open(args.config, encoding="utf-8"))
    out_dir = os.path.abspath(args.out)

    # Remember and remove only what this script wrote before; the Municipal Land Use Law files and
    # united-states/states/new-jersey/laws/statutes/README.md belong to tools/laws_to_files.py.
    for dp, _, fns in os.walk(out_dir):
        for fn in fns:
            path = os.path.join(dp, fn)
            if fn.endswith(".md"):
                PREV[path] = open(path, encoding="utf-8").read()
            if fn.endswith(".md") and fn != "README.md" and layer_file(path):
                os.remove(path)
            elif fn == "README.md" and os.path.dirname(os.path.dirname(path)) == os.path.join(out_dir, "statutes") \
                    and os.path.basename(dp) != "40-55d":
                os.remove(path)   # a chapter README (build_rest writes them again)
    if os.path.isdir(os.path.join(out_dir, "constitution")):
        shutil.rmtree(os.path.join(out_dir, "constitution"))
    for dp, dns, fns in sorted(os.walk(out_dir), reverse=True):
        if dp != out_dir and not os.listdir(dp):
            os.rmdir(dp)

    as_of, secs = parse_statutes(args.statutes_zip)
    written, by_act = build_statutes(secs, as_of, cfg, out_dir)
    rows, rest = build_rest(secs, as_of, by_act, out_dir)
    const_rows, const_as_of = build_constitution(args.constitution, out_dir)
    build_readme(out_dir, by_act, written, const_rows, const_as_of, as_of, rows)
    print(f"statutes: {len(rows):,} sections in statutes/toc.tsv, {rest:,} of them written outside the featured acts")
    print(f"statutes edition {as_of}: wrote {len(written):,} sections ({sum(w['words'] for w in written):,} words) from "
          f"{sum(1 for i in by_act.values() if not i['act'].get('kept_in'))} acts; constitution ({const_as_of}): "
          f"{len(const_rows)} files, {sum(r['words'] for r in const_rows):,} words")


if __name__ == "__main__":
    main()
