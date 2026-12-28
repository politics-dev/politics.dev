#!/usr/bin/env python3
"""Split Cherry Hill Township's compiled Zoning Ordinance (PDF from chnj.gov) into
task-sized law units for politics.dev.

Usage: python3 -I cherry_hill_zoning.py <ordinance.pdf> <out.jsonl> <fetched_at ISO> <source_url>

Needs poppler's pdftotext. Output: one JSON object per line (see data/SCHEMA.md).
"""
import hashlib, json, re, subprocess, sys

PDF, OUT, FETCHED_AT, SOURCE_URL = sys.argv[1:5]

JURISDICTION = {
    "id": "us-nj-cherry-hill",
    "name": "Cherry Hill Township",
    "display": "Cherry Hill, NJ",
    "level": "city",
    "country": "US",
    "state": "NJ",
    "county": "Camden",
    "fips": "3400712280",
}
CODE = {
    "id": "us-nj-cherry-hill/zoning",
    "title": "Cherry Hill Township Zoning Ordinance",
    "as_of": "2022-11",
    "as_of_note": "Township's compiled edition 'Amended as of November 2022' (PDF created 2023-01-26). Later amendments are listed per unit in amended_by.",
}
PUBLISHER = "Township of Cherry Hill, Department of Community Development"
LICENSE = "public-domain (enacted law; government edicts doctrine). Text from the Township's own publication, not a commercial codifier."

ARTICLES = {
    "I": "Title & Purpose", "II": "Definitions", "III": "Zones & Zoning Map",
    "IV": "Zoning Regulations", "V": "Performance & Design Standards",
    "VI": "Agency Establishment & Rules", "VII": "Development Application Review Procedures",
    "VIII": "Application Submission Requirements",
    "IX": "Fees, Guarantees, Inspections & Off-Tract Improvements",
    "X": "Affordable Housing Procedural & Eligibility Requirements",
    "XI": "Enforcement, Permits, Violations & Penalties",
    "XII": "Amendment, Severability, Interpretation, Repealer & Enactment",
}
ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII"]

# Later amendments are flagged per unit by flag_amendments.py (run after this script).


