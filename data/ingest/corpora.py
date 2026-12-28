#!/usr/bin/env python3
"""Load state statutes from three open collections that already gathered them, instead of from one website at a time.

  Open US Law, by Vaquill AI   the main one: 40 states, copied from the official sites, one file per state
  docketx                      Connecticut, Kansas, Nebraska, North Dakota and Rhode Island, whose copies in Open US Law have holes
  Public.Resource.Org          Arkansas, Georgia, Mississippi and Tennessee, which Open US Law lacks

data/ingest/corpora.json names their releases, licences and credit lines, and says which one each state comes from.
This script turns them into the chapter files data/ingest/state_code.py writes, and nothing else: words are never
fixed or summarized. What it leaves out is website text (JUNK below) and, in the annotated codes of
Public.Resource.Org, everything after a section's history line. What it adds is one line, CUT, under a section whose
text stops in the middle of a sentence or before a table.

  python3 -I data/ingest/corpora.py fetch oh ga      download the files for these states (or all of them)
  python3 -I data/ingest/corpora.py build oh         write a state's statutes, every title
  python3 -I data/ingest/corpora.py check oh         read the files back and compare every section with the collection
  python3 -I data/ingest/corpora.py report           sections, words and dates of every state built so far

Then `python3 -I data/ingest/state_code.py register` updates the registry, the pages in sources/ and the homepages.
Needs duckdb and lxml (pip install duckdb lxml). Downloads are kept in ~/.cache/state-law/corpora, outside the repo.
To refresh: change the release in corpora.json, then fetch, build, check and register.
"""
import argparse
import collections
import datetime
import glob
import gzip
import hashlib
import html
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import state_code as S  # noqa: E402

CACHE = os.path.join(S.CACHE, "corpora")
ROMAN = re.compile(r"(?=.)M*(CM|CD|D?C{0,3})(XC|XL|L?X{0,3})(IX|IV|V?I{0,3})$")
DASHES = str.maketrans({"\u2010": "-", "\u2011": "-", "\u2012": "-", "\u2013": "-", "\u2212": "-"})

# Website text that a collection swept up with a section, by state. Everything a pattern matches is dropped.
JUNK = {
    "id": [r"\A\s*(?:TITLE|CHAPTER|PART)\b(?:(?!\n\s*\d[\w.]*-[\w.-]+\.\s).)*\n(?=\s*\d[\w.]*-[\w.-]+\.\s)"],      # title and chapter names on every page
    "ok": [r"\s*Oklahoma Statutes\s+-\s+Title [^\n]{3,90}?\s+Page \d+[ \t]*"],                    # the PDF's page footers
    "oh": [r"\s*(?:Last updated \w+ \d+, \d{4} at \d+:\d+ [AP]M)?\s*(?:Disclaimer\s+Contact\s+About)?\s*\Z"],
}


# ---------- text ----------

def natural(s):
    return [(0, int(x), "") if x.isdigit() else (1, 0, x) for x in re.findall(r"\d+|[^\d]+", s.lower())]


def roman(s):
    n = [dict(I=1, V=5, X=10, L=50, C=100, D=500, M=1000)[c] for c in s]
    return sum(-a if a < b else a for a, b in zip(n, n[1:] + [0]))


def bare(s):
    return re.sub(r"[\W_]+", "", s).lower()


def tight(s):
    return re.sub(r"[\s\u00ad\u200b\ufeff]+", "", s)


def eat(text, words):
    """text without `words` at its start, whatever the spacing and punctuation between them, or None."""
    want, i = bare(words), 0
    for j, c in enumerate(text):
        if i == len(want):
            return text[j:]
        if c.isalnum():
            b = c.lower()
            if not want.startswith(b, i):
                return None
            i += len(b)
    return "" if i == len(want) else None


def strip_number(heading, num, *more):
    """A heading without the section number that some datasets put in front of it."""
    h = S.ws(heading)
    for _ in range(3):
        for n in (num, *more):
            m = re.match(r"(?:\u00a7+|section|sec\.|art\.|article|view statute|rcw|ors|krs)?\s*\u00c2?\s*" + re.escape(n).replace("\\-", "[-\u2010-\u2013]") + r"(?![\w-])[.:]?\s*", h, re.I)
            if n and m:
                h = h[m.end():]
                break
        else:
            break
    return h.strip(" -\u2014\u2013:").lstrip(". ")


ENUM = re.compile(r"\(\w{1,5}\)|\w{1,4}[.)]\s|[-\u2022*|\u2014\u00a7]|Sec|SEC|ART|Art")
OPEN = re.compile(r"(?:,|\b(?:the|of|a|an|to|in|by|for|with|except|any|such|that|as|be|is|are|under|from|on|at))$")
SHUT = re.compile(r"(?:[.:;!?)\"\u201d\]|]|\b(?:and|or))$")


def lines_to_paragraphs(text):
    """Paragraphs of a dataset's plain text. Some copies kept the line breaks of a page or a PDF inside a sentence:
    a line that stops without punctuation, or before a word in lower case, is one paragraph with the next."""
    text = text.replace("\r", "\n").replace("\u00ad", "")
    out = []                                             # paragraphs, each as its lines
    for block in re.split(r"\n\s*\n", text):
        for line in block.split("\n"):
            line = " ".join(line.split())
            if not line:
                continue
            last = out[-1][-1] if out else ""
            goes_on = last and not ENUM.match(line) and (
                (len(last) > 40 and not SHUT.search(last[-5:])) or OPEN.search(last[-8:]) or (line[0].islower() and last[-1] not in ".:;|"))
            if goes_on:
                out[-1].append(line)
            else:
                out.append([line])
    return [" ".join(p) for p in out]


