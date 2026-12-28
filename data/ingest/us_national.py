#!/usr/bin/env python3
"""Write the national layer: united-states/laws/ from official federal sources.

Two sources, both public domain and published by the federal government:

  * The Constitution of the United States, as amended: House Document 110-50, published by the
    Government Publishing Office on govinfo.gov (plain text inside an HTML <pre>).
  * The United States Code: the Office of the Law Revision Counsel's XML (USLM) release point,
    from uscode.house.gov. Only the acts listed in data/ingest/us_baseline.json are written;
    united-states/laws/usc/MAP.md lists every title and chapter so anyone can see what else exists.

Writes (rewriting united-states/laws/ from scratch):

  united-states/laws/README.md                          the national layer by topic
  united-states/laws/constitution/README.md, <part>.md  one file per article section and per amendment
  united-states/laws/usc/README.md                      titles loaded, and how to read the Code
  united-states/laws/usc/MAP.md                         every title and chapter of the Code, loaded or not
  united-states/laws/usc/<title>/README.md              table of contents for one title
  united-states/laws/usc/<title>/<chapter>/<sec>.md     one file per section, statutory text verbatim
  united-states/laws/cfr/README.md, <title>/...         selected federal regulations, from the eCFR API

Then run tools/laws_to_files.py to refresh data/registry/index.json, data/registry/places.json and united-states/README.md.

Usage:
  python3 -I data/ingest/us_national.py --usc-xml DIR --constitution FILE --config JSON \\
      --release 119-162not155 --release-note TEXT --out united-states/laws
"""
import argparse
import collections
import glob
import html
import json
import os
import re
import shutil
import sys

try:
    from lxml import etree
except ImportError:  # pragma: no cover
    sys.exit("needs lxml: pip install lxml")

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
from pdlib import write_toc  # noqa: E402  (a full code's toc.tsv: one row per section)
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))   # the repo root

NS = "{http://xml.house.gov/schemas/uslm/1.0}"
XHTML = "{http://www.w3.org/1999/xhtml}"
PLACE = "us"
CONST_SOURCE = "https://www.govinfo.gov/content/pkg/CDOC-110hdoc50/html/CDOC-110hdoc50.htm"
USC_ZIP = "https://uscode.house.gov/download/releasepoints/us/pl/{a}/{b}/xml_usc{t}@{rel}.zip"

LEVELS = {NS + t for t in ("subsection", "paragraph", "subparagraph", "clause", "subclause",
                           "item", "subitem", "subsubitem", "level")}
TEXT_BLOCKS = {NS + t for t in ("chapeau", "content", "continuation", "text", "proviso")}
SKIP = {NS + t for t in ("notes", "sourceCredit", "num", "heading")}
CONTAINERS = ("title", "subtitle", "chapter", "subchapter", "part", "subpart", "division", "subdivision")
DEAD_RE = re.compile(r"\[(Repealed|Transferred|Omitted|Renumbered|Reserved|Vacant|Expired)|"
                     r"^\s*(Repealed|Transferred|Omitted|Renumbered|Reserved|Vacant|Expired)\b", re.I)
SMALL = {"a", "an", "and", "as", "at", "by", "for", "from", "in", "into", "of", "on", "or", "the", "to", "with", "under", "upon", "via"}
ROMAN = re.compile(r"^(?=[MDCLXVI])M*(C[MD]|D?C{0,3})(X[CL]|L?X{0,3})(I[XV]|V?I{0,3})$")


# ---------------------------------------------------------------- helpers

def yaml_scalar(v):
    s = str(v)
    if s == "" or re.search(r"[:#\[\]{}&*!|>'\"%@`,]|^\s|\s$|^-", s):
        return json.dumps(s, ensure_ascii=False)
    return s


def front_matter(d):
    out = ["---"]
    for k, v in d.items():
        if v in (None, "", []):
            continue
        out.append(f"{k}: {yaml_scalar(v)}")
    out.append("---")
    return "\n".join(out)


def ws(s):
    return re.sub(r"\s+", " ", s or "").strip()


def nwords(text):
    return len(text.split())


def title_case(s):
    """'EQUAL OPPORTUNITY FOR INDIVIDUALS WITH DISABILITIES' -> 'Equal Opportunity for Individuals with Disabilities'."""
    s = ws(s).rstrip(".")
    if not s or not s.isupper():
        return s
    out = []
    for i, w in enumerate(s.split(" ")):
        lw = w.lower()
        core = re.sub(r"[^A-Za-z]", "", w)
        if re.match(r"^\(?([A-Z]\.)+[A-Z]?\.?,?\)?$", w):
            out.append(w)  # U.S., D.C.
        elif ROMAN.match(core) and len(core) <= 6 and core not in ("MIX", "DID", "CIVIL", "LIVID"):
            out.append(w)  # roman numerals stay upper case
        elif i and lw in SMALL:
            out.append(lw)
        else:
            out.append(re.sub(r"[a-z]", lambda m: m.group(0), lw[:1].upper() + lw[1:]))
    t = " ".join(out)
    return re.sub(r"(?<=[-–/(])([a-z])", lambda m: m.group(1).upper(), t)


PREV = {}  # path -> text of the file before this rebuild, so unchanged sections keep their edition


def edition_free(text):
    return re.sub(r"^(as_of|source): .*$", "", text, flags=re.M)


def date_free(text):
    """A contents page without its edition: the eCFR's date moves every day and the US Code's release every few weeks,
    whether or not the page's part changed. sources/details.md always gives the current ones."""
    text = re.sub(r"up to date as of \d{4}-\d{2}-\d{2}", "", text)
    text = re.sub(r"Public Law \d+-\d+ \([A-Z][a-z]+ \d+, \d{4}\)(,? except (for )?Public Laws? [\d-]+((,| and|, and) [\d-]+)*)?", "", text)
    return re.sub(r"/releasepoints/us/pl/[^\s)]+", "", text)


def load_previous(out_dir):
    """Remember the current files: a section whose words did not change keeps its old as_of and source,
    so a refresh only touches sections the new edition actually changed."""
    for dp, _, fns in os.walk(out_dir):
        for fn in fns:
            if fn.endswith(".md"):
                path = os.path.join(dp, fn)
                PREV[path] = open(path, encoding="utf-8").read()


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    contents = path.endswith(("README.md", "MAP.md"))
    if contents:
        text = re.sub(r"\n{3,}", "\n\n", text)
    text = text.rstrip() + "\n"
    old = PREV.get(path)
    same = date_free if contents else edition_free
    if old is not None and same(old) == same(text):
        text = old
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def in_notes(el):
    for a in el.iterancestors():
        if a.tag in (NS + "notes", NS + "note", NS + "quotedContent"):
            return True
    return False


# ---------------------------------------------------------------- US Code rendering

class Renderer:
    """Turn one USLM <section> into markdown paragraphs. Keeps the words verbatim; only the
    layout changes (one paragraph per numbered level, footnotes as [^n])."""

    def __init__(self):
        self.notes = []

    def inline(self, e):
        parts = [e.text or ""]
        for c in e:
            parts.append(self.inline_child(c))
            parts.append(c.tail or "")
        return "".join(parts)

    def inline_child(self, c):
        tag = c.tag
        if tag == NS + "note":
            if c.get("type") == "footnote" or (c.get("id") or "").startswith("fn"):
                # The note's words follow its number: <note><num>1</num> So in original.</note>, so they are the
                # number's tail. Drop the number itself, never what comes after it.
                txt = ws((c.text or "") + "".join(("" if x.tag == NS + "num" else self.inline(x)) + (x.tail or "") for x in c))
                self.notes.append(txt)
                return f"[^{len(self.notes)}]"
            return ""
        if tag == NS + "ref" and c.get("class") == "footnoteRef":
            return ""  # the <note> that follows carries the text
        if tag in (NS + "notes", NS + "sourceCredit"):
            return ""
        if tag in (NS + "br",):
            return " "
        if tag == XHTML + "table" or tag == NS + "table":
            return " " + " ".join(ws(self.inline(td)) for td in c.iter(XHTML + "td", XHTML + "th")) + " "
        return self.inline(c)

    def table(self, t):
        rows = []
        for tr in t.iter(XHTML + "tr"):
            cells = [ws(self.inline(td)).replace("|", "\\|") for td in tr if td.tag in (XHTML + "td", XHTML + "th")]
            if any(cells):
                rows.append(cells)
        if not rows:
            return []
        width = max(len(r) for r in rows)
        rows = [r + [""] * (width - len(r)) for r in rows]
        out = ["| " + " | ".join(rows[0]) + " |", "|" + " --- |" * width]
        out += ["| " + " | ".join(r) + " |" for r in rows[1:]]
        return ["\n".join(out)]

    def blocks(self, e, lead=""):
        """Paragraphs for a section or a numbered level. `lead` is text (such as '(f)') still
        waiting for the first paragraph."""
        paras = []
        pending = lead

        def emit(text):
            nonlocal pending
            text = ws(text)
            if not text and not pending:
                return
            if pending:
                # 'In general.—' runs straight into its text, as in the printed Code.
                text = ws(f"{pending}{text}" if pending.endswith("—") and text else f"{pending} {text}")
            paras.append(text)
            pending = ""

        for c in e:
            tag = c.tag
            if tag in SKIP or tag == NS + "toc" and False:
                continue
            if tag in LEVELS:
                num = ws(c.findtext(NS + "num") or "")
                head = ws(self.inline(c.find(NS + "heading"))) if c.find(NS + "heading") is not None else ""
                head = head.rstrip().rstrip("—").rstrip().rstrip(".").strip()   # "In General.—" -> "In General"
                me = f"{num} {head}.—" if head else num
                me = ws(f"{pending} {me}") if pending else me
                pending = ""
                paras += self.blocks(c, me)
            elif tag in TEXT_BLOCKS:
                kids = [k for k in c if k.tag in (NS + "p",) or k.tag in LEVELS or k.tag == XHTML + "table"]
                if kids:
                    if ws(c.text):
                        emit(self.inline_text_only(c))
                    for k in c:
                        if k.tag == NS + "p":
                            emit(self.inline(k))
                        elif k.tag == XHTML + "table":
                            if pending:
                                emit("")
                            paras += self.table(k)
                        elif k.tag in LEVELS:
                            paras += self.blocks(k, "")
                        else:
                            emit(self.inline_child(k))
                        if ws(k.tail):
                            emit(k.tail)
                else:
                    emit(self.inline(c))
            elif tag == NS + "p":
                emit(self.inline(c))
            elif tag == XHTML + "table":
                if pending:
                    emit("")
                paras += self.table(c)
            elif tag in (NS + "toc", NS + "layout"):
                for row in c.iter(NS + "tocItem", NS + "row", NS + "headerRow"):
                    emit(" ".join(ws(self.inline(col)) for col in row))
            elif tag == NS + "note":
                self.inline_child(c)  # registers a footnote, if it is one
            elif tag == NS + "quotedContent":
                emit(self.inline(c))
            else:
                t = ws(self.inline(c))
                if t:
                    emit(t)
        if pending:
            paras.append(pending)
        return paras

    def inline_text_only(self, c):
        return c.text or ""


