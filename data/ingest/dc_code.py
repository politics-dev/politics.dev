#!/usr/bin/env python3
"""Write the District of Columbia layer (united-states/states/district-of-columbia/laws/) from the D.C. Council's official XML of the D.C. Code.

Source: https://github.com/DCCouncil/law-xml-codified (the Council's codified XML, which also feeds
https://code.dccouncil.gov). The law itself is public domain.

Writes:
  united-states/states/district-of-columbia/laws/README.md                        the layer
  united-states/states/district-of-columbia/laws/code/README.md, toc.tsv          every title; every section with its id and file
  united-states/states/district-of-columbia/laws/code/<title>/README.md           a title's chapters
  united-states/states/district-of-columbia/laws/code/<title>/<chapter>/README.md a chapter's sections
  united-states/states/district-of-columbia/laws/code/<title>/<chapter>/<num>.md  one file per section in force, text verbatim

Repealed, expired, transferred and other placeholder sections are left out, and so are the Council's
annotations (history notes are kept as one *History:* line) and its codification instructions. Title 99
("Reserved sections", the permanent text of sections under temporary amendment) is left out.

A section whose words did not change keeps its old as_of, so a refresh only touches what changed.

Usage: python3 -I dc_code.py --repo PATH/law-xml-codified --commit SHA [--out united-states/laws-dc]
"""
import argparse
import collections
import os
import re
import shutil
import sys

try:
    from lxml import etree
except ImportError:  # pragma: no cover
    sys.exit("needs lxml: pip install lxml")

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
from pdlib import write_toc  # noqa: E402
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))   # the repo root

NS = "{https://code.dccouncil.us/schemas/dc-library}"
CODIFY = "{https://code.dccouncil.us/schemas/codify}"
XI = "{http://www.w3.org/2001/XInclude}"
PLACE, CODE = "us-dc", "us-dc/code"
SECTION_URL = "https://code.dccouncil.gov/us/dc/council/code/sections/{num}"
REPO_URL = "https://github.com/DCCouncil/law-xml-codified"
GONE = {"Repealed", "Expired", "Transferred", "Recodified", "Omitted"}
PREV = {}


def ws(s):
    return re.sub(r"\s+", " ", s or "").strip()


def yaml_scalar(v):
    s = str(v)
    if s == "" or re.search(r"[:#\[\]{}&*!|>'\"%@`,]|^\s|\s$|^-", s):
        import json
        return json.dumps(s, ensure_ascii=False)
    return s


def front_matter(d):
    return "\n".join(["---"] + [f"{k}: {yaml_scalar(v)}" for k, v in d.items() if v not in (None, "")] + ["---"])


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


def local(el):
    return el.tag.split("}", 1)[1] if isinstance(el.tag, str) and "}" in el.tag else (el.tag if isinstance(el.tag, str) else "")


def skipped(el):
    """Elements that are not statutory text: the Council's codification instructions and annotations."""
    return not isinstance(el.tag, str) or el.tag.startswith(CODIFY) or local(el) in ("annotations", "annotation", "reason")


class Renderer:
    """One D.C. Code <section> as markdown paragraphs, words verbatim; one paragraph per numbered level."""

    def inline(self, e):
        parts = [e.text or ""]
        for c in e:
            if not skipped(c):
                parts.append(" " if local(c) == "br" else self.inline(c))
            parts.append(c.tail or "")
        return "".join(parts)

    def table(self, t):
        rows = []
        for tr in t.iter(NS + "tr"):
            cells = [ws(self.inline(td)).replace("|", "\\|") for td in tr if local(td) in ("td", "th")]
            if any(cells):
                rows.append(cells)
        if not rows:
            return []
        width = max(len(r) for r in rows)
        rows = [r + [""] * (width - len(r)) for r in rows]
        return ["\n".join(["| " + " | ".join(rows[0]) + " |", "|" + " --- |" * width] + ["| " + " | ".join(r) + " |" for r in rows[1:]])]

    def blocks(self, e, lead=""):
        paras, pending = [], lead

        def emit(text):
            nonlocal pending
            text = ws(text)
            if not text and not pending:
                return
            text = ws(f"{pending} {text}") if pending else text
            if text.startswith("#"):
                text = "\\" + text   # "# of units" is text, not a markdown heading
            paras.append(text)
            pending = ""

        for c in e:
            tag = local(c)
            if skipped(c) or tag in ("num", "heading", "prefix") and e.tag == NS + "section":
                continue
            if tag in ("para", "container"):   # a numbered level, or a compact's article inside an <include>
                pre, num, head = (ws(self.inline(c.find(NS + k))) if c.find(NS + k) is not None else "" for k in ("prefix", "num", "heading"))
                me = ws(" ".join(x for x in (pending, pre, num, head) if x))   # "ARTICLE I MEMBERSHIP", "(a)"
                pending = ""
                paras += self.blocks(c, me)
            elif tag in ("num", "heading", "prefix"):
                continue   # a para's own number and heading, taken above
            elif tag == "table":
                if pending:
                    emit("")
                paras += self.table(c)
            elif tag == "include":
                paras += self.blocks(c, pending)
                pending = ""
            else:   # text, aftertext, center and any other text block
                emit(self.inline(c))
        if pending:
            paras.append(pending)
        return paras