# A section that stops in the middle of a sentence, or at a colon with nothing after it: the collection lost its end,
# most often a table, a form or a line that starts with another section's number.
STOPS = re.compile(r"(?::|\b(?:under|of|the|a|an|in|to|by|for|with|from|at|on|such|any|sections?|subsections?|paragraph|chapter|title))$")
CUT = "*This copy stops here, before the end of the section. The official page has the rest.*"

# Letters that were read in the wrong encoding, as they show up in the collections: \u00e2\u20ac\u2122 for an apostrophe, the same with its
# first byte lost (\x80\x99), one byte alone (\x92), and the brackets and boxes of the Symbol and Wingdings fonts.
SCRAMBLED = re.compile("\u00e2\u20ac[\u0080-\u00bf\u2122\u0153\u201c\u201d\u00a6\u02dc]|\u00c3[\u0080-\u00bf]|\u00c2(?=[\u00a0-\u00bf])[\u00a0-\u00bf]|"
                       "\u00e2[\u0080-\u009f][\u0080-\u00bf]|\u00e2[ \u0085][\u0090-\u009e]|[\u0080][\u0080-\u00bf]|[\u0080-\u009f\x13\x19\x7f\uf000-\uf0ff]")
ALONE = {"\x13": "\u2013", "\x19": "\u2019", "\x7f": "\u25a1", "\uf0a8": "\u25a1", "\uf0ef": "\u23aa", "\uf0fc": "\u23ab", "\uf0fd": "\u23ac", "\uf0fe": "\u23ad"}


def unscramble(m):
    s = m.group(0)
    if len(s) == 1:
        if s in ALONE:
            return ALONE[s]
        return s.encode("latin-1").decode("cp1252", "ignore") if s < "\u0100" else s
    raw = b"".join(c.encode("latin-1") if c < "\u0100" else c.encode("cp1252") for c in s)
    if raw[0] == 0x80:
        raw = b"\xe2" + raw                  # the lost first byte
    if raw[1:2] == b" ":
        raw = b"\xe2\x85" + raw[2:]          # \u2153 and \u2154, whose second byte became a space
    try:
        return raw.decode("utf-8")
    except UnicodeDecodeError:
        return s


def plain_text(st, text):
    """A row's text without website text, and with entities such as &sect; (some twice escaped) as characters. Where a
    collection ran a long section together in one line, (1), (a) and so on start a paragraph again."""
    text = (text or "").replace("\\n", "\n")
    for _ in range(3):
        if not re.search(r"&(#?\w{1,8});", text):
            break
        text = html.unescape(text)
    text = SCRAMBLED.sub(unscramble, text)
    if "\ufffd" in text:                    # a letter the collection could not read: a micro sign, or a space that does not break
        text = re.sub("\ufffd+", " ", text.replace("\ufffdg/d", "\u00b5g/d"))
    text = re.sub(r"</?(?:p|div|span|br|td|tr|table|font|b|i|u|em|strong|sup|sub|a)\b[^<>]{0,200}>", "\n", text)
    for pattern in JUNK.get(st, ()):
        text = re.sub(pattern, "\n", text, flags=re.S)
    if len(text) > 500 and "\n" not in text.strip():
        text = re.sub(r"(?<=[.;:])\s+(?=\([0-9A-Za-z]{1,3}\)\s)", "\n\n", text)
    return text


def body_of(st, row):
    """(heading, paragraphs, history) of a dataset row: the section's own number and heading come off the front of its
    text, because the page prints them above it, and a history line the dataset names goes under it."""
    text = plain_text(st, row["text"])
    num, heading = row["num"], strip_number(row["heading"] or "", row["num"], *row.get("also", ()))
    history = S.ws(plain_text("", row.get("history")))
    rest = text
    for lead in row.get("leads", ()):
        cut = eat(rest.lstrip(), lead)
        rest = cut if cut is not None else rest
    for lead in (num, *row.get("also", ())):
        cut = None
        for word in ("", "Section ", "Sec. ", "SECTION ", "Art. ", "Article "):
            m = re.match(r"\s*\(?\s*(?:\u00a7+\s*)?" + re.escape(word), rest)
            if m:
                cut = eat(rest[m.end():], lead)
                if cut is not None and re.match(r"[\s.:\u2003\u2002\u2014-]|$", cut):
                    break
                cut = None
        if cut is not None:
            rest = cut
            break
    trimmed = rest.lstrip(" .:\t\r\n\u2003\u2002\u00a0")
    if heading:
        cut = eat(trimmed, heading)
        # the text keeps a heading that runs on in it: the "Repealed" of "Repealed by Acts 2002", or a title a dataset cut short
        if cut is not None and not re.match(r"\w|\s+[a-z]{2}|[.\"'\u2019\u201d]{0,2}[,;]", cut):
            rest = cut.lstrip(" .:\t\r\n\u2003\u2002\u00a0")
            rest = re.sub(r"^[\u2014\u2013-]+\s*", "", rest)
        else:
            rest = trimmed
    else:
        rest = trimmed
    if not history:                          # a last paragraph that calls itself the history
        m = re.search(r"\n\s*(?:History|HISTORY|Source|SECTION HISTORY)\s*[:.]\s*(?=\S)(?!.*\n\s*\n)", rest, re.S)
        if m:
            history, rest = S.ws(rest[m.end():]), rest[:m.start()]
    elif history:
        i = bare(rest).rfind(bare(history))
        if i >= 0 and i + len(bare(history)) >= len(bare(rest)) - 12:
            k = 0                                # j: where the history line starts
            j = next((j for j, c in enumerate(rest) if c.isalnum() and (k := k + len(c.lower())) > i), 0)
            keep = rest[:j].rstrip(" \t\r\n([\u00a7")
            rest = re.sub(r"\n?\s*(History|HISTORY|SECTION HISTORY|Source)\s*[:.]?\s*[\u2014-]*\s*$", "", keep)
        elif bare(history)[:40] in bare(rest):
            history = ""
    rest = re.sub(r"\s*[-\u00ad]{4,}\s*$", "", rest)            # Missouri's rules around a history line
    history = S.ws(re.sub(r"[-\u00ad]{4,}", " ", history))
    history = re.sub(r"^(History of Section|History|HISTORY|Source)\s*[:.]\s*[\u2014-]*\s*", "", history)
    if re.fullmatch(r"[\W_]*", rest):
        rest = ""
    return heading, lines_to_paragraphs(rest), history