def section_text(sec):
    r = Renderer()
    paras = r.blocks(sec)
    body = "\n\n".join(p for p in paras if p.strip())
    if r.notes:
        body += "\n\n" + "\n".join(f"[^{i}]: {t}" for i, t in enumerate(r.notes, 1))
    return body, nwords(" ".join(paras))


def container_label(el):
    kind = el.tag[len(NS):]
    num = ws(el.findtext(NS + "num") or "")
    num = re.sub(r"^(Title|Subtitle|Chapter|Subchapter|Part|Subpart|Division|Subdivision)\s+", "", num, flags=re.I)
    num = num.rstrip("—-–. ").strip()
    head = title_case(el.findtext(NS + "heading") or "")
    return f"{kind.capitalize()} {num}. {head}".strip().rstrip(".") if head else f"{kind.capitalize()} {num}"


def chapter_of(sec):
    for a in sec.iterancestors():
        if a.tag == NS + "chapter":
            return a
    return None


def live(sec):
    head = sec.findtext(NS + "heading") or ""
    return not sec.get("status") and not DEAD_RE.search(head)


def usc_sections(root):
    for sec in root.iter(NS + "section"):
        ident = sec.get("identifier") or ""
        if re.match(r"^/us/usc/t[^/]+/s[^/]+$", ident) and not in_notes(sec):
            yield sec


def load_titles(xml_dir):
    titles = collections.OrderedDict()
    def key(fn):
        m = re.match(r"usc(\d+)([A-Za-z]?)\.xml$", fn)
        return (int(m.group(1)), m.group(2)) if m else (999, fn)
    for fn in sorted(os.listdir(xml_dir), key=key):
        m = re.match(r"usc(\d+)\.xml$", fn)  # appendix titles (5a, 11a, ...) are left out
        if not m:
            continue
        titles[str(int(m.group(1)))] = os.path.join(xml_dir, fn)
    return titles


ORDINAL = {2: "second", 3: "third", 4: "fourth"}


def build_usc(args, cfg, out_dir):
    titles = load_titles(args.usc_xml)
    a, b = args.release.split("-", 1)
    rel_url = lambda t: USC_ZIP.format(a=a, b=b, t=f"{int(t):02d}", rel=args.release)

    wanted = collections.defaultdict(list)  # title -> [(identifier, act)]
    for act in cfg["acts"]:
        for ident in act["include"]:
            m = re.match(r"^/us/usc/t(\d+)(/|$)", ident)
            if not m:
                sys.exit(f"bad identifier {ident}")
            wanted[m.group(1)].append((ident, act))

    whole = bool(getattr(args, "whole", False))   # every section in force, not only the featured acts
    written = []          # index-like rows of the featured acts' sections
    toc_rows = collections.defaultdict(list)   # title -> every section written
    title_info = collections.OrderedDict()
    chapter_map = collections.OrderedDict()  # title -> [(chapter label, ident, live, words, loaded)]
    by_act = collections.defaultdict(list)

    for t, path in titles.items():
        tree = etree.parse(path)
        root = tree.getroot()
        tel = root.find(f".//{NS}title")
        positive = (root.findtext(f".//{NS}property[@role='is-positive-law']") or "").strip() == "yes"
        tname = title_case(tel.findtext(NS + "heading") or "")
        stats_live = stats_words = 0
        chap_rows = collections.OrderedDict()
        found = {ident: False for ident, _ in wanted.get(t, [])}
        sel = {}  # section identifier -> act
        dup_count = {}
        slug_owner, fold_seen = {}, {}
        for ident, act in wanted.get(t, []):
            el = root.find(f".//*[@identifier='{ident}']")
            if el is None or in_notes(el):
                sys.exit(f"{ident} not found in title {t}")
            found[ident] = True
            secs = [el] if el.tag == NS + "section" else list(el.iter(NS + "section"))
            for s in secs:
                si = s.get("identifier") or ""
                if re.match(r"^/us/usc/t[^/]+/s[^/]+$", si) and not in_notes(s):
                    sel.setdefault(si, act)

        for sec in usc_sections(root):
            ch = chapter_of(sec)
            ckey = ch.get("identifier") if ch is not None else f"/us/usc/t{t}"
            row = chap_rows.setdefault(ckey, {"label": container_label(ch) if ch is not None else "Sections not in a chapter",
                                              "live": 0, "words": 0, "loaded": 0})
            if not live(sec):
                continue
            ident = sec.get("identifier")
            body, w = section_text(sec)
            stats_live += 1
            stats_words += w
            row["live"] += 1
            row["words"] += w
            act = sel.get(ident)
            if not act and not whole:
                continue
            if act:
                row["loaded"] += 1
            num = ident.rsplit("/s", 1)[1]
            nth = dup_count[ident] = dup_count.get(ident, 0) + 1
            cite_note = ""
            if nth > 1:   # Congress sometimes enacts two sections with one number (38 U.S.C. 1167)
                cite_note = f" (the {ORDINAL[nth]} section {num})"
                num = f"{num}-{ORDINAL[nth]}"
            heading = ws(sec.findtext(NS + "heading") or "").rstrip(".")
            chain = [x for x in reversed(list(sec.iterancestors())) if x.tag[len(NS):] in CONTAINERS[2:] ]
            labels = [container_label(x) for x in chain if x.tag in (NS + "chapter", NS + "subchapter", NS + "part")]
            article = ", ".join(labels) if labels else None
            chap_slug = "ch" + re.sub(r"[^a-z0-9]+", "-", ch.get("identifier").rsplit("/ch", 1)[1].lower()) if ch is not None else "sections"
            if slug_owner.setdefault(chap_slug, ckey) != ckey:
                sys.exit(f"title {t}: chapters {slug_owner[chap_slug]} and {ckey} would share the folder {chap_slug}")
            folder = os.path.join(out_dir, "usc", t, chap_slug)
            fname = re.sub(r"[^A-Za-z0-9.-]+", "-", num).strip("-") + ".md"
            if fold_seen.setdefault((chap_slug, fname.lower()), fname) != fname:
                sys.exit(f"title {t}: {fname} and {fold_seen[(chap_slug, fname.lower())]} differ only in case")
            rel = os.path.relpath(os.path.join(folder, fname), REPO)
            src = sec.find(NS + "sourceCredit")
            credit = ws("".join(src.itertext())) if src is not None else ""
            fm = collections.OrderedDict([
                ("id", f"us/usc/{t}/{num}"),
                ("citation", f"{t} U.S.C. § {num.split('-' + ORDINAL[nth])[0] if nth > 1 else num}{cite_note}"),
                ("title", heading),
                ("place", PLACE),
                ("code", f"us/usc/{t}"),
                ("article", article),
                ("act", act["name"] if act else None),
                ("topic", act["topic"] if act else None),
                ("as_of", args.release_note),
                ("status", "as_of_source"),
                ("words", w),
                ("index", None if act else "toc"),   # listed only in the title's toc.tsv, not data/registry/index.json
                ("source", rel_url(t)),
            ])
            text = [front_matter(fm), "", f"# {fm['citation']}. {heading}", ""]
            if credit:
                text += [f"*Source:* {credit}", ""]
            text += [body]
            write(os.path.join(folder, fname), "\n".join(text))
            entry = {"id": fm["id"], "path": rel, "citation": fm["citation"], "title": heading, "place": PLACE,
                     "code": fm["code"], "article": article, "status": "as_of_source", "words": w,
                     "act": act["name"] if act else None, "topic": act["topic"] if act else None, "title_no": t,
                     "folder": chap_slug, "chapter": row["label"]}
            toc_rows[t].append(entry)
            if act:
                written.append(entry)
                by_act[act["name"]].append(entry)

        missing = [i for i, ok in found.items() if not ok]
        if missing:
            sys.exit(f"not found: {missing}")
        title_info[t] = {"name": tname, "positive": positive, "live": stats_live, "words": stats_words,
                         "loaded": sum(1 for e in written if e["title_no"] == t),
                         "loaded_words": sum(e["words"] for e in written if e["title_no"] == t)}
        chapter_map[t] = chap_rows
        print(f"title {t}: {stats_live} live sections, {title_info[t]['loaded']} written", file=sys.stderr)

    # Per-title README (and, for the whole Code, a README per chapter and the title's toc.tsv)
    for t, info in title_info.items():
        es = [e for e in written if e["title_no"] == t]
        rows = toc_rows.get(t, [])
        if not rows:
            continue
        lines = [f"# Title {t}. {info['name']}", "",
                 f"United States Code, Title {t}. Place: United States (`us`). Code id for new sections: `us/usc/{t}`.",
                 f"Edition: {args.release_note}. Source: [OLRC release point]({rel_url(t)}).", "",
                 ("This title is **positive law**: the Code text itself is the law." if info["positive"] else
                  "This title is **not positive law**: the Code is prima facie evidence of the law, and the Statutes at Large "
                  "control if they differ."), ""]
        if whole:
            lines += [f"All {info['live']:,} sections in force are here ({info['words']:,} words), one file per section in a "
                      "folder per chapter. [toc.tsv](toc.tsv) lists every section with its id and file; each chapter's README "
                      "lists its sections. Repealed, transferred and omitted sections are left out.", ""]
            chapters = collections.OrderedDict()
            for e in rows:
                chapters.setdefault(e["folder"], []).append(e)
            lines += ["## Chapters", "", "| Chapter | Sections | Words |", "| --- | ---: | ---: |"]
            for slug, ces in chapters.items():
                lines.append(f"| [{ces[0]['chapter']}]({slug}/README.md) | {len(ces):,} | {sum(e['words'] for e in ces):,} |")
                cl = [f"# {t} U.S.C. {ces[0]['chapter']}", "",
                      f"[Title {t}. {info['name']}](../README.md). Code id: `us/usc/{t}`. {len(ces):,} sections in force, "
                      f"{sum(e['words'] for e in ces):,} words. Edition: {args.release_note}.", ""]
                cur = object()
                for e in ces:
                    if e["article"] != cur:
                        cur = e["article"]
                        cl += ["", f"## {cur or 'Sections'}", ""]
                    star = f" · featured: {e['act']}" if e.get("act") else ""
                    cl.append(f"- [{e['citation']}. {e['title']}]({os.path.basename(e['path'])}) · {e['words']:,} words{star}")
                write(os.path.join(out_dir, "usc", t, slug, "README.md"), "\n".join(cl))
            write_toc(os.path.join(out_dir, "usc", t, "toc.tsv"), rows)
            if es:
                lines += ["", "## Featured acts", "",
                          "These sections belong to acts picked in `data/ingest/us_baseline.json`; they are also listed in "
                          "`data/registry/index.json` with a topic.", ""]
        else:
            lines += [f"Loaded here: {len(es):,} of the title's {info['live']:,} sections in force "
                      f"({info['loaded_words']:,} of {info['words']:,} words). The rest of the title is listed in "
                      f"[../MAP.md](../MAP.md#title-{t}).", ""]
        for act_name in dict.fromkeys(e["act"] for e in es):
            aes = [e for e in es if e["act"] == act_name]
            lines += ["", f"## {act_name}", ""]
            cur = None
            for e in aes:
                if e["article"] != cur:
                    cur = e["article"]
                    lines += ["", f"### {cur or 'Sections'}", ""]
                lines.append(f"- [{e['citation']}. {e['title']}]({os.path.relpath(e['path'], os.path.join(os.path.relpath(out_dir, REPO), 'usc', t))}) · {e['words']} words")
        write(os.path.join(out_dir, "usc", t, "README.md"), "\n".join(lines))

    # MAP.md: every title and chapter
    tot_live = sum(i["live"] for i in title_info.values())
    tot_words = sum(i["words"] for i in title_info.values())
    lines = ["# Map of the United States Code", "",
             f"Every title and chapter of the Code as of {args.release_note}, with the sections still in force "
             "(repealed, transferred and omitted sections are not counted) and how many are loaded in this repo.",
             f"The whole Code: {tot_live:,} sections, {tot_words:,} words. {'Featured' if whole else 'Loaded'}: "
             f"{len(written):,} sections, {sum(e['words'] for e in written):,} words.", "",
             ("Every section in force is in this repo; \"Featured\" counts the sections of the acts picked in "
              "`data/ingest/us_baseline.json`, which are also in `data/registry/index.json` with a topic." if whole else
              "To ask for a chapter, open an issue naming it (for example `42 U.S.C. ch. 7, subch. XVIII (Medicare)`). "
              "Maintainers add it to `data/ingest/us_baseline.json`."), ""]
    for t, info in title_info.items():
        lines += ["", f"## Title {t}", "", f"**{info['name']}**{' (positive law)' if info['positive'] else ''}: "
                  f"{info['live']:,} sections, {info['words']:,} words, {info['loaded']:,} {'featured' if whole else 'loaded'}"
                  + (f" ([contents]({t}/README.md))" if info["loaded"] or whole else ""), "",
                  f"| Chapter | In force | Words | {'Featured' if whole else 'Loaded'} |", "| --- | ---: | ---: | ---: |"]
        for ident, row in chapter_map[t].items():
            if not row["live"]:
                continue
            lines.append(f"| {row['label']} | {row['live']:,} | {row['words']:,} | {row['loaded'] or ''} |")
    write(os.path.join(out_dir, "usc", "MAP.md"), "\n".join(lines))
    return written, title_info, by_act, tot_live, tot_words, sum(len(v) for v in toc_rows.values())