def section_text(sec):
    paras = Renderer().blocks(sec)
    return "\n\n".join(p for p in paras if p.strip()), len(" ".join(paras).split())


def container_label(c):
    pre = ws(c.findtext(NS + "prefix") or "").capitalize()
    num = ws(c.findtext(NS + "num") or "")
    head = ws(c.findtext(NS + "heading") or "").rstrip(".")
    return ws(f"{pre} {num}. {head}" if head else f"{pre} {num}")


def folder_slug(c):
    pre = ws(c.findtext(NS + "prefix") or "").lower()
    num = ws(c.findtext(NS + "num") or "").lower()
    short = {"chapter": "ch", "article": "art", "subtitle": "subtitle-", "part": "pt", "subchapter": "subch"}.get(pre, pre)
    return re.sub(r"[^a-z0-9.-]+", "-", f"{short}{num}").strip("-")


def walk_title(path):
    """(section file, container chain, folder container) for every section a title's index includes, in order."""
    root = etree.parse(path).getroot()
    out = []

    def rec(node, chain):
        for c in node:
            if c.tag == XI + "include":
                href = c.get("href")
                fold = next((x for x in reversed(chain) if ws(x.findtext(NS + "prefix") or "").lower() in ("chapter", "article")),
                            chain[0] if chain else None)
                out.append((os.path.normpath(os.path.join(os.path.dirname(path), href)), list(chain), fold))
            elif c.tag == NS + "container":
                rec(c, chain + [c])
    rec(root, [])
    return root, out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True, help="a checkout of github.com/DCCouncil/law-xml-codified")
    ap.add_argument("--commit", required=True, help="the commit of that checkout")
    ap.add_argument("--out", default="united-states/states/district-of-columbia/laws")
    args = ap.parse_args()
    code_dir = os.path.join(args.repo, "us", "dc", "council", "code")
    out_dir = os.path.abspath(args.out)
    if os.path.isdir(out_dir):
        for dp, _, fns in os.walk(out_dir):
            for fn in fns:
                if fn.endswith(".md"):
                    PREV[os.path.join(dp, fn)] = open(os.path.join(dp, fn), encoding="utf-8").read()
        shutil.rmtree(out_dir)

    top = etree.parse(os.path.join(code_dir, "index.xml")).getroot()
    rec = top.find(f"{NS}meta/{NS}recency")
    through = rec.get("through") if rec is not None else ""
    last_law = rec.find(NS + "law").get("doc") if rec is not None and rec.find(NS + "law") is not None else ""
    as_of = f"D.C. Code current through {last_law} ({through})" if last_law else f"D.C. Code current through {through}"
    titles = [re.search(r"titles/([^/]+)/index\.xml", i.get("href")).group(1) for i in top.iter(XI + "include")]

    rows, title_rows, seen, skipped_n = [], [], {}, collections.Counter()
    for t in titles:
        if t == "99":
            continue
        troot, items = walk_title(os.path.join(code_dir, "titles", t, "index.xml"))
        tlabel = container_label(troot)
        trows = []
        for path, chain, fold in items:
            sec = etree.parse(path).getroot()
            num = ws(sec.findtext(NS + "num") or "")
            reason = ws(sec.findtext(NS + "reason") or "")
            if not num or sec.get("placeholder") or reason in GONE:
                skipped_n[reason or sec.get("placeholder") or "no number"] += 1
                continue
            body, words = section_text(sec)
            if not words:
                skipped_n["no text"] += 1
                continue
            if num in seen:
                sys.exit(f"section {num} appears twice ({seen[num]} and {path})")
            seen[num] = path
            heading = ws(sec.findtext(NS + "heading") or "").rstrip(".")
            fslug = folder_slug(fold) if fold is not None else "sections"
            article = ", ".join(container_label(c) for c in chain) or None
            hist = "; ".join(h for h in (ws(a.xpath("string()")) for a in sec.iter(NS + "annotation")
                                         if a.get("type") == "History") if h)
            fname = re.sub(r"[^A-Za-z0-9.-]+", "-", num).strip("-") + ".md"
            fpath = os.path.join(out_dir, "code", t, fslug, fname)
            rel = os.path.relpath(fpath, REPO)
            fm = {"id": f"{CODE}/{num}", "citation": f"D.C. Code § {num}", "title": heading, "place": PLACE, "code": CODE,
                  "article": article, "as_of": as_of, "status": "as_of_source", "words": words, "index": "toc",
                  "source": SECTION_URL.format(num=num)}
            lines = [front_matter(fm), "", f"# D.C. Code § {num}. {heading}".rstrip(". "), ""]
            if reason:
                lines += [f"*Status (Council):* {reason}", ""]
            if hist:
                lines += [f"*History:* {hist}", ""]
            lines.append(body)
            write(fpath, "\n".join(lines))
            below = chain[chain.index(fold) + 1:] if fold is not None and fold in chain else chain
            e = {"id": fm["id"], "path": rel, "citation": fm["citation"], "title": heading, "place": PLACE, "code": CODE,
                 "article": article, "status": "as_of_source", "words": words, "folder": fslug,
                 "sub": ", ".join(container_label(c) for c in below) or None,
                 "folder_label": container_label(fold) if fold is not None else "Sections", "title_no": t}
            rows.append(e)
            trows.append(e)
        if not trows:
            continue
        lower = collections.Counter((e["folder"], os.path.basename(e["path"]).lower()) for e in trows)
        if any(v > 1 for v in lower.values()):
            sys.exit(f"title {t}: file names that differ only by case")
        chapters = collections.OrderedDict()
        for e in trows:
            chapters.setdefault(e["folder"], []).append(e)
        tl = [f"# D.C. Code {tlabel}", "", f"[The D.C. Code](../README.md). Code id: `{CODE}`. {len(trows):,} sections in force, "
              f"{sum(e['words'] for e in trows):,} words. Edition: {as_of}.", "",
              "| Chapter | Sections | Words |", "| --- | ---: | ---: |"]
        for fslug, ces in chapters.items():
            tl.append(f"| [{ces[0]['folder_label']}]({fslug}/README.md) | {len(ces):,} | {sum(e['words'] for e in ces):,} |")
            cl = [f"# D.C. Code {tlabel.split('.')[0]}, {ces[0]['folder_label']}", "",
                  f"[{tlabel}](../README.md). Code id: `{CODE}`. {len(ces):,} sections, {sum(e['words'] for e in ces):,} words.", ""]
            cur = object()
            for e in ces:
                sub = e["sub"]
                if sub != cur:
                    cur = sub
                    if sub:
                        cl += ["", f"## {sub}", ""]
                cl.append(f"- [{e['citation']}. {e['title']}]({os.path.basename(e['path'])}) · {e['words']:,} words")
            write(os.path.join(out_dir, "code", t, fslug, "README.md"), "\n".join(cl), keep_edition=False)
        write(os.path.join(out_dir, "code", t, "README.md"), "\n".join(tl), keep_edition=False)
        title_rows.append((t, tlabel, trows))
        print(f"title {t}: {len(trows):,} sections", file=sys.stderr)

    write_toc(os.path.join(out_dir, "code", "toc.tsv"), rows)
    total_w = sum(e["words"] for e in rows)
    cl = ["# Code of the District of Columbia", "",
          f"Every section in force of the D.C. Code: {len(rows):,} sections, {total_w:,} words. Place: District of Columbia "
          f"(`{PLACE}`). Code id: `{CODE}`; section ids look like `us-dc/code/1-204.04` (D.C. Code § 1-204.04). "
          f"[toc.tsv](toc.tsv) lists every section with its id and file. Edition: {as_of}.", "",
          f"Source: the D.C. Council's official XML ({REPO_URL}, commit {args.commit[:7]}), the same data behind "
          "https://code.dccouncil.gov. Repealed, expired and transferred sections and the Council's annotations are left "
          "out; each file keeps the history note as a *History:* line.", "",
          "| Title | Sections | Words |", "| --- | ---: | ---: |"]
    for t, tlabel, trows in title_rows:
        cl.append(f"| [{tlabel}]({t}/README.md) | {len(trows):,} | {sum(e['words'] for e in trows):,} |")
    write(os.path.join(out_dir, "code", "README.md"), "\n".join(cl), keep_edition=False)
    lay = ["# District of Columbia: the D.C. Code", "",
           f"The law of the District of Columbia passed by the D.C. Council and Congress: the whole D.C. Code, {len(rows):,} "
           f"sections and {total_w:,} words, text verbatim from the Council's official XML. Place id: `{PLACE}`. Where the "
           "source comes from and how to refresh it: [sources/](" + os.path.relpath(os.path.join(REPO, "sources", "details.md"), out_dir) + ").", "",
           f"- **D.C. Code** ([code/README.md](code/README.md)): code id `{CODE}`, cited as D.C. Code §. Edition: {as_of}.", "",
           "D.C. is not a state: Congress can review and overturn its laws (the Home Rule Act, D.C. Code § 1-201.01 and "
           "following, sets the rules).", "",
           "New sections a proposal adds use the code id (`Section: us-dc/code`)."]
    write(os.path.join(out_dir, "README.md"), "\n".join(lay), keep_edition=False)
    print(f"{as_of}: wrote {len(rows):,} sections ({total_w:,} words) in {len(title_rows)} titles; left out: "
          + ", ".join(f"{k} {v:,}" for k, v in skipped_n.most_common()))


if __name__ == "__main__":
    main()