# ---------- names and numbers ----------

def clean_name(s):
    s = S.ws(s).strip(" .*-\u2014:")
    return s if not s.isupper() else " ".join(
        w if i and w in SMALL else re.sub(r"(?<![\w'\u2019])[a-z]", lambda m: m.group(0).upper(), w) for i, w in enumerate(s.lower().split()))


SMALL = set("a an and as at by for from in into of on or the to with".split())


def name_of(s):
    """A title's or chapter's name, or "" for a stand-in such as "AK Code" or "Title 19"."""
    s = S.ws(s or "")
    return "" if re.fullmatch(r".*\bCode|(Title|Chapter) \S+", s) else clean_name(s)


def after(label, *words):
    """'Chapter 368i* - ANATOMICAL DONATIONS' -> ('368i', 'Anatomical Donations')"""
    m = re.match(r"(?:" + "|".join(words) + r")\s+([\w.-]+?)[*.:]*(?:\s*[-\u2014\u2013:]\s+|\s+|$)(.*)$", S.ws(label), re.I)
    return (m.group(1), clean_name(m.group(2))) if m else ("", clean_name(label))


def two_digits(num):
    """The article of a Nebraska section: its number without the last two digits (61-3804 is article 38 of chapter 61;
    55-1,103 is article 1)."""
    if "," in num:
        return num.split(",")[0]
    m = re.match(r"(.*?\d*[A-Za-z]{0,2})\d\d(?:[.a-z].*)?$", num)
    return m.group(1) if m and re.search(r"\w$", m.group(1)) else num.split("-")[0]


# ---------- Open US Law: one row per section ----------

def file_of(ds, meta, st):
    if ds == "public-resource":
        return os.path.join(CACHE, ds, st)
    return os.path.join(CACHE, ds, st, os.path.basename(meta["file"].format(st=st)))


def rows_open_us_law(path, st):
    import duckdb
    q = duckdb.connect().execute("select citation, section_title, text, source_url, breadcrumb, title_name, chapter_name from read_parquet(?)", [path])
    while True:
        got = q.fetchmany(5000)
        if not got:
            return
        for cit, title, text, url, crumbs, title_name, chapter_name in got:
            crumbs = json.loads(crumbs) if isinstance(crumbs, str) else (crumbs or [])
            x = {c["type"]: c["num"] for c in crumbs}
            names = {c["type"]: c.get("name") or "" for c in crumbs}
            yield {"cit": cit, "heading": title or "", "text": text or "", "url": url, "history": "", "x": x,
                   "crumbs": [(c["type"], c["num"]) for c in crumbs],
                   "title_name": name_of(names.get("title") or title_name), "chapter_name": name_of(names.get("chapter") or chapter_name)}


def rows_docketx(path, st):
    """docketx: Parquet in its December 2026 release, JSON lines in the September one, the last with Kansas in it."""
    if path.endswith(".gz"):
        with gzip.open(path, "rt", encoding="utf-8") as f:
            for r in map(json.loads, f):
                article = re.search(r"_0*(\w+?)_0000_article/", r["source"])         # Kansas names it in the page's address
                yield {"cit": r["citation"], "heading": r["title"].removeprefix(r["citation"]).strip(" ."), "text": r["text"] or "",
                       "url": r["source"], "history": "", "x": {"chapter": article.group(1) if article else ""}, "crumbs": [],
                       "title_name": "", "chapter_name": ""}
        return
    import duckdb
    q = duckdb.connect().execute("select citation, path, title, text, source, extra from read_parquet(?)", [path])
    while True:
        got = q.fetchmany(5000)
        if not got:
            return
        for cit, levels, heading, text, url, extra in got:
            title, chapter = ([after(p, "title", "chapter") for p in levels.split(" / ")[1:]] + [("", "")])[:2]
            yield {"cit": cit, "heading": heading or "", "text": text or "", "url": url, "history": json.loads(extra).get("source_credit") or "",
                   "x": {"title": title[0], "chapter": chapter[0]}, "crumbs": [], "title_name": title[1], "chapter_name": chapter[1]}


def number_of(cit):
    """The section number a citation ends with: 21.69.530 in 'Alaska Stat. \u00a7 21.69.530', 16.820 in 'ORS 16.820'."""
    m = re.search(r".*(?:\u00a7|\bart\.|\bsec\.)\s*(.+)$", cit)
    return (m.group(1) if m else cit.split(" ", 1)[-1]).strip().translate(DASHES)