# ---------------------------------------------------------------- Federal court rules

RULE_SETS = [  # (file, identifier prefix or None, set id, name, citation prefix)
    ("usc28a.xml", "/us/usc/t28a/courtRules/Civil", "civ", "Federal Rules of Civil Procedure", "Fed. R. Civ. P."),
    ("usc18a.xml", "/us/usc/t18a/courtRules/Crim", "crim", "Federal Rules of Criminal Procedure", "Fed. R. Crim. P."),
    ("usc28a.xml", "/us/usc/t28a/courtRules/Evid", "evid", "Federal Rules of Evidence", "Fed. R. Evid."),
    ("usc28a.xml", "/us/usc/t28a/courtRules/App", "app", "Federal Rules of Appellate Procedure", "Fed. R. App. P."),
    ("usc11a.xml", None, "bankr", "Federal Rules of Bankruptcy Procedure", "Fed. R. Bankr. P."),
]
RULE_DEAD = re.compile(r"Abrogated|\[Reserved\]|\[Transferred\]|^\s*\(Transferred|^\s*\[?Repealed", re.I)


def rule_label(el):
    num = title_case(ws(el.findtext(NS + "num") or "")).rstrip(".")
    head = title_case(el.findtext(NS + "heading") or "")
    return f"{num}. {head}" if num and head else (num or head)


def build_rules(args, out_dir):
    """The federal court rules, printed in the appendices to Titles 11, 18 and 28 of the Code."""
    a, b = args.release.split("-", 1)
    src = f"https://uscode.house.gov/download/releasepoints/us/pl/{a}/{b}/xml_uscAll@{args.release}.zip"
    roots, sets = {}, []
    for fn, prefix, sid, name, cite in RULE_SETS:
        path = os.path.join(args.usc_xml, fn)
        if not os.path.exists(path):
            continue
        root = roots.setdefault(fn, etree.parse(path).getroot())
        if prefix:
            box = root.find(f".//{NS}courtRules[@identifier='{prefix}']")
            rules = list(box.iter(NS + "courtRule")) if box is not None else []
        else:
            rules = list(root.iter(NS + "courtRule"))
        rows, seen = [], set()
        for r in rules:
            num = ws(r.findtext(NS + "num") or "")
            head = ws(r.findtext(NS + "heading") or "")
            m = re.match(r"^Rule\s+([0-9A-Za-z.\-]+?)\.?$", num)
            if not m or r.get("status") or RULE_DEAD.search(head):
                continue
            n = m.group(1)
            supp = next((x for x in r.iterancestors(NS + "level") if x.findtext(NS + "heading")), None)
            rcite = f"{cite} {n}"
            if supp is not None:   # the supplemental rules restart their numbering
                sh = (supp.findtext(NS + "heading") or "").upper()
                key = "adm" if "ADMIRALTY" in sh else "ss" if "SOCIAL SECURITY" in sh else \
                    re.sub(r"[^a-z0-9]+", "-", sh.lower()).strip("-")[:20]
                rcite = {"adm": f"Supp. Adm. R. {n}", "ss": f"Supp. Soc. Sec. R. {n}"}.get(key, f"{cite} {key} {n}")
                n = f"{key}-{n}"
            if n in seen:
                sys.exit(f"{name}: rule {n} appears twice")
            seen.add(n)
            body, w = section_text(r)
            if not w:
                continue
            chain = [x for x in reversed(list(r.iterancestors()))
                     if x.tag in (NS + "title", NS + "part", NS + "chapter", NS + "article", NS + "level") and x.findtext(NS + "heading")]
            article = ", ".join(rule_label(x) for x in chain) or None
            folder = os.path.join(out_dir, "rules", sid)
            fname = re.sub(r"[^A-Za-z0-9.-]+", "-", n).strip("-") + ".md"
            rel = os.path.relpath(os.path.join(folder, fname), REPO)
            heading = head.rstrip(".")
            fm = collections.OrderedDict([
                ("id", f"us/rules/{sid}/{n}"), ("citation", rcite), ("title", heading), ("place", PLACE),
                ("code", f"us/rules/{sid}"), ("article", article), ("as_of", args.release_note), ("status", "as_of_source"),
                ("words", w), ("index", "toc"), ("source", src),
            ])
            write(os.path.join(folder, fname), "\n".join([front_matter(fm), "", f"# {rcite}. {heading}", "", body]))
            rows.append({"id": fm["id"], "path": rel, "citation": fm["citation"], "title": heading, "place": PLACE,
                         "code": fm["code"], "article": article, "status": "as_of_source", "words": w})
        if not rows:
            continue
        write_toc(os.path.join(out_dir, "rules", sid, "toc.tsv"), rows)
        lines = [f"# {name}", "", f"Place: United States (`us`). Code id: `us/rules/{sid}`. {len(rows):,} rules in force, "
                 f"{sum(e['words'] for e in rows):,} words. Edition: the US Code as of {args.release_note} (the rules are printed "
                 "in its appendices), from the Office of the Law Revision Counsel's XML. The advisory committee notes are left out.", "",
                 "The Supreme Court writes these rules under the Rules Enabling Act (28 U.S.C. §§ 2071 to 2077); they take effect "
                 "unless Congress changes them. A proposal can change a rule the same way it changes a statute.", ""]
        cur = object()
        for e in rows:
            if e["article"] != cur:
                cur = e["article"]
                lines += ["", f"## {cur or 'Rules'}", ""]
            lines.append(f"- [{e['citation']}. {e['title']}]({os.path.basename(e['path'])}) · {e['words']:,} words")
        write(os.path.join(out_dir, "rules", sid, "README.md"), "\n".join(lines))
        sets.append((sid, name, rows))
        print(f"{name}: {len(rows)} rules", file=sys.stderr)
    if sets:
        lines = ["# Federal court rules", "",
                 "How cases move through the federal courts, from the appendices to Titles 11, 18 and 28 of the US Code. "
                 f"Edition: {args.release_note}.", "", "| Rules | Code id | Rules in force | Words |", "| --- | --- | ---: | ---: |"]
        for sid, name, rows in sets:
            lines.append(f"| [{name}]({sid}/README.md) | `us/rules/{sid}` | {len(rows):,} | {sum(e['words'] for e in rows):,} |")
        write(os.path.join(out_dir, "rules", "README.md"), "\n".join(lines))
    return sets