def article_for(sec):
    n = int(sec)
    return ROMAN[n // 100 - 1]


def pdf_pages(path):
    txt = subprocess.run(["pdftotext", "-layout", path, "-"], capture_output=True, text=True, check=True).stdout
    return txt.split("\f")


HEADER_RE = re.compile(r"^\s*ARTICLE\s+[IVX]+\s*$")
FOOTER_RE = re.compile(r"^\s*(?:[IVX]+\s*-\s*\d+|Page \d+ of \d+|[ivx]+)\s*$")
SECTION_RE = re.compile(r"^SECTION\s+(\d{3,4})\s*\.\s*(.*)$")
TABLE_GAP = re.compile(r"\S {4,}\S")


def clean_page(lines):
    """Drop running header (ARTICLE n) and footer (page number) lines."""
    idx = [i for i, l in enumerate(lines) if l.strip()]
    drop = set()
    if idx:
        # headers: first one or two non-empty lines that are 'ARTICLE X' or a stray roman fragment
        for i in idx[:2]:
            if HEADER_RE.match(lines[i]) or re.match(r"^\s*[IVX]{1,4}\s*$", lines[i]):
                drop.add(i)
            else:
                break
        if FOOTER_RE.match(lines[idx[-1]]):
            drop.add(idx[-1])
    return [l for i, l in enumerate(lines) if i not in drop]


MARKER_RE = re.compile(r"^(?:\((?P<p>[a-zA-Z]{1,4}|\d{1,2})\)|(?P<b>[a-zA-Z]{1,4}|\d{1,2})[.)])\s")
ROMANS = ["i", "ii", "iii", "iv", "v", "vi", "vii", "viii", "ix", "x", "xi", "xii", "xiii", "xiv", "xv",
          "xvi", "xvii", "xviii", "xix", "xx"]
TERMINAL = re.compile(r"(?:[:;.!?]|[:;.!?][\])”\"’']|\]|\b(?:and|or|following))$")


def marker_styles(tok, paren):
    """Possible (style, index) readings of a list marker token; 'i' can be a letter or a roman numeral."""
    out = []
    pre = "p" if paren else "b"
    if tok.isdigit():
        out.append((pre + "num", int(tok)))
    elif len(tok) == 1 and tok.isupper():
        out.append((pre + "UP", ord(tok) - 64))
    elif len(tok) == 1 and tok.islower():
        out.append((pre + "low", ord(tok) - 96))
    if tok.lower() in ROMANS and tok.islower():
        out.append((pre + "rom", ROMANS.index(tok) + 1))
    return out


DEF_RE = re.compile(r"^([A-Z0-9][A-Z0-9 \-/,'’&().]{1,90}?):\s")


class P(str):
    """A paragraph of law text that remembers the PDF pages it came from."""
    def __new__(cls, text, ps, pe):
        o = super().__new__(cls, text)
        o.ps, o.pe = ps, pe
        return o


def reflow(lines, definitions=False):
    """lines: [(page_no, line)] for one section. Join soft-wrapped lines into paragraphs and keep a
    line break only where a new item starts: a list marker (A. 1. a. i. (1) (a)) that continues or
    starts a sequence, or follows a finished sentence; a definition term (in definition sections);
    a table row; or a blank line after a finished sentence. Blank lines and page breaks inside a
    sentence are joined over, and "(24)" after "twenty-four" stays inline. Returns [P]."""
    out, cur = [], None  # cur = [text, ps, pe]
    last = {}            # style -> index of the last list marker accepted in this section
    gap = False
    def flush():
        nonlocal cur
        if cur is not None:
            out.append(cur)
        cur = None
    for pno, raw in lines:
        line = raw.rstrip()
        s = line.strip()
        if not s:
            gap = True
            continue
        if TABLE_GAP.search(s):
            flush()
            out.append([line, pno, pno])  # keep table layout
            gap = False
            continue
        prev_done = cur is None or bool(TERMINAL.search(cur[0]))
        m = MARKER_RE.match(s)
        is_item = False
        if m:
            tok = m.group("p") or m.group("b")
            readings = marker_styles(tok, bool(m.group("p")))
            seq = [(st, ix) for st, ix in readings if ix == 1 or last.get(st) == ix - 1]
            short_prev = cur is not None and MARKER_RE.match(cur[0]) and len(cur[0].split()) <= 12
            if seq or prev_done or short_prev:
                is_item = True
                for st, ix in (seq or readings[:1]):
                    last[st] = ix
        is_def = bool(definitions and DEF_RE.match(s) and s.split(":")[0].upper() == s.split(":")[0])
        starts_new = cur is None or is_item or is_def or (gap and prev_done)
        gap = False
        if starts_new:
            flush()
            cur = [s, pno, pno]
        else:
            if cur[0].endswith("-") and len(cur[0]) > 1 and cur[0][-2].isalpha():
                cur[0] = cur[0] + s
            else:
                cur[0] = cur[0] + " " + s
            cur[2] = pno
    flush()
    res = []
    for t, ps, pe in out:
        t = t if TABLE_GAP.search(t.strip()) else re.sub(r"\s{2,}", " ", t)
        # drop leading blank-ish table indentation on first line of a unit later; keep here
        res.append(P(t, ps, pe))
    return res


ACRONYMS = {"COAH", "EVSE", "NJDEP", "N.J.D.O.T.", "HOA", "H.O.A.", "MLUL", "D.B.H.", "BMP", "TDR", "ROW", "GTTOD", "PTOD", "RSIS", "R.S.I.S.", "UHAC", "LED", "TV", "II", "III", "NJ", "US", "U.S."}


def nice_term(term):
    """'ACCESSORY APARTMENT' -> 'Accessory apartment' (keeps acronyms)."""
    words = term.split(" ")
    out = []
    for i, w in enumerate(words):
        core = w.strip("(),")
        if core in ACRONYMS or (len(core) > 1 and "." in core) or (w.startswith("(") and w.endswith(")")):
            out.append(w)
        else:
            out.append(w.lower())
    s = " ".join(out)
    return s[:1].upper() + s[1:]


def caption(t):
    """Short heading at the start of a subsection ("Intent. The intent of..." -> "Intent"), or None
    when the subsection opens straight into a sentence."""
    m = re.match(r"^([^.:;]{2,80}?)[.:](?:\s|$)", t)
    if not m:
        return None
    cap = m.group(1).strip()
    words = cap.split()
    if len(words) > 8 or not words[0][:1].isupper():
        return None
    # a caption is title-like: most words capitalised (allow small words like "of", "and")
    small = {"of", "and", "or", "the", "a", "an", "to", "for", "in", "on", "by", "with", "&"}
    caps = sum(1 for w in words if w[:1].isupper() or w.lower() in small or not w[:1].isalpha())
    return cap if caps == len(words) else None


def slug(s):
    s = s.lower().replace("’", "").replace("'", "")
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s[:80]


def main():
    pdf_bytes = open(PDF, "rb").read()
    sha = hashlib.sha256(pdf_bytes).hexdigest()
    pages = pdf_pages(PDF)

    # Collect body lines with page numbers, from SECTION 101 to APPENDIX A.
    body = []  # (page_no, line)
    started = False
    for pno, page in enumerate(pages, start=1):
        lines = clean_page(page.split("\n"))
        if not started:
            if any(re.match(r"^SECTION 101\.", l.strip()) for l in lines):
                started = True
            else:
                continue
        if any(l.strip() == "APPENDIX A" for l in lines[:3]):
            break
        for l in lines:
            body.append((pno, l))

    # Split into sections.
    sections = []
    cur = None
    for pno, line in body:
        s = line.strip()
        m = SECTION_RE.match(s)
        if m:
            cur = {"num": m.group(1), "heading": m.group(2), "lines": [], "pages": [pno, pno]}
            sections.append(cur)
            continue
        if cur is None:
            continue
        # Article start lines inside the stream: 'ARTICLE V' then title in caps; skip them.
        if HEADER_RE.match(line) or (s.upper() == s and s.rstrip(".") in [t.upper() for t in ARTICLES.values()] + ["TITLE & PURPOSE", "ZONES & ZONING MAP"]):
            continue
        cur["lines"].append((pno, line))
        cur["pages"][1] = pno

    # Clean section headings; table header text can leak into the heading line (e.g. 301).
    for sec in sections:
        h = re.split(r"\s{3,}", sec["heading"].strip())[0].strip()
        lines = sec["lines"]
        # heading wrapped onto next line (short all-caps line)
        first = lines[0][1].strip() if lines else ""
        if lines and not h.endswith(".") and first and first.upper() == first \
                and len(first) < 40 and not TABLE_GAP.search(first):
            h = h + " " + first
            sec["lines"] = lines[1:]
        sec["title"] = h.rstrip(".").strip().title().replace("&", "&").replace("Patco", "PATCO")
        # keep acronyms in parentheses upper-case
        sec["title"] = re.sub(r"\(([^)]+)\)", lambda m: "(" + m.group(1).upper() + ")", sec["title"])
        sec["title"] = re.sub(r"\bEvse\b", "EVSE", sec["title"])
        small = {"Of", "And", "Or", "The", "A", "An", "To", "For", "In", "On", "By", "With", "Within"}
        sec["title"] = " ".join(w.lower() if i and w in small else w for i, w in enumerate(sec["title"].split(" ")))
        sec["title"] = re.sub(r"\bH\.O\.A\.", "H.O.A.", sec["title"])

    units = []
    def emit(sec, unit_key, unit_label, paras, kind, fallback=None):
        text = "\n".join(paras).strip("\n")
        if len(text) > 18000:
            # still too long for one task (usually wide tables): split into parts by paragraph
            chunks, cur = [], []
            for p in paras:
                if cur and sum(len(x) + 1 for x in cur) + len(p) > 14000:
                    chunks.append(cur)
                    cur = []
                cur.append(p)
            chunks.append(cur)
            for i, ch in enumerate(chunks, start=1):
                k = f"{unit_key}/part-{i}" if unit_key else f"part-{i}"
                lab = f"{unit_label} (part {i} of {len(chunks)})" if unit_label else (
                    f"{fallback} (part {i} of {len(chunks)})" if fallback else f"Part {i} of {len(chunks)}")
                emit(sec, k, lab, ch, "part")
            return
        pg = [min(p.ps for p in paras if isinstance(p, P)), max(p.pe for p in paras if isinstance(p, P))]
        art = article_for(sec["num"])
        base_id = f"{JURISDICTION['id']}/zoning/{sec['num']}"
        uid = base_id if unit_key is None else f"{base_id}/{unit_key}"
        if unit_label is None and fallback:
            # no short caption in the source: heading is the section title plus the subsection number
            nice = f"Subsection {fallback}"
            title = f"{sec['title']} ({fallback})"
        else:
            nice = nice_term(unit_label) if kind == "definition" else unit_label
            title = sec["title"] if unit_label is None else (f"Definition: {nice}" if kind == "definition" else f"{sec['title']}: {unit_label}")
        cite = f"§ {sec['num']}"
        if kind == "definition":
            cite += f", \u201c{nice}\u201d"
        elif unit_key is not None:
            cite += "." + unit_key.replace("/part-", " part ").replace("/", ".") if not unit_key.startswith("part-") else f" (part {unit_key[5:]})"
        am = []  # filled in by flag_amendments.py
        units.append({
            "id": uid,
            "jurisdiction": JURISDICTION,
            "code": CODE,
            "citation": cite,
            "citation_full": f"Cherry Hill Twp. Zoning Ord. {cite}",
            "path": [f"Article {art}. {ARTICLES[art]}", f"§ {sec['num']}. {sec['title']}"] + ([nice] if (unit_label or fallback) else []),
            "article": art,
            "section": sec["num"],
            "section_title": sec["title"],
            "unit": unit_key,
            "unit_kind": kind,
            "title": title,
            "text": text,
            "word_count": len(text.split()),
            "has_table": any(TABLE_GAP.search(l.strip()) for l in text.split("\n")),
            "source": {
                "url": SOURCE_URL,
                "publisher": PUBLISHER,
                "document": "Cherry Hill Township Zoning Ordinance, Amended as of November 2022",
                "pages": f"{pg[0]}-{pg[1]}" if pg[0] != pg[1] else str(pg[0]),
                "fetched_at": FETCHED_AT,
                "sha256": sha,
                "method": "pdf-text",
            },
            "status": "amended_after_source" if am else "as_of_source",
            "amended_by": am,
            "license": LICENSE,
        })

    for sec in sections:
        is_def = sec["num"] == "202"
        paras = reflow(sec["lines"], definitions=is_def)
        if not paras:
            # e.g. "SECTION 425. RESERVED" has a heading and no body
            paras = [P("RESERVED" if sec["title"].lower() == "reserved" else "[No text in source]", sec["pages"][0], sec["pages"][0])]
        if is_def:
            # one unit per defined term
            groups, cur = [], None
            for p in paras:
                m = DEF_RE.match(p)
                if m and m.group(1).upper() == m.group(1):
                    cur = [m.group(1).strip(), [p]]
                    groups.append(cur)
                elif cur:
                    cur[1].append(p)
                else:
                    cur = ["Introduction", [p]]
                    groups.append(cur)
            seen = {}
            for term, ps in groups:
                k = slug(term)
                seen[k] = seen.get(k, 0) + 1
                if seen[k] > 1:
                    k = f"{k}-{seen[k]}"
                emit(sec, k, term, ps, "definition")
            continue
        words = sum(len(p.split()) for p in paras)
        if words <= 1200:
            emit(sec, None, None, paras, "section")
            continue
        # split long sections at top-level lettered subsections A., B., C. ... (sequential only)
        firsts = [re.match(r"^([A-Z])\.\s", p) for p in paras]
        firsts = [m.group(1) for m in firsts if m]
        # usually starts at A; a few sections in the source start at a later letter (e.g. 424 starts at D)
        expected = "A" if "A" in firsts else (firsts[0] if firsts else "A")
        parts = [["intro", []]]
        for p in paras:
            m = re.match(r"^([A-Z])\.\s", p)
            if m and m.group(1) == expected:
                parts.append([expected, [p]])
                expected = chr(ord(expected) + 1)
            else:
                parts[-1][1].append(p)
        if len(parts) <= 2:
            emit(sec, None, None, paras, "section")
            continue
        intro = parts[0][1]
        rest = parts[1:]
        intro_words = sum(len(p.split()) for p in intro)
        if intro and intro_words < 60:
            rest[0][1] = intro + rest[0][1]  # short lead-in: attach to A
        elif intro:
            emit(sec, "intro", "Introduction", intro, "subsection")
        for key, ps in rest:
            first = next(p for p in ps if re.match(r"^[A-Z]\.\s", p))
            cap = caption(re.sub(r"^[A-Z]\.\s*", "", first))
            label = f"{key}. {cap}" if cap else None
            if sum(len(p.split()) for p in ps) > 2500:
                # very long subsection: split again at sequential numbered items 1. 2. 3.
                sub, nxt = [["lead", []]], 1
                for p in ps:
                    m = re.match(r"^(\d{1,2})\.\s", p)
                    if m and int(m.group(1)) == nxt:
                        sub.append([str(nxt), [p]])
                        nxt += 1
                    else:
                        sub[-1][1].append(p)
                if len(sub) > 2:
                    lead = sub[0][1]
                    sub = sub[1:]
                    sub[0][1] = lead + sub[0][1]
                    for n, sps in sub:
                        item = next((p for p in sps if re.match(rf"^{n}\.\s", p)), "")
                        ncap = caption(re.sub(r"^\d{1,2}\.\s*", "", item))
                        emit(sec, f"{key}/{n}", f"{key}.{n}. {ncap}" if ncap else None, sps, "subsection",
                             fallback=f"{key}.{n}")
                    continue
            emit(sec, key, label, ps, "subsection", fallback=key)

    with open(OUT, "w") as f:
        for u in units:
            f.write(json.dumps(u, ensure_ascii=False) + "\n")
    print(f"sections={len(sections)} units={len(units)} words={sum(u['word_count'] for u in units)}", file=sys.stderr)


if __name__ == "__main__":
    main()