def place_row(st, spec, r):
    """Fill in num, title (key, name) and chapter (number, name) for one row of Open US Law."""
    x, cit = r["x"], r["cit"]
    num = number_of(cit)
    title, chapter = (x.get("title", ""), r["title_name"]), (x.get("chapter", ""), r["chapter_name"])
    if st == "ca":
        title = (x["code"].upper(), CA[x["code"].upper()])
        chapter = ("", ", ".join(f"{kind.capitalize()} {n}" for kind, n in r["crumbs"][1:-1][:2]))
    elif st == "tx":
        title = (x["code"].upper(), re.match(r"Tex\. (.*?) (?:\u00a7|art\.)", cit).group(1))
        chapter = (chapter[0].replace(".v", " v"), "")         # two chapters with one number: 121 and 121 v2
    elif st == "ma":
        title, chapter = (x["chapter"], r["chapter_name"]), ("", "")
    elif st == "md":
        title = (x["article"].upper(), re.match(r"Md\. Code, (.*) \u00a7", cit).group(1))
    elif st == "la":
        if x["code"] == "revised-statutes":
            r["also"] = (num.split(":")[-1],)
        else:
            title, chapter = LA[x["code"]], ("", "")
    elif st == "ny":
        title, chapter = (x["act"], NY.get(x["act"], "")), (x.get("article", ""), "")
        r["also"] = (num.split("*")[0],)
        r["text"] = re.sub(r"\A\s*\*\s*(?=\u00a7)", "", r["text"])
    elif st == "il":
        title, chapter = (x["chapter"], ""), (f"{x['chapter']} ILCS {x['act']}", "")
        num = re.sub(r"^\S+ ILCS ", "", cit)
        r["also"] = (num.split("/", 1)[-1],)
        m = re.match(r"\s*\(\d+ ILCS [^)]*\)\s*(\(from Ch\.[^)]*\))?\s*(.*?)(\(Source:[^)]*\)\s*)?\Z", r["text"], re.S)
        if m:
            r["history"], r["text"] = S.ws(" ".join(x for x in (m.group(1), m.group(3)) if x)), m.group(2)
        m = re.match(r"\s*(?:\([^()]*\)\s*)*Sec\.\s+[\w.-]+?\.?\s+([A-Z][^.:]{2,120})\.\s+(?=\S)", r["text"])
        if m and not re.search(r"\b(shall|may|is|are|was|were|means|has|have|no|if|when|whenever)\b", m.group(1), re.I):
            r["heading"] = S.ws(m.group(1)) + "."
        m = re.search(r"\b(?:may|shall) be cited\s+as\s+(?:the\s+)?[\"\u201c]?([A-Z][^.\"\u201d]{3,150}?)[.\"\u201d]", r["text"])
        if m and re.fullmatch(r"0\.\d+|1|5|1-0*1|1-5|1\.1|1-101|100", r["also"][0]):
            chapter = (chapter[0], S.ws(m.group(1)))
    elif st == "me":
        r["also"] = (f"{x['title']} \u00a7{num}",)
        r["text"], _, r["history"] = r["text"].partition("\n\nSECTION HISTORY\n")
    elif st == "mn":
        r["text"] = re.sub(r"(?m)^\s*\u00a7 (?=Subd)", "", r["text"])
    elif st == "nh":
        r["also"] = (num.split(":")[-1],)
    elif st == "oh":
        m = re.match(r"\s*([A-Z][a-z]+ \d{1,2}, \d{4}\s+(?:[A-Z][\w. ,&]*?\d+[\w ]*?\s+-\s+\d+\w+ General Assembly|[^\n]{0,80}?General Assembly))\s*", r["text"])
        if m:
            r["history"], r["text"] = "Effective " + S.ws(m.group(1)), r["text"][m.end():]
    elif st == "mt" and "Rule" in cit:       # court rules sit in chapters of titles 25, 26 and 46: 25-20-Rule 4
        rule = cit.split(", ")[-1]
        num, r["also"] = f"{x['title']}-{x['chapter']}-{rule}", (rule,)
    if st in ("ok", "nm"):                   # a heading that the PDF broke over two lines or more
        r["heading"], r["text"] = whole_heading(r["heading"], r["text"])
    if spec.get("chapter_of"):               # what the state calls the level under a title
        chapter = (x.get(spec["chapter_of"], ""), "")
    if spec.get("title"):
        m = re.match(spec["title"], num)
        title = (m.group(1), title[1] if m.group(1) == title[0] else "") if m else title
    if spec.get("chapter") == "two-digits":
        chapter = (two_digits(num), "")
    elif spec.get("chapter"):
        m = re.match(spec["chapter"], num)
        chapter = (m.group(1), chapter[1] if m.group(1).endswith(chapter[0]) else "") if m else chapter
    r.update(num=num, title=title, chapter=chapter)
    return r


def whole_heading(heading, text):
    """A heading cut at the end of a line, with the rest of it taken back from the start of the text."""
    lines = re.split(r"(\n+)", text)
    end = r"[.\])\"]$"
    if not heading or re.search(end, heading) or not lines[0].strip():
        return heading, text
    first = lines[0].strip()
    broken = first[0].islower() or re.search(r"(?:[,;:-]|\b(?:or|and|of|the|for|to|by|in|with|a|an|on|as|from|at|c|v|No))$", heading) or (
        len(heading) > 38 and len(first) < 60 and re.search(end, first))
    if not broken:
        return heading, text
    for i in range(0, min(9, len(lines)), 2):
        if re.search(end, lines[i].strip()):
            return S.ws(heading + " " + "".join(lines[:i + 1])), "".join(lines[i + 1:])
    return heading, text