# ---------------------------------------------------------------- Constitution

ARTICLE_TITLES = {
    "preamble": "Preamble",
    "art-1-sec-1": "Legislative powers vested in Congress", "art-1-sec-2": "House of Representatives",
    "art-1-sec-3": "Senate", "art-1-sec-4": "Elections and meetings of Congress",
    "art-1-sec-5": "Rules and proceedings of each House", "art-1-sec-6": "Pay, privileges and other offices of members",
    "art-1-sec-7": "Revenue bills, passing laws and the veto", "art-1-sec-8": "Powers of Congress",
    "art-1-sec-9": "Limits on Congress", "art-1-sec-10": "Limits on the States",
    "art-2-sec-1": "The President: term, election, qualifications, pay and oath", "art-2-sec-2": "Powers of the President",
    "art-2-sec-3": "Duties of the President", "art-2-sec-4": "Impeachment",
    "art-3-sec-1": "Judicial power, courts and judges", "art-3-sec-2": "Jurisdiction of federal courts; jury trials",
    "art-3-sec-3": "Treason",
    "art-4-sec-1": "Full faith and credit", "art-4-sec-2": "Privileges and immunities; extradition",
    "art-4-sec-3": "New States; federal territory and property", "art-4-sec-4": "Republican government and protection of the States",
    "art-5": "Amending the Constitution", "art-6": "Debts, supremacy of federal law, and oaths", "art-7": "Ratification",
}
AMEND_TITLES = [
    "Freedom of religion, speech, press, assembly and petition", "Right to keep and bear arms", "Quartering of soldiers",
    "Searches and seizures", "Grand juries, double jeopardy, self-incrimination, due process and takings",
    "Rights of the accused in criminal trials", "Jury trial in civil cases", "Excessive bail and fines; cruel and unusual punishment",
    "Rights kept by the people", "Powers reserved to the States or the people", "Suits against States",
    "Election of the President and Vice President", "Abolition of slavery",
    "Citizenship, due process and equal protection; apportionment", "Right to vote regardless of race",
    "Federal income tax", "Election of Senators by the people", "Prohibition of alcohol (repealed by Amendment XXI)",
    "Right to vote regardless of sex", "Terms of office and presidential succession", "Repeal of Prohibition",
    "Two-term limit for the President", "Presidential electors for the District of Columbia",
    "No poll tax in federal elections", "Presidential disability and succession", "Right to vote at age 18",
    "Timing of congressional pay changes",
]