LA = {"civil-code": ("CC", "Civil Code"), "code-of-civil-procedure": ("CCP", "Code of Civil Procedure"),
      "code-of-criminal-procedure": ("CCRP", "Code of Criminal Procedure"), "childrens-code": ("CHC", "Children's Code"),
      "code-of-evidence": ("CE", "Code of Evidence")}
LA_CITE = {"CC": "La. Civ. Code art.", "CCP": "La. Code Civ. Proc. art.", "CCRP": "La. Code Crim. Proc. art.",
           "CHC": "La. Ch.C. art.", "CE": "La. Code Evid. art."}
CA = {"BPC": "Business and Professions Code", "CCP": "Code of Civil Procedure", "CIV": "Civil Code", "COM": "Commercial Code",
      "CORP": "Corporations Code", "EDC": "Education Code", "ELEC": "Elections Code", "EVID": "Evidence Code",
      "FAC": "Food and Agricultural Code", "FAM": "Family Code", "FGC": "Fish and Game Code", "FIN": "Financial Code",
      "GOV": "Government Code", "HNC": "Harbors and Navigation Code", "HSC": "Health and Safety Code", "INS": "Insurance Code",
      "LAB": "Labor Code", "MVC": "Military and Veterans Code", "PCC": "Public Contract Code", "PEN": "Penal Code",
      "PRC": "Public Resources Code", "PROB": "Probate Code", "PUC": "Public Utilities Code", "RTC": "Revenue and Taxation Code",
      "SHC": "Streets and Highways Code", "UIC": "Unemployment Insurance Code", "VEH": "Vehicle Code", "WAT": "Water Code",
      "WIC": "Welfare and Institutions Code"}
# The Senate's three-letter codes: with the names of the laws they stand for.
NY = {"CCA": "New York City Civil Court Act", "CRC": "New York City Criminal Court Act", "CTC": "Court of Claims Act",
      "ETP": "Emergency Tenant Protection Act", "FCT": "Family Court Act", "SCP": "Surrogate's Court Procedure Act",
      "UCT": "Uniform City Court Act", "UDC": "Uniform District Court Act", "UJC": "Uniform Justice Court Act",
      "ABC": "Alcoholic Beverage Control Law", "ABP": "Abandoned Property Law",
      "ACA": "Arts and Cultural Affairs Law", "ACG": "Alternative County Government Law",
      "AGM": "Agriculture & Markets Law", "BNK": "Banking Law", "BSC": "Business Corporation Law",
      "BVO": "Benevolent Orders Law", "CAL": "Canal Law", "CAN": "Cannabis Law",
      "CCO": "Cooperative Corporations Law", "CNT": "County Law", "COM": "Economic Development Law",
      "COR": "Correction Law", "CPL": "Criminal Procedure Law", "CVP": "Civil Practice Law & Rules",
      "CVR": "Civil Rights Law", "CVS": "Civil Service Law", "DCD": "Debtor & Creditor Law",
      "DOM": "Domestic Relations Law", "EDN": "Education Law", "EDP": "Eminent Domain Procedure Law",
      "ELD": "Elder Law", "ELN": "Election Law", "EML": "Employers' Liability Law", "ENG": "Energy Law",
      "ENV": "Environmental Conservation Law", "EPT": "Estates, Powers & Trusts Law", "EXC": "Executive Law",
      "FIS": "Financial Services Law", "GAS": "General Associations Law", "GBS": "General Business Law",
      "GCN": "General Construction Law", "GCT": "General City Law", "GMU": "General Municipal Law",
      "GOB": "General Obligations Law", "HAY": "Highway Law", "IND": "Indian Law", "ISC": "Insurance Law",
      "JUD": "Judiciary Law", "LAB": "Labor Law", "LEG": "Legislative Law", "LFN": "Local Finance Law",
      "LIE": "Lien Law", "LLC": "Limited Liability Company Law", "MDW": "Multiple Dwelling Law",
      "MHA": "Municipal Housing Authorities Law", "MHR": "Municipal Home Rule Law", "MHY": "Mental Hygiene Law",
      "MIL": "Military Law", "MRE": "Multiple Residence Law", "NAV": "Navigation Law",
      "NPC": "Not-for-Profit Corporation Law", "PAR": "Parks, Recreation and Historic Preservation Law",
      "PBA": "Public Authorities Law", "PBB": "Public Buildings Law", "PBG": "Public Housing Law",
      "PBH": "Public Health Law", "PBL": "Public Lands Law", "PBO": "Public Officers Law",
      "PBS": "Public Service Law", "PEN": "Penal Law", "PEP": "Personal Property Law",
      "PML": "Racing, Pari-Mutuel Wagering and Breeding Law",
      "PPD": "New York State Printing and Public Documents Law", "PTR": "Partnership Law",
      "PVH": "Private Housing Finance Law", "RAT": "Rapid Transit Law", "RCO": "Religious Corporations Law",
      "REL": "Rural Electric Cooperative Law", "RPA": "Real Property Actions & Proceedings Law",
      "RPP": "Real Property Law", "RPT": "Real Property Tax Law", "RRD": "Railroad Law",
      "RSS": "Retirement & Social Security Law", "SAP": "State Administrative Procedure Act",
      "SCC": "Second Class Cities Law", "SLG": "Statute of Local Governments Law", "SOS": "Social Services Law",
      "STF": "State Finance Law", "STL": "State Law", "STT": "State Technology Law",
      "SWC": "Soil & Water Conservation Districts Law", "TAX": "Tax Law", "TCP": "Transportation Corporations Law",
      "TRA": "Transportation Law", "TWN": "Town Law", "UCC": "Uniform Commercial Code",
      "VAT": "Vehicle & Traffic Law", "VAW": "Volunteer Ambulance Workers' Benefit Law",
      "VET": "Veterans' Services Law", "VIL": "Village Law", "VOL": "Volunteer Firefighters' Benefit Law",
      "WKC": "Workers' Compensation Law"}


# ---------- Public.Resource.Org: annotated codes in HTML ----------

NOTES = re.compile(r"(cross[ -]references?|editor.?s notes?|law reviews?|amendment notes?|amendments?|compiler.?s notes?|comments?\b|"
                   r"publisher.?s notes?|a\.?c\.?r\.? notes?|code commission notes?|effective dates?|joint legislative committee|"
                   r"joint committee|severability|short title|legislative (intent|findings)|applicability|temporary provisions|"
                   r"section to section references|textbooks|attorney general|collateral references|notes to decisions|"
                   r"judicial decisions|research references|case notes|case annotations|source of|meaning of|appropriations?|"
                   r"editorial note|revision (note|of)|preambles?|am\. ?jur|c\.?j\.?s|alr|federal aspects|u\.?s\.? supreme court|"
                   r"law review|cited in|conflicting legislation|laws \d{4}|delayed effective date|administrative rules|"
                   r"the (19|20)\d\d(, \w+ ex\. sess\.,?)? amendment|the (first|second|third) (19|20)\d\d amendment|"
                   r"(repealing|expiration|construction) (clause|date)|subsequent |designation of |contingent |prospective |"
                   r"local government(al)? |creation of |redesignation|a former |former |see also|repealed by )", re.I)


SHAPE = {"1": r"\d{1,3}(\.\d+)?", "a": r"[a-z]{1,2}(\.\d+)?", "A": r"[A-Z]{1,2}(\.\d+)?", "i": r"[ivxl]+", "I": r"[IVXL]+"}