def roman(n):
    vals = [(10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]
    out = ""
    for v, s in vals:
        while n >= v:
            out += s
            n -= v
    return out


def from_roman(s):
    vals = {"I": 1, "V": 5, "X": 10, "L": 50}
    total, prev = 0, 0
    for ch in reversed(s):
        v = vals[ch]
        total = total - v if v < prev else total + v
        prev = max(prev, v)
    return total


def build_constitution(src_path, out_dir):
    raw = open(src_path, encoding="utf-8", errors="replace").read()
    raw = html.unescape(re.sub(r"<[^>]+>", "", raw))
    lines = raw.split("\n")

    # Pull footnote blocks (between two dashed rules) out of the running text, keyed by number.
    notes, text_lines, in_note, buf = {}, [], False, []
    for ln in lines:
        if re.match(r"^-{20,}\s*$", ln):
            if in_note:
                block = "\n".join(buf)
                for m in re.finditer(r"\\(\d+)\\(.*?)(?=\n\s*\*\s\*\s\*|\Z)", block, re.S):
                    notes[int(m.group(1))] = ws(m.group(2))
                buf = []
            in_note = not in_note
            continue
        (buf if in_note else text_lines).append(ln)
    text = "\n".join(text_lines)
    start = text.index("We the People")
    end = text.index("PROPOSED AMENDMENTS TO THE CONSTITUTION NOT RATIFIED")
    text = text[start:end]

    # Split into parts: preamble, Article I..VII (by section), signatures, amendments.
    parts = []  # (id, citation, title, body text, note numbers, extra)
    art_re = re.compile(r"^\s+Article\s+\[?([IVX]+)\.?\]?\.?(?:\\\d+\\)?\s*$", re.M)
    marks = list(art_re.finditer(text))
    pre = text[:marks[0].start()]
    amend_start = text.find("ARTICLES IN ADDITION TO, AND AMENDMENT OF")
    chunks = []
    for i, m in enumerate(marks):
        stop = marks[i + 1].start() if i + 1 < len(marks) else len(text)
        if m.start() < amend_start < stop:
            stop = amend_start
        chunks.append((m.group(1), m.start() > amend_start, m.group(0), text[m.end():stop]))

    def clean_block(s):
        # Drop the ratification history that follows each amendment, and signatures.
        s = re.split(r"\n\s*(Proposal and Ratification|Certification of Validity|done in Convention|\[Editorial note)", s)[0]
        return s

    def paragraphs(s):
        """Split on indented paragraph starts; join wrapped lines; mark clauses."""
        s = s.strip("\n")
        paras, cur = [], []
        for ln in s.split("\n"):
            if not ln.strip():
                if cur:
                    paras.append(" ".join(cur))
                    cur = []
                continue
            if re.match(r"^ {4}\S", ln) and cur:
                paras.append(" ".join(cur))
                cur = []
            cur.append(ln.strip())
        if cur:
            paras.append(" ".join(cur))
        return [ws(p) for p in paras if ws(p)]

    used_notes = []

    def mark(p):
        # Clause numbers (\2\ at the start of a paragraph or after "Section N.") were added by
        # GPO and are not in the original; show them as [2]. Other \n\ are footnote references.
        p = re.sub(r"^(Section \d+\.\s*)?\\(\d+)\\", lambda m: (m.group(1) or "") + f"[{m.group(2)}] ", p)
        def fn(m):
            n = int(m.group(1))
            if n in notes:
                used_notes.append(n)
                return f"[^{n}]"
            return ""
        p = re.sub(r"\\(\d+)\\", fn, p)
        p = re.sub(r"\\([a-z]{1,3})\\", r"\1", p)  # superscript letters in abbreviations (Presid\t\)
        p = p.replace("--", "\u2014").replace("``", "\u201c").replace("''", "\u201d")
        return ws(p)

    def emit(pid, citation, title, paras, extra=None):
        used_notes.clear()
        body = [mark(p) for p in paras]
        nn = list(dict.fromkeys(used_notes))
        fn_lines = []
        for n in nn:
            body_txt = notes[n]
            body = [b.replace(f"[^{n}]", f"[^{nn.index(n) + 1}]") for b in body]
            fn_lines.append(f"[^{nn.index(n) + 1}]: {body_txt}")
        parts.append((pid, citation, title, body, fn_lines, extra or {}))

    emit("preamble", "U.S. Const. pmbl.", ARTICLE_TITLES["preamble"], paragraphs(pre))
    for numeral, is_amend, _, chunk in chunks:
        n = from_roman(numeral)
        raw_chunk = chunk
        chunk = clean_block(chunk)
        if not is_amend:
            secs = re.split(r"(?m)^ {4}(?=Section \d+\.)", chunk)
            secs = [s for s in secs if s.strip()]
            if len(secs) > 1 or secs[0].lstrip().startswith("Section"):
                for s in secs:
                    sm = re.match(r"\s*Section (\d+)\.", s)
                    if not sm:
                        continue
                    sn = int(sm.group(1))
                    pid = f"art-{n}-sec-{sn}"
                    emit(pid, f"U.S. Const. art. {numeral}, § {sn}", ARTICLE_TITLES[pid], paragraphs("    " + s.strip()))
            else:
                pid = f"art-{n}"
                emit(pid, f"U.S. Const. art. {numeral}", ARTICLE_TITLES[pid], paragraphs(chunk))
        else:
            ratified = None
            hay = raw[raw.find("The first ten amendments"):] if n <= 10 else raw_chunk
            rm = re.search(r"Ratification was completed on ([A-Z][a-z]+ \d{1,2}, \d{4})", hay)
            if rm:
                ratified = rm.group(1)
            emit(f"amend-{n}", f"U.S. Const. amend. {numeral}", AMEND_TITLES[n - 1], paragraphs(chunk),
                 {"ratified": ratified})

    # Article VII: the closing attestation is part of the signed document.
    for i, p in enumerate(parts):
        if p[0] == "art-7":
            tail = text[text.find("done in Convention"):text.find("In witness whereof")]
            parts[i] = (p[0], p[1], p[2], p[3] + [ws(tail),
                        "In witness whereof We have hereunto subscribed our Names, [signed by George Washington, "
                        "President and deputy from Virginia, and by the deputies of twelve States]"], p[4], p[5])

    cdir = os.path.join(out_dir, "constitution")
    rows = []
    order = 0
    for pid, citation, title, body, fns, extra in parts:
        order += 1
        w = nwords(" ".join(body))
        fm = collections.OrderedDict([
            ("id", f"us/constitution/{pid}"), ("citation", citation), ("title", title), ("place", PLACE),
            ("code", "us/constitution"),
            ("article", "Amendments" if pid.startswith("amend") else ("Preamble" if pid == "preamble" else f"Article {roman(int(pid.split('-')[1]))}")),
            ("act", "Constitution of the United States"), ("topic", "government"),
            ("as_of", "As amended through the 27th Amendment (1992), H. Doc. 110-50"),
            ("status", "as_of_source"), ("words", w), ("source", CONST_SOURCE),
        ])
        heading = citation.replace("U.S. Const. ", "").replace("pmbl.", "Preamble")
        heading = heading[0].upper() + heading[1:]
        lines = [front_matter(fm), "", f"# {heading}. {title}", ""]
        if extra.get("ratified"):
            lines += [f"*Ratified:* {extra['ratified']}", ""]
        if pid == "amend-18":
            lines += ["> **Repealed.** Amendment XXI, section 1, repealed this amendment in 1933.", ""]
        lines += ["\n\n".join(body)]
        if fns:
            lines += ["", "\n".join(fns)]
        fname = f"{pid}.md"
        write(os.path.join(cdir, fname), "\n".join(lines))
        rows.append({"id": fm["id"], "path": os.path.join(os.path.relpath(out_dir, REPO), "constitution", fname), "citation": citation,
                     "title": title, "article": fm["article"], "words": w})

    lines = ["# Constitution of the United States", "",
             "Place: United States (`us`). Code id: `us/constitution`. Text: The Constitution of the United States of America, "
             f"As Amended, House Document 110-50, from the [Government Publishing Office]({CONST_SOURCE}). "
             "No amendment has been ratified since the 27th, in 1992.", "",
             "One file per section of each article, and one per amendment. Clause numbers in brackets, like [2], were added by "
             "the printers and are not in the original; footnotes are the Government Publishing Office's notes on text that "
             "later amendments changed. Section titles are ours, for finding things; they are not part of the text.", "",
             "Changing the Constitution takes an amendment under Article V: two-thirds of both Houses of Congress (or a convention "
             "called by two-thirds of the States), then ratification by three-fourths of the States. A proposal here can be written "
             "as that amendment.", ""]
    cur = None
    for r in rows:
        if r["article"] != cur:
            cur = r["article"]
            lines += ["", f"## {cur}", ""]
        lines.append(f"- [{r['citation']}. {r['title']}]({os.path.basename(r['path'])}) · {r['words']} words")
    write(os.path.join(cdir, "README.md"), "\n".join(lines))
    return rows


# ---------------------------------------------------------------- Code of Federal Regulations

ECFR_PART = "https://www.ecfr.gov/api/versioner/v1/full/{date}/title-{t}.xml?part={p}{sp}"


FN_KEY = r"\d+[a-z]?|[a-z]"   # eCFR footnote numbers: 1, 31a, and sometimes a letter
CFR_INLINE = {"E", "I", "B", "SU", "sup", "sub", "FTREF", "br", "AC", "SB", "PRTPAGE", "URL", "a", "span", "em", "strong", "img"}


class CfrRenderer:
    """Render one eCFR <DIV8 TYPE="SECTION"> as markdown paragraphs, words verbatim."""

    def __init__(self):
        self.notes = []
        self.fnmap = {}
        self.fnkeys = set()  # numbers of this section's own footnotes

    def mark(self, key):
        key = key or f"auto{len(self.fnmap) + 1}"
        self.fnmap.setdefault(key, len(self.fnmap) + 1)
        return f"[^{self.fnmap[key]}]"

    def inline(self, e):
        parts = [e.text or ""]
        kids = list(e)
        skip = False
        for i, c in enumerate(kids):
            tag = c.tag if isinstance(c.tag, str) else ""
            nxt = kids[i + 1] if i + 1 < len(kids) else None
            if skip:  # an <FTREF/> already handled with the <SU> number before it
                skip = False
            elif tag == "SU" and ((nxt is not None and nxt.tag == "FTREF" and not (c.tail or "").strip())
                                  or ws("".join(c.itertext())) in self.fnkeys):
                # eCFR marks a footnote as <SU>1</SU><FTREF/> (or <SU>2 3</SU><FTREF/> for two); the note starts with <SU>1</SU>
                keys = re.split(r"[\s,]+", ws("".join(c.itertext())))
                parts.append("".join(self.mark(k) for k in keys if k) if all(re.fullmatch(FN_KEY, k) for k in keys if k)
                             else self.mark(ws("".join(c.itertext()))))
                skip = nxt is not None and nxt.tag == "FTREF"
            elif tag in ("SU", "sup"):  # a plain superscript, e.g. 10<SU>4</SU>
                parts.append("^" + ws("".join(c.itertext())))
            elif tag == "FTREF":
                parts.append(self.mark(ws("".join(c.itertext()))))
            elif tag == "br":
                parts.append(" ")
            elif tag == "FTNT":
                pass   # a footnote inside a paragraph: cfr_section adds it at the end
            elif tag == "img":
                parts.append(" [image in the official text] ")
            elif tag:
                parts.append(self.inline(c))
            parts.append(c.tail or "")
        return "".join(parts)

    def table(self, t):
        rows = []
        for tr in t.iter("TR"):
            cells = [ws(self.inline(td)).replace("|", "\\|") for td in tr if td.tag in ("TD", "TH")]
            if any(cells):
                rows.append(cells)
        if not rows:
            return []
        width = max(len(r) for r in rows)
        rows = [r + [""] * (width - len(r)) for r in rows]
        out = ["| " + " | ".join(rows[0]) + " |", "|" + " --- |" * width] + ["| " + " | ".join(r) + " |" for r in rows[1:]]
        return ["\n".join(out)]

    def blocks(self, e):
        paras = []
        for c in e:
            tag = c.tag if isinstance(c.tag, str) else ""
            if tag in ("HEAD", "CITA", "SECAUTH", "EFFDNOT", "FTNT", "XREF") or not tag:
                continue
            if tag in ("P", "APPRO", "PSPACE", "HED", "CAPTION", "MATH", "FR", "PARAUTH") or tag.startswith(("FP", "HD")) \
                    or all(isinstance(k.tag, str) and k.tag in CFR_INLINE for k in c):
                # a paragraph: P, FP-DASH form lines, HD headings, or any element that holds only text and inline marks
                t = ws(self.inline(c))
                if t:
                    paras.append("\\" + t if t.startswith("#") else t)   # "# of stories" is text, not a markdown heading
            elif tag == "TABLE":
                cap = c.find("CAPTION")
                if cap is not None and ws(self.inline(cap)):
                    paras.append(ws(self.inline(cap)))
                paras += self.table(c)
            elif tag == "img":
                paras.append("[Image in the official text.]")
            else:  # NOTE, EDNOTE, EXAMPLE, EXTRACT, DIV wrappers
                if ws(c.text):
                    paras.append(ws(c.text))
                paras += self.blocks(c)
        return paras


def cfr_section(sec):
    r = CfrRenderer()
    for f in sec.iter("FTNT"):
        for p in f.iter("P"):
            m = re.match(rf"^({FN_KEY})\s", ws("".join(p.itertext())))
            if m:
                r.fnkeys.add(m.group(1))
    paras = r.blocks(sec)
    for f in sec.iter("FTNT"):
        for p in f.iter("P"):
            txt = ws("".join(p.itertext()))
            m = re.match(rf"^({FN_KEY})\s+(.*)$", txt) or re.match(r"^(\d+)\s*(.*)$", txt)
            key = m.group(1) if m else str(len(r.notes) + 1)
            n = r.fnmap.setdefault(key, len(r.fnmap) + 1)
            r.notes.append(f"[^{n}]: {m.group(2) if m else txt}")
    effd = [ws(r.inline(x)) for x in sec.iter("EFFDNOT")]
    # eCFR lists amendments published in the Federal Register that are not yet in this text (or were delayed) as <XREF> lines
    pending = [ws("".join(x.itertext())) for x in sec if x.tag == "XREF"]
    body = "\n\n".join(paras)
    if pending:
        body = f"*Amendment note (eCFR):* {' '.join(pending)}\n\n" + body
    if effd:
        body += "\n\n" + "\n\n".join(f"*Effective date note (eCFR):* {re.sub(r'^Effective Date Note:\s*', '', t)}" for t in effd)
    if r.notes:
        body += "\n\n" + "\n".join(r.notes)
    credit = " ".join(ws("".join(c.itertext())) for c in sec.iter("CITA"))
    auth = " ".join(ws("".join(c.itertext())) for c in sec.iter("SECAUTH"))
    return body, nwords(" ".join(paras)), credit, auth


def cfr_label(div):
    head = ws("".join(div.findtext("HEAD") or ""))
    m = re.match(r"^(PART|Subpart)\s+([^\u2014\-—]+)[\u2014—-]+\s*(.*)$", head)
    if not m:
        return head
    kind = "Part" if m.group(1) == "PART" else "Subpart"
    return f"{kind} {m.group(2).strip()}. {title_case(m.group(3))}".rstrip(". ")


def build_cfr(args, cfg, out_dir):
    regs = cfg.get("regulations") or []
    written, by_reg = [], collections.defaultdict(list)
    if not regs:
        return written, by_reg
    titles_meta = json.load(open(os.path.join(args.ecfr_dir, "titles.json"), encoding="utf-8"))["titles"]
    tname = {str(t["number"]): t["name"] for t in titles_meta}
    for reg in regs:
        t, part, sub = str(reg["title"]), str(reg["part"]), reg.get("subpart") or ""
        path = os.path.join(args.ecfr_dir, f"t{t}p{part}{sub}.xml")
        root = etree.parse(path).getroot()
        part_div = root if root.get("TYPE") == "PART" else root.find(".//*[@TYPE='PART']")
        src = ECFR_PART.format(date=args.ecfr_date, t=t, p=part, sp=f"&subpart={sub}" if sub else "")
        for sec in root.iter("DIV8"):
            if sec.get("TYPE") != "SECTION":
                continue
            head = ws("".join(sec.findtext("HEAD") or ""))
            m = re.match(r"^§+\s*([\w.\-]+)\s+(.*)$", head)
            if not m or re.search(r"\[Reserved\]", head):
                continue
            num, heading = m.group(1), m.group(2).rstrip(".")
            if any(a.tag.startswith("DIV9") for a in sec.iterancestors()):
                continue
            body, w, credit, auth = cfr_section(sec)
            if w == 0:
                continue
            chain = [a for a in reversed(list(sec.iterancestors())) if a.get("TYPE") in ("PART", "SUBPART", "SUBJGRP")]
            article = ", ".join(cfr_label(a) for a in chain if a.get("TYPE") in ("PART", "SUBPART")) or None
            folder = os.path.join(out_dir, "cfr", t, f"part-{part.lower()}")
            fname = re.sub(r"[^A-Za-z0-9.-]+", "-", num).strip("-") + ".md"
            rel = os.path.relpath(os.path.join(folder, fname), REPO)
            fm = collections.OrderedDict([
                ("id", f"us/cfr/{t}/{num}"), ("citation", f"{t} C.F.R. § {num}"), ("title", heading),
                ("place", PLACE), ("code", f"us/cfr/{t}"), ("article", article), ("act", reg["name"]),
                ("topic", reg["topic"]), ("as_of", f"eCFR, up to date as of {args.ecfr_date}"),
                ("status", "as_of_source"), ("words", w), ("source", src),
            ])
            lines = [front_matter(fm), "", f"# {t} C.F.R. § {num}. {heading}", ""]
            if credit:
                lines += [f"*Source:* {credit}", ""]
            if auth:
                lines += [f"*Authority:* {auth}", ""]
            lines += [body]
            write(os.path.join(folder, fname), "\n".join(lines))
            e = {"id": fm["id"], "path": rel, "citation": fm["citation"], "title": heading, "article": article,
                 "words": w, "act": reg["name"], "topic": reg["topic"], "title_no": t, "part": part}
            written.append(e)
            by_reg[reg["name"]].append(e)
        print(f"{t} CFR part {part}{' subpart ' + sub if sub else ''}: {len(by_reg[reg['name']])} sections", file=sys.stderr)

    for t in dict.fromkeys(e["title_no"] for e in written):
        es = [e for e in written if e["title_no"] == t]
        lines = [f"# Title {t} of the Code of Federal Regulations. {tname.get(t, '')}".rstrip(". "), "",
                 f"Federal regulations. Place: United States (`us`). Code id for new sections: `us/cfr/{t}`. "
                 f"Edition: eCFR, up to date as of {args.ecfr_date}.", "",
                 "Regulations are rules written by federal agencies under the authority of a statute. They change through "
                 "agency rulemaking (a proposed rule, public comments, then a final rule), not a vote of Congress. Only the parts "
                 "listed here are loaded, section text only (appendices are left out).", ""]
        for name in dict.fromkeys(e["act"] for e in es):
            aes = [e for e in es if e["act"] == name]
            lines += ["", f"## {name}", ""]
            cur = None
            for e in aes:
                if e["article"] != cur:
                    cur = e["article"]
                    lines += ["", f"### {cur or 'Sections'}", ""]
                lines.append(f"- [{e['citation']}. {e['title']}]({os.path.relpath(e['path'], os.path.join(os.path.relpath(out_dir, REPO), 'cfr', t))}) · {e['words']} words")
        write(os.path.join(out_dir, "cfr", t, "README.md"), "\n".join(lines))
    lines = ["# Code of Federal Regulations", "",
             f"Selected federal regulations that carry out the acts loaded in `../usc/`. Source: the eCFR, the Office of the "
             f"Federal Register's continuously updated edition (https://www.ecfr.gov), up to date as of {args.ecfr_date}. "
             f"{len(written):,} sections, {sum(e['words'] for e in written):,} words. Chosen in `data/ingest/us_baseline.json`.", "",
             "| Regulation | Where | Sections | Words |", "| --- | --- | ---: | ---: |"]
    for reg in regs:
        es = by_reg.get(reg["name"], [])
        if es:
            where = f"{reg['title']} C.F.R. part {reg['part']}" + (f", subpart {reg['subpart']}" if reg.get("subpart") else "")
            lines.append(f"| [{reg['name']}]({reg['title']}/README.md#{gh_anchor(reg['name'])}) | {where} | {len(es):,} | {sum(e['words'] for e in es):,} |")
    write(os.path.join(out_dir, "cfr", "README.md"), "\n".join(lines))
    return written, by_reg


ECFR_BULK = "https://www.govinfo.gov/bulkdata/ECFR/title-{t}/ECFR-title{t}.xml"
BUCKET_OVER = 2000   # a part with more sections than this is split into folders by section number


def cfr_bucket(num, width):
    """'1.401(a)-1' in a part split by 100s -> '400-499' (the number after the part's dot)."""
    tail = num.split(".", 1)[1] if "." in num else num
    m = re.match(r"^(\d+)", tail)
    lo = (int(m.group(1)) // width) * width if m else 0
    return f"{lo}-{lo + width - 1}"


def cfr_head(head, part):
    """A section's HEAD -> (number used in its id, number as cited, heading), or None for a reserved or unnumbered one.
    Most heads read '§ 100.500 Discriminatory effect.'; Title 48 (procurement) leaves out the §, a few sections have
    no heading, and a few accounting systems number their sections 'Section 03' within a part."""
    head = re.sub(r"^§+\s*(?:&?thnsp;)?\s*", "§ ", head)
    if re.search(r"\[Reserved\]", head):
        return None
    m = re.match(r"^§ ([0-9A-Za-z][\w.\-()]*?)\.?(?:\s+(.*))?$", head) or \
        re.match(r"^(\d[\w\-()]*\.[\w.\-()]*?)\.?(?:\s+(.*))?$", head)
    if m:
        return m.group(1), m.group(1), (m.group(2) or "").rstrip(".")
    m = re.match(r"^Section\s+(\w+)\.?(?:\s+(.*))?$", head)
    if m:
        return f"{part}-section-{m.group(1)}", f"part {part}, section {m.group(1)}", (m.group(2) or "").rstrip(".")
    return None


def build_cfr_bulk(args, cfg, out_dir):
    """Every section of every title of the Code of Federal Regulations, from the eCFR's bulk XML on govinfo.gov.
    The regulations listed in us_baseline.json keep their name and topic and go into data/registry/index.json."""
    regs = cfg.get("regulations") or []
    want = {}
    for reg in regs:
        want.setdefault((str(reg["title"]), str(reg["part"])), []).append(reg)
    titles_meta = json.load(open(os.path.join(args.ecfr_bulk, "titles.json"), encoding="utf-8"))["titles"]
    tname = {str(t["number"]): t["name"] for t in titles_meta}
    files = sorted(glob.glob(os.path.join(args.ecfr_bulk, "ECFR-title*.xml")),
                   key=lambda f: int(re.search(r"title(\d+)\.xml$", f).group(1)))
    written, by_reg, titles = [], collections.defaultdict(list), collections.OrderedDict()
    for path in files:
        t = re.search(r"title(\d+)\.xml$", path).group(1)
        root = etree.parse(path, etree.XMLParser(huge_tree=True)).getroot()
        amd = ws(root.findtext(".//AMDDATE") or "")
        src = ECFR_BULK.format(t=t)
        rows, parts, seen_num = [], collections.OrderedDict(), collections.Counter()
        for part_div in root.iter("DIV5"):
            if part_div.get("TYPE") != "PART":
                continue
            part = part_div.get("N") or ""
            secs = []
            for sec in part_div.iter("DIV8"):
                if sec.get("TYPE") != "SECTION" or any(a.tag == "DIV9" for a in sec.iterancestors()):
                    continue
                parsed = cfr_head(ws("".join(sec.findtext("HEAD") or "")), part)
                if not parsed:
                    continue
                body, w, credit, auth = cfr_section(sec)
                if w == 0:
                    continue
                num, cnum, heading = parsed
                seen_num[num] += 1
                nth = seen_num[num]
                sid = num if nth == 1 else f"{num}-{ORDINAL.get(nth, str(nth))}"
                sub_div = next((a for a in sec.iterancestors("DIV6") if a.get("TYPE") == "SUBPART"), None)
                sub = sub_div.get("N") if sub_div is not None else ""
                reg = next((r for r in want.get((t, part), []) if not r.get("subpart") or r["subpart"] == sub), None)
                chain = [a for a in reversed(list(sec.iterancestors())) if a.get("TYPE") in ("PART", "SUBPART")]
                article = ", ".join(cfr_label(a) for a in chain) or None
                secs.append(dict(num=num, cnum=cnum, sid=sid, nth=nth, heading=heading, body=body, w=w, credit=credit, auth=auth,
                                 reg=reg, article=article))
            if not secs:
                continue
            width = 0
            if len(secs) > BUCKET_OVER:
                for width in (10, 100, 1000, 10000):
                    if max(collections.Counter(cfr_bucket(x["num"], width) for x in secs).values()) <= 1000:
                        break
            pslug = f"part-{re.sub(r'[^a-z0-9.-]+', '-', part.lower())}"
            plabel = cfr_label(part_div)
            fold_seen = {}
            for x in secs:
                folder = os.path.join(out_dir, "cfr", t, pslug, *([cfr_bucket(x["num"], width)] if width else []))
                fname = re.sub(r"[^A-Za-z0-9.-]+", "-", x["sid"]).strip("-") + ".md"
                if fold_seen.setdefault((folder, fname.lower()), fname) != fname:
                    sys.exit(f"{t} CFR part {part}: {fname} and {fold_seen[(folder, fname.lower())]} differ only in case")
                rel = os.path.relpath(os.path.join(folder, fname), REPO)
                reg = x["reg"]
                cite = (f"{t} C.F.R. § {x['cnum']}" if x["cnum"] == x["num"] else f"{t} C.F.R. {x['cnum']}") + \
                    (f" (the {ORDINAL.get(x['nth'], str(x['nth']))} section {x['cnum']})" if x["nth"] > 1 else "")
                fm = collections.OrderedDict([
                    ("id", f"us/cfr/{t}/{x['sid']}"), ("citation", cite), ("title", x["heading"]),
                    ("place", PLACE), ("code", f"us/cfr/{t}"), ("article", x["article"]),
                    ("act", reg["name"] if reg else None), ("topic", reg["topic"] if reg else None),
                    ("as_of", f"eCFR, up to date as of {args.ecfr_date}"), ("status", "as_of_source"), ("words", x["w"]),
                    ("index", None if reg else "toc"), ("source", src),
                ])
                lines = [front_matter(fm), "", f"# {cite}. {x['heading']}".rstrip(". "), ""]
                if x["credit"]:
                    lines += [f"*Source:* {x['credit']}", ""]
                if x["auth"]:
                    lines += [f"*Authority:* {x['auth']}", ""]
                lines += [x["body"]]
                write(os.path.join(folder, fname), "\n".join(lines))
                e = {"id": fm["id"], "path": rel, "citation": cite, "title": x["heading"], "place": PLACE,
                     "code": fm["code"], "article": x["article"], "status": "as_of_source", "words": x["w"],
                     "act": reg["name"] if reg else None, "topic": reg["topic"] if reg else None, "title_no": t,
                     "part": part, "pslug": pslug}
                rows.append(e)
                parts.setdefault(pslug, {"label": plabel, "rows": []})["rows"].append(e)
                if reg:
                    written.append(e)
                    by_reg[reg["name"]].append(e)
        if not rows:
            continue
        write_toc(os.path.join(out_dir, "cfr", t, "toc.tsv"), rows)
        for pslug, pinfo in parts.items():
            pr = pinfo["rows"]
            pl = [f"# {t} C.F.R. {pinfo['label']}", "",
                  f"[Title {t}. {tname.get(t, '')}](../README.md). Code id: `us/cfr/{t}`. {len(pr):,} sections, "
                  f"{sum(e['words'] for e in pr):,} words. Edition: eCFR, up to date as of {args.ecfr_date}.", ""]
            cur = object()
            for e in pr:
                if e["article"] != cur:
                    cur = e["article"]
                    pl += ["", f"## {cur or 'Sections'}", ""]
                star = f" · featured: {e['act']}" if e["act"] else ""
                pl.append(f"- [{e['citation']}. {e['title']}]({os.path.relpath(e['path'], os.path.join(os.path.relpath(out_dir, REPO), 'cfr', t, pslug))}) · {e['words']:,} words{star}")
            write(os.path.join(out_dir, "cfr", t, pslug, "README.md"), "\n".join(pl))
        es = [e for e in written if e["title_no"] == t]
        lines = [f"# Title {t} of the Code of Federal Regulations. {tname.get(t, '')}".rstrip(". "), "",
                 f"Federal regulations. Place: United States (`us`). Code id for new sections: `us/cfr/{t}`. "
                 f"Edition: eCFR, up to date as of {args.ecfr_date} (this title last amended {amd}). "
                 f"Source: [eCFR bulk XML on govinfo.gov]({src}).", "",
                 f"All {len(rows):,} sections of the title's {len(parts):,} parts are here ({sum(e['words'] for e in rows):,} words), "
                 "one file per section in a folder per part. [toc.tsv](toc.tsv) lists every section with its id and file; each "
                 "part's README lists its sections. Appendices and reserved sections are left out.", "",
                 "Regulations are rules written by federal agencies under the authority of a statute. They change through "
                 "agency rulemaking (a proposed rule, public comments, then a final rule), not a vote of Congress.", "",
                 "## Parts", "", "| Part | Sections | Words |", "| --- | ---: | ---: |"]
        for pslug, pinfo in parts.items():
            lines.append(f"| [{pinfo['label']}]({pslug}/README.md) | {len(pinfo['rows']):,} | {sum(e['words'] for e in pinfo['rows']):,} |")
        if es:
            lines += ["", "## Featured regulations", "",
                      "These parts are picked in `data/ingest/us_baseline.json`; their sections are also listed in "
                      "`data/registry/index.json` with a topic.", ""]
        for name in dict.fromkeys(e["act"] for e in es):
            aes = [e for e in es if e["act"] == name]
            lines += ["", f"## {name}", ""]
            cur = None
            for e in aes:
                if e["article"] != cur:
                    cur = e["article"]
                    lines += ["", f"### {cur or 'Sections'}", ""]
                lines.append(f"- [{e['citation']}. {e['title']}]({os.path.relpath(e['path'], os.path.join(os.path.relpath(out_dir, REPO), 'cfr', t))}) · {e['words']} words")
        write(os.path.join(out_dir, "cfr", t, "README.md"), "\n".join(lines))
        titles[t] = {"name": tname.get(t, ""), "sections": len(rows), "words": sum(e["words"] for e in rows),
                     "parts": len(parts), "amended": amd}
        print(f"{t} CFR: {len(rows):,} sections in {len(parts):,} parts", file=sys.stderr)
        del root
    tot = sum(v["sections"] for v in titles.values())
    totw = sum(v["words"] for v in titles.values())
    lines = ["# Code of Federal Regulations", "",
             f"Every federal regulation in force: {tot:,} sections and {totw:,} words in {len(titles)} titles. Source: the eCFR, the "
             "Office of the Federal Register's continuously updated edition (https://www.ecfr.gov), from its bulk XML on "
             f"govinfo.gov, up to date as of {args.ecfr_date}. Section ids look like `us/cfr/24/100.500` (24 C.F.R. § 100.500); "
             "each title's `toc.tsv` lists every section.", "",
             "| Title | Parts | Sections | Words | Last amended |", "| --- | ---: | ---: | ---: | --- |"]
    for t, v in titles.items():
        lines.append(f"| [Title {t}. {v['name']}]({t}/README.md) | {v['parts']:,} | {v['sections']:,} | {v['words']:,} | {v['amended']} |")
    lines += ["", "## Featured regulations", "",
              "Picked in `data/ingest/us_baseline.json` because they carry out the featured acts in `../usc/`; also listed in "
              "`data/registry/index.json` with a topic.", "",
              "| Regulation | Where | Sections | Words |", "| --- | --- | ---: | ---: |"]
    for reg in regs:
        es = by_reg.get(reg["name"], [])
        if es:
            where = f"{reg['title']} C.F.R. part {reg['part']}" + (f", subpart {reg['subpart']}" if reg.get("subpart") else "")
            lines.append(f"| [{reg['name']}]({reg['title']}/README.md#{gh_anchor(reg['name'])}) | {where} | {len(es):,} | {sum(e['words'] for e in es):,} |")
    write(os.path.join(out_dir, "cfr", "README.md"), "\n".join(lines))
    missing = [r["name"] for r in regs if not by_reg.get(r["name"])]
    if missing:
        sys.exit(f"featured regulations not found in the bulk files: {missing}")
    return written, by_reg, titles


# ---------------------------------------------------------------- national README

TOPIC_NAMES = collections.OrderedDict([
    ("government", "Government and elections"), ("civil-rights", "Civil rights"), ("zoning", "Zoning and land use"),
    ("housing", "Housing"), ("environment", "Environment"), ("transport", "Transport"), ("business", "Work, business and consumers"),
    ("health", "Health and food"), ("public-safety", "Public safety"), ("education", "Education"), ("taxes", "Taxes"),
    ("other", "Other national issues"),
])


def gh_anchor(heading):
    """The anchor GitHub gives a markdown heading."""
    h = heading.strip().lower()
    h = re.sub(r"[^\w\- ]", "", h)
    return h.replace(" ", "-")


def cite_range(es):
    """'42 U.S.C. §§ 3601 to 3631' style label, one group per title."""
    if len(es) <= 3:
        return "; ".join(e["citation"] for e in es)
    out = []
    for t in dict.fromkeys(e["title_no"] for e in es):
        g = [e for e in es if e["title_no"] == t]
        if len(g) == 1:
            out.append(g[0]["citation"])
        else:
            out.append(f"{t} U.S.C. §§ {g[0]['citation'].split('§ ')[1]} to {g[-1]['citation'].split('§ ')[1]}")
    return "; ".join(out)


def build_readme(out_dir, cfg, const_rows, written, title_info, by_act, tot_live, tot_words, release_note,
                 cfr_written=(), by_reg=None, ecfr_date=None, whole=None):
    """`whole`: for the full build, {"cfr": {title: stats}, "rules": [(id, name, rows)]}."""
    by_reg = by_reg or {}
    cw = sum(r["words"] for r in const_rows)
    uw = sum(e["words"] for e in written)
    rw = sum(e["words"] for e in cfr_written)
    if whole:
        cfr_n = sum(v["sections"] for v in whole["cfr"].values())
        cfr_w = sum(v["words"] for v in whole["cfr"].values())
        rules_n = sum(len(r) for _, _, r in whole["rules"])
        rules_w = sum(sum(e["words"] for e in r) for _, _, r in whole["rules"])
        all_n = len(const_rows) + tot_live + cfr_n + rules_n
        all_w = cw + tot_words + cfr_w + rules_w
        lines = ["# United States: the national layer", "",
                 f"All federal law in force, {all_n:,} sections and {all_w:,} words, text verbatim from the federal "
                 "government's own publications:", "",
                 f"- [The Constitution](constitution/README.md): {len(const_rows)} files, {cw:,} words.",
                 f"- [The United States Code](usc/README.md): every section in force, {tot_live:,} sections, {tot_words:,} words.",
                 f"- [The Code of Federal Regulations](cfr/README.md): every regulation in force, {cfr_n:,} sections, {cfr_w:,} words.",
                 f"- [The federal court rules](rules/README.md): civil, criminal, evidence, appellate and bankruptcy, "
                 f"{rules_n:,} rules, {rules_w:,} words.", "",
                 "Place id: `us`. Each file has its section id in the front matter. Each title or rule set has a `toc.tsv` "
                 "listing every section with its id and file. Where each source comes from and how to refresh it: "
                 "[sources/](" + os.path.relpath(os.path.join(REPO, "sources", "details.md"), out_dir) + ").", "",
                 f"Featured below by topic: {len(cfg['acts'])} acts and {len(cfg.get('regulations') or [])} sets of regulations "
                 f"({len(written) + len(cfr_written):,} sections), picked because they shape daily life or because the towns "
                 "and states in this repo work inside them. Featured sections are also listed in `data/registry/index.json`. The "
                 "picks live in `data/ingest/us_baseline.json`.", "",
                 "## The Constitution", "",
                 f"- [Constitution of the United States](constitution/README.md): preamble, 7 articles and 27 amendments, "
                 f"{len(const_rows)} files, {cw:,} words. Code id `us/constitution`.", ""]
    else:
        lines = None
    if lines is None:
        lines = ["# United States: the national layer", "",
             f"The federal baseline: the Constitution, {len(cfg['acts'])} federal acts from the United States Code and "
             f"{len(cfg.get('regulations') or [])} sets of federal regulations that carry them out, "
             f"{len(const_rows) + len(written) + len(cfr_written):,} sections and {cw + uw + rw:,} words, text verbatim from the "
             "federal government's own publications. Place id: `us`. Each file has its section id in the front matter; "
             "`data/registry/index.json` lists them all. Where each source comes from and how to refresh it: "
             "[sources/](" + os.path.relpath(os.path.join(REPO, "sources", "details.md"), out_dir) + ").", "",
             "These acts were picked because they shape daily life, or because the towns and states in this repo work inside "
             "them (fair housing and religious land use limit local zoning; the Clean Water Act sets the stormwater rules "
             "towns enforce; transit and highway law decide how federal money reaches them). This is a starting set, "
             f"not the whole Code: {len(written):,} of its {tot_live:,} sections in force. "
             "[usc/MAP.md](usc/MAP.md) lists every title and chapter; ask for more in an issue.", "",
             "## The Constitution", "",
             f"- [Constitution of the United States](constitution/README.md): preamble, 7 articles and 27 amendments, "
             f"{len(const_rows)} files, {cw:,} words. Code id `us/constitution`.", ""]
    for topic, tname in TOPIC_NAMES.items():
        acts = [a for a in cfg["acts"] if a["topic"] == topic]
        if not acts:
            continue
        lines += ["", f"## {tname}", "", "| Act | Where | Sections | Words |", "| --- | --- | ---: | ---: |"]
        for a in acts:
            es = by_act.get(a["name"], [])
            if not es:
                continue
            folders = list(dict.fromkeys(os.path.dirname(e["path"]) for e in es))
            titles = list(dict.fromkeys(e["title_no"] for e in es))
            link = f"usc/{titles[0]}/README.md#{gh_anchor(a['name'])}"
            where = cite_range(es)
            lines.append(f"| **{a['name']}**<br>{a['what']} | [{where}]({link}) | {len(es):,} | {sum(e['words'] for e in es):,} |")
        for r in [r for r in (cfg.get("regulations") or []) if r["topic"] == topic]:
            es = by_reg.get(r["name"], [])
            if not es:
                continue
            where = f"{r['title']} C.F.R. part {r['part']}" + (f", subpart {r['subpart']}" if r.get("subpart") else "")
            lines.append(f"| **{r['name']}** (regulation)<br>{r['what']} | [{where}](cfr/{r['title']}/README.md#{gh_anchor(r['name'])}) | {len(es):,} | {sum(e['words'] for e in es):,} |")
    lines += ["", "## Reading the federal code", "",
              f"- Edition: the US Code as of {release_note}, from the Office of the Law Revision Counsel's XML; the Constitution "
              "from House Document 110-50 (Government Publishing Office).",
              "- Section ids look like `us/usc/42/3604` (42 U.S.C. § 3604), `us/cfr/24/100.500` (24 C.F.R. § 100.500)"
              + (", `us/rules/civ/26` (Fed. R. Civ. P. 26)" if whole else "") + " and "
              "`us/constitution/amend-14`. Files live at `united-states/laws/usc/<title>/<chapter>/<section>.md` and "
              "`united-states/laws/cfr/<title>/part-<part>/<section>.md` (a very long part is split into folders by section number)"
              + (", and every title's `toc.tsv` gives each section's file." if whole else "."),
              ("- Court rules ([rules/README.md](rules/README.md)) are written by the Supreme Court under the Rules Enabling Act "
               "and printed in the Code's appendices." if whole else ""),
              f"- Regulations ([cfr/README.md](cfr/README.md)) come from the eCFR, up to date as of {ecfr_date}. Agencies write and "
              "change them through rulemaking under a statute; a proposal can change a regulation the same way it changes a statute.",
              "- Each US Code file keeps the statutory text only. Editorial and statutory notes (amendment history, effective dates, "
              "short titles) are left out; the `*Source:*` line gives the Public Laws behind the section. Footnotes ([^1]) are the "
              "Law Revision Counsel's, often \"So in original\" for drafting slips, which are fair game for cleanup proposals.",
              "- Some titles are positive law (the Code text is the law) and some are not (the Statutes at Large control). Each "
              "title's README says which.",
              "- A national proposal changes these files the same way a town proposal changes an ordinance. For a new section, "
              "`Section:` is the title's code id, such as `us/usc/42`, and the Placement line says where it goes.", "",
              "## Titles loaded", "", "| Title | Positive law | Loaded sections | Of sections in force |", "| --- | --- | ---: | ---: |"]
    if whole:
        lines[-3:] = ["## United States Code titles", "", "| Title | Positive law | Sections in force | Featured |", "| --- | --- | ---: | ---: |"]
    for t, info in title_info.items():
        if whole:
            lines.append(f"| [Title {t}. {info['name']}](usc/{t}/README.md) | {'yes' if info['positive'] else 'no'} | {info['live']:,} | {info['loaded'] or ''} |")
        elif info["loaded"]:
            lines.append(f"| [Title {t}. {info['name']}](usc/{t}/README.md) | {'yes' if info['positive'] else 'no'} | {info['loaded']:,} | {info['live']:,} |")
    write(os.path.join(out_dir, "README.md"), "\n".join(lines))

    # usc/README.md: short pointer page for the Code itself
    if whole:
        ul = ["# United States Code", "",
              f"Edition: {release_note}, from the Office of the Law Revision Counsel's XML. All {tot_live:,} sections in force "
              f"are here ({tot_words:,} words), one file per section: `<title>/<chapter>/<section>.md`. Each title's `toc.tsv` "
              "lists every section with its id and file, and [MAP.md](MAP.md) lists every chapter. Repealed, transferred and "
              f"omitted sections are left out. {len(written):,} sections belong to the featured acts listed by topic in "
              "[../README.md](../README.md).", "",
              "| Title | Positive law | Sections in force | Words | Featured |", "| --- | --- | ---: | ---: | ---: |"]
    else:
        ul = ["# United States Code", "",
              f"Edition: {release_note}. {len(written):,} of the Code's {tot_live:,} sections in force are loaded "
              f"({uw:,} of {tot_words:,} words). What's loaded is chosen in `data/ingest/us_baseline.json`; the national "
              "layer by topic is in [../README.md](../README.md), and [MAP.md](MAP.md) lists every title and chapter.", "",
              "| Title | Positive law | Loaded | In force |", "| --- | --- | ---: | ---: |"]
    for t, info in title_info.items():
        if whole:
            ul.append(f"| [Title {t}. {info['name']}]({t}/README.md) | {'yes' if info['positive'] else 'no'} | {info['live']:,} | "
                      f"{info['words']:,} | {info['loaded'] or ''} |")
            continue
        name = f"[Title {t}. {info['name']}]({t}/README.md)" if info["loaded"] else f"Title {t}. {info['name']}"
        ul.append(f"| {name} | {'yes' if info['positive'] else 'no'} | {info['loaded'] or ''} | {info['live']:,} |")
    write(os.path.join(out_dir, "usc", "README.md"), "\n".join(ul))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--usc-xml", required=True, help="folder with usc01.xml ... usc54.xml")
    ap.add_argument("--constitution", required=True, help="CDOC-110hdoc50.htm from govinfo.gov")
    ap.add_argument("--config", required=True)
    ap.add_argument("--release", required=True, help="release point, e.g. 119-162not155")
    ap.add_argument("--release-note", required=True, help="e.g. 'Public Law 119-162 (Dec. 12, 2026), except 119-155'")
    ap.add_argument("--ecfr-dir", help="folder with titles.json and t<title>p<part><subpart>.xml from the eCFR API")
    ap.add_argument("--ecfr-date", help="the eCFR date the parts were fetched for (YYYY-MM-DD)")
    ap.add_argument("--ecfr-bulk", help="folder with titles.json and ECFR-title<N>.xml from govinfo.gov: write every regulation")
    ap.add_argument("--whole", action="store_true", help="write every section in force (and the court rules), not only "
                                                        "the featured acts; each title gets a toc.tsv")
    ap.add_argument("--out", default="united-states/laws")
    args = ap.parse_args()
    cfg = json.load(open(args.config, encoding="utf-8"))
    out_dir = os.path.abspath(args.out)
    if os.path.isdir(out_dir):
        load_previous(out_dir)
        shutil.rmtree(out_dir)
    os.makedirs(out_dir)
    const_rows = build_constitution(args.constitution, out_dir)
    written, title_info, by_act, tot_live, tot_words, usc_n = build_usc(args, cfg, out_dir)
    whole = None
    if args.ecfr_bulk:
        cfr_written, by_reg, cfr_titles = build_cfr_bulk(args, cfg, out_dir)
    else:
        (cfr_written, by_reg), cfr_titles = (build_cfr(args, cfg, out_dir) if args.ecfr_dir else ([], {})), {}
    if args.whole:
        whole = {"cfr": cfr_titles, "rules": build_rules(args, out_dir)}
    build_readme(out_dir, cfg, const_rows, written, title_info, by_act, tot_live, tot_words, args.release_note,
                 cfr_written, by_reg, args.ecfr_date, whole)
    print(f"wrote {len(const_rows)} Constitution files, {usc_n:,} US Code sections ({len(written):,} featured, from "
          f"{len(cfg['acts'])} acts), {sum(v['sections'] for v in cfr_titles.values()) if cfr_titles else len(cfr_written):,} "
          f"regulation sections ({len(cfr_written):,} featured) and "
          f"{sum(len(r) for _, _, r in whole['rules']) if whole else 0:,} court rules")


if __name__ == "__main__":
    main()