def marker(ol, li, n):
    """What the page shows in front of a list item. Its id ends with it (...ol1b2 is (2) under (b)) in all but a few
    lists; there, and only there, its place in the list decides."""
    kind = "a" if ol.get("class") == "alpha" else ol.get("type", "1")
    up = ol.getparent()
    while up is not None and up.tag != "li":
        up = up.getparent()
    own, above = li.get("id", ""), up.get("id", "") if up is not None else ""
    end = own[len(above):] if above and own.startswith(above) else re.sub(r"^.*ol\d", "", own)
    if re.fullmatch(SHAPE[kind], end):
        return f"({end})"
    if kind in "iI":
        r, k = "", n
        for v, s in ((50, "l"), (40, "xl"), (10, "x"), (9, "ix"), (5, "v"), (4, "iv"), (1, "i")):
            while k >= v:
                r, k = r + s, k - v
        return f"({r if kind == 'i' else r.upper()})"
    if kind in "aA":
        a = chr(97 + (n - 1) % 26) * ((n - 1) // 26 + 1)
        return f"({a if kind == 'a' else a.upper()})"
    return f"({n})"


def outline(e, lead=""):
    """Paragraphs of a statute's body. The dataset turned (a), (1), (A) into HTML lists, so they are written out again."""
    out, buf = [], [lead]

    def flush():
        t = S.ws(re.sub(r"\s+([,.;:)])", r"\1", S.ws("".join(buf))))
        buf.clear()
        if t:
            out.append(t)

    def walk(x):
        if not isinstance(x.tag, str) or x.tag in S.HIDDEN:
            return
        if x.tag == "table":
            flush()
            t = S.table(x)
            if t:
                out.append(t)
            return
        if x.tag == "ol":
            n = int(x.get("start") or 1) - 1
            for li in x:
                if li.tag != "li":
                    walk(li)
                    continue
                n = int(li.get("value") or n + 1)
                if re.sub(r"[()\w ]", "", "".join(buf)):
                    flush()
                buf.append(marker(x, li, n) + " ")
                walk_in(li)
                flush()
            return
        if x.tag in S.BLOCK or x.tag == "li":
            flush()
        elif x.tag == "br":
            flush()
        walk_in(x)
        if x.tag in S.BLOCK or x.tag == "li":
            flush()

    def walk_in(x):
        buf.append(x.text or "")
        for c in x:
            walk(c)
            buf.append(c.tail or "")
    walk(e)
    flush()
    return out


def rows_public_resource(path, st):
    from lxml import html as H
    files = sorted(glob.glob(os.path.join(path, "transforms", st, "*", "r*", "*title*.html")), key=natural)
    for f in files:
        with open(f, encoding="utf-8", errors="replace") as h:
            page = H.fromstring(h.read())
        about = S.ws(" ".join(page.xpath("//meta[@name='description']/@content")))
        m = re.search(r"Release (\d+) of .*? released (\d{4})[.-](\d\d)", about)
        edition = (m.group(2) + "-" + m.group(3), m.group(1)) if m else ("", "")
        t = S.ws(S.visible(page.xpath("//h1")[:1]))
        title = after(re.sub(r"^TITLE", "Title", t), "title")
        chapter = ("", "")
        for e in page.iter("h2", "h3"):
            text = S.ws(S.visible(e))
            if e.tag == "h2":
                m = re.match(r"(?:chapters?|article)\s+([\w.-]+)\.?\s*(.*)$", text, re.I)
                if m and re.search(r"c[\w.]+$", e.get("id", "")) and not re.search(r"(p|a|sub)\d+", e.get("id", "").split("c", 1)[-1]):
                    chapter = (m.group(1), clean_name(m.group(2)))
                continue
            m = re.match(r"(?:\u00a7+\s*)?(\d[\dA-Za-z.]*(?:[-\u2013][\dA-Za-z.:]+)+)\s*(.*)$", text)
            if not m:
                continue
            num, heading = m.group(1).rstrip(".").replace("\u2013", "-"), m.group(2).lstrip(". ")
            heading = re.sub(r"\s+", " ", heading)
            paras, history = [], ""
            for sib in e.itersiblings():
                if not isinstance(sib.tag, str):
                    continue
                if sib.tag in ("h1", "h2", "h3", "h4", "h5", "nav", "div"):
                    break
                said = S.ws(S.visible(sib))
                if not said:
                    continue
                m = re.match(r"(History|HISTORY|Source|Sources|SOURCES)\s*[.:]\s*[\u2014-]*\s*(.*)$", said)
                if m:
                    history = m.group(2)
                    break
                if is_history(st, said, sib):
                    history = said
                    break
                if NOTES.match(said) and (sib.xpath("./b|./span|./strong") or len(paras)):
                    break
                paras += outline(sib)
            yield {"cit": num, "num": num, "heading": heading, "paras": paras, "history": S.ws(history), "title": title,
                   "chapter": chapter, "url": "", "release": (edition[1], edition[0])}


def is_history(st, said, e):
    """The unlabelled source line under a Tennessee, Arkansas or Mississippi section."""
    if st == "tn":
        return bool(re.match(r"(Acts|Code|Laws|Impl\.|Shan\.|\[Acts|Const\.)\s+\d{4}", said) and re.search(r"(\u00a7|ch\.)", said))
    if st == "ms":
        return bool(re.match(r"(Codes,|Laws,|Derived from)", said))
    return False


# ---------- a state's titles ----------

READERS = {"vaquill": rows_open_us_law, "docketx": rows_docketx, "public": rows_public_resource}


def config():
    with open(S.CORPORA, encoding="utf-8") as f:
        return json.load(f)


class Corpus:
    """One state's statutes out of its collection: titles in order, each with its sections in order."""

    def __init__(self, st):
        cfg = config()
        self.st, self.spec = st, cfg["states"][st]
        self.ds = self.spec["from"]
        self.meta = cfg["datasets"][self.ds]
        self.titles, self.counts, self.problems, self.release = {}, collections.Counter(), [], ""
        path = file_of(self.ds, self.meta, st)
        if not os.path.exists(path):
            sys.exit(f"not downloaded: {path} (python3 -I data/ingest/corpora.py fetch {st})")
        names, chapters, rows, have = {}, {}, collections.defaultdict(list), collections.defaultdict(list)
        for r in READERS[self.ds.split("-")[0]](path, st):
            if "paras" in r:                 # Public.Resource.Org: its HTML already says what is what
                heading, paras, history = r["heading"], r["paras"], r["history"]
            else:
                place_row(st, self.spec, r)
                heading, paras, history = body_of(st, r)
                self.compare(r, heading, paras, history)
                if paras and STOPS.search(paras[-1]) and not re.search(r"repealed|expired|renumbered", heading, re.I):
                    paras.append(CUT)
                    self.counts["cut off"] += 1
            key = re.sub(r"[^A-Za-z0-9.-]+", "-", r["title"][0]).strip("-.")
            if not key or not re.search(r"\d", r["num"]):
                self.counts["no title or number"] += 1
                self.problems.append(f"left out, no title or number: {r['cit']}")
                continue
            ch, body, ident = r["chapter"], bare(" ".join(p for p in paras if p != CUT)), (key.lower(), r["num"].lower())
            if r["title"][1]:
                names.setdefault(key, clean_name(r["title"][1]))
            if ch[1] and ch[0]:
                chapters.setdefault((key, ch[0]), ch[1])
            if body in have[ident] or (have[ident] and not body):
                self.counts["repeats dropped"] += 1
                continue
            have[ident].append(body)
            rows[key].append(S.Section(r["num"], heading, paras, raw="", history=history, chapter=ch, url=r["url"] or ""))
            self.counts["sections"] += 1
            self.release = r.get("release") or self.release
        unit = self.spec.get("unit", "Title")
        rank = (lambda k: [(0, roman(k), "")]) if all(ROMAN.match(k) for k in rows) else natural
        for key in sorted(rows, key=rank):
            order = sorted(rows[key], key=lambda s: natural(s.num))
            groups = collections.OrderedDict()
            for s in order:
                num = s.chapter[0]
                s.chapter = (num, chapters.get((key, num), "") if num else s.chapter[1])
                if s.chapter == ("", ""):
                    s.chapter = (key, names.get(key, "")) if unit == "Chapter" else ("", "")
                groups.setdefault(s.chapter, []).append(s)
            name = names.get(key, "")
            label = name if unit in ("Code", "Law", "Article") or not key[0].isdigit() and not ROMAN.match(key) else f"{unit} {key}" + (f". {name}" if name else "")
            self.titles[key] = (label or f"{unit} {key}", [s for g in groups.values() for s in g])
        self.names = names

    def compare(self, r, heading, paras, history):
        """Everything in a row must be on the page, apart from what is named: the number, the heading, the history line."""
        text = plain_text(self.st, r["text"])
        want, have = tight(text), tight(" ".join(paras))
        i = want.find(have)
        if i < 0:
            self.counts["differs"] += 1
            self.problems.append(f"differs from the dataset: {r['cit']}")
            return
        lead, tail = (want[:i], want[i + len(have):]) if have else (want, "")
        lead, tail = bare(lead), bare(tail)
        known = len(bare(r["num"] + heading + "".join(r.get("also", ())) + "".join(r.get("leads", ())))) + 30
        if len(lead) > known or len(tail) > len(bare(history)) + 24:
            self.counts["words not placed"] += 1
            self.problems.append(f"words not placed: {r['cit']}: {lead[:60]!r} ... {tail[-60:]!r}")

    def as_of(self):
        """One line on how old the copy is."""
        if self.ds == "public-resource":
            number, (year, month) = self.release[0], self.release[1].split("-")
            return f"Release {number}, {datetime.date(int(year), int(month), 1):%B %Y}"
        said = f"from the {self.meta['released']} release of {self.meta['short']}"
        said = f"{self.spec['edition']}, {said}" if self.spec.get("edition") else said
        return said[0].upper() + said[1:]


def cites(st, c):
    """What {name} stands for in a citation, by title."""
    if st == "la":
        return {k: LA_CITE.get(k, "La. R.S.") for k in c.titles}
    if st == "tx":
        return {k: f"{n} {'art.' if k in ('CR', 'CV', 'I1') else chr(167)}" for k, n in c.names.items()}
    return c.names


def cmd_fetch(args):
    cfg = config()
    sums = {}
    for st in args.state or cfg["states"]:
        ds = cfg["states"][st]["from"]
        meta = cfg["datasets"][ds]
        path = file_of(ds, meta, st)
        if os.path.exists(path):
            continue
        os.makedirs(os.path.dirname(path), exist_ok=True)
        print(f"{st}: {meta['name']}", flush=True)
        if ds == "public-resource":
            subprocess.run(["git", "clone", "-q", "--depth", "1", meta["file"].format(st=st), path], check=True)
            continue
        if ds not in sums and "sha256" in meta:
            sums[ds] = {os.path.basename(file_of(ds, meta, x)): h for x, h in meta["sha256"].items()}
        elif ds not in sums:
            out = subprocess.run(["curl", "-sSfL", "--retry", "5", meta["checksums"]], check=True, capture_output=True).stdout
            sums[ds] = {x["file"]: x["sha256"] for x in json.loads(out)}
        subprocess.run(["curl", "-sSfL", "--retry", "5", "-o", path + ".part", meta["file"].format(st=st)], check=True)
        with open(path + ".part", "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != sums[ds][os.path.basename(path)]:
                sys.exit(f"{st}: the download does not match its checksum")
        os.replace(path + ".part", path)


def cmd_build(args):
    for st in args.state:
        c = Corpus(st)
        state = S.State(st)
        meta = state.meta["codes"]["statutes"]
        meta["names"] = cites(st, c)
        as_of, bad, n, w = c.as_of(), [], 0, 0
        for key, (label, secs) in c.titles.items():
            entries, wrong = S.prepare(state, "statutes", key, secs, compare=False)
            bad += [f"{key}: {x}" for x in wrong]
            rows = S.write_title(state, "statutes", key, label, entries, as_of)
            n, w = n + len(rows), w + sum(r["words"] for r in rows)
        S.write_code_page(state, "statutes", [(k, v[0]) for k, v in c.titles.items()], as_of)
        print(f"{st}: {len(c.titles)} titles, {n:,} sections, {w:,} words. {as_of}. {dict(c.counts)}", flush=True)
        for line in (bad + c.problems)[:args.show]:
            print("   ", line)
        if bad or c.problems:
            print(f"    {len(bad):,} format problems, {len(c.problems):,} notes on the text")


def cmd_check(args):
    """Read the written files the way the other tools do; every section of the dataset has to be there, word for word."""
    failed = 0
    for st in args.state:
        c, state = Corpus(st), S.State(st)
        bad, n = [], 0
        for key, (label, secs) in c.titles.items():
            folder = os.path.join(S.REPO, state.title_folder("statutes", key))
            text = {}
            for f in glob.glob(os.path.join(folder, "*.md")):
                text.update(S.P.section_blocks(S.P.read(f)))
            toc = {r["id"] for r in S.P.read_toc(os.path.join(folder, "toc.tsv"))}
            entries, _ = S.prepare(state, "statutes", key, secs, compare=False)
            if toc != set(text) or toc != {e[0] for e in entries}:
                bad.append(f"{key}: the files, toc.tsv and the dataset do not have the same sections")
                continue
            for sid, _, s in entries:
                want = " ".join(s.paras) or "[No text in source]"
                if tight(want + ("*History:* " + s.history if s.history else "")) != tight(re.sub(r"^\\(?=#)", "", text[sid][1], flags=re.M)):
                    bad.append(f"{sid}: the written text differs")
            n += len(entries)
        print(f"{st}: {n:,} sections compared, {len(bad)} problems", *bad[:args.show], sep="\n    " if bad else " ", flush=True)
        failed += len(bad)
    sys.exit(1 if failed else 0)


def cmd_report(args):
    total = [0, 0]
    for st in config()["states"]:
        fm = S.front(os.path.join(S.REPO, S.State(st).code_folder("statutes"), "README.md"))
        if fm:
            total = [total[0] + int(fm["sections"]), total[1] + int(fm["words"])]
            print(f"{st}  {int(fm['sections']):>8,} sections {int(fm['words']):>12,} words  {fm['as_of']}")
    print(f"    {total[0]:>8,} sections {total[1]:>12,} words")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name, fn, many in (("fetch", cmd_fetch, "*"), ("build", cmd_build, "+"), ("check", cmd_check, "+"), ("report", cmd_report, None)):
        p = sub.add_parser(name)
        p.set_defaults(fn=fn)
        if many:
            p.add_argument("state", nargs=many, help="two letters, such as al")
            p.add_argument("--show", type=int, default=8, help="how many problems to print")
    args = ap.parse_args()
    args.fn(args)


if __name__ == "__main__":
    main()
