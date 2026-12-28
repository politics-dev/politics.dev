#!/usr/bin/env python3
"""Split the NJ Legislature's bulk statutes file (STATUTES.TXT inside
https://pub.njleg.gov/statutes/STATUTES-TEXT.zip) into law units.

Usage: python3 -I nj_statutes.py <STATUTES-TEXT.zip> <out.jsonl> <fetched_at ISO> <prefix>
  prefix: section-number prefix to keep, e.g. "40:55D-" (Municipal Land Use Law) or "40A:" (a whole title)
"""
import hashlib, json, re, sys, zipfile

ZIP, OUT, FETCHED_AT, PREFIX = sys.argv[1:5]
SOURCE_URL = "https://pub.njleg.gov/statutes/STATUTES-TEXT.zip"
JURISDICTION = {"id": "us-nj", "name": "State of New Jersey", "display": "New Jersey", "level": "state",
                "country": "US", "state": "NJ", "fips": "34"}
LICENSE = "public-domain (enacted law; government edicts doctrine). Text from the NJ Legislature's own bulk download."
CHAPTER_NAMES = {"40:55D": "Municipal Land Use Law"}
TITLE_NAMES = {"40": "Municipalities and Counties", "40A": "Municipalities and Counties"}

HEAD = re.compile(r"^(\d+[A-Z]?:\d+[A-Z]*-\d+[A-Za-z]*\d*(?:\.\d+[A-Za-z]*\d*)*)\.?\s+(\S.*)$")  # same as nj_laws.py
HIST = re.compile(r"^(L\.\s?\d{4}|Amended|Repealed|Source:|L\.\d{4})")
MAX_CHARS = 20000


def main():
    raw = open(ZIP, "rb").read()
    sha = hashlib.sha256(raw).hexdigest()
    with zipfile.ZipFile(ZIP) as z:
        txt = z.read("STATUTES.TXT").decode("cp1252", errors="replace")
    lines = txt.replace("\r\n", "\n").split("\n")
    as_of = re.search(r"\(UPDATED THROUGH\s+(.+?)\)", "\n".join(lines[:5]))
    as_of = re.sub(r"\s+", " ", as_of.group(1)) if as_of else None

    secs, cur = [], None
    for l in lines:
        m = HEAD.match(l)
        if m and not l.startswith((" ", "\t")):
            cur = {"num": m.group(1), "catch": m.group(2).strip(), "body": []}
            secs.append(cur)
        elif cur is not None:
            if re.match(r"^TITLE\s+\d+[A-Z]?\s{2,}", l):
                cur = None
                continue
            cur["body"].append(l)

    units = []
    for s in secs:
        if not s["num"].startswith(PREFIX):
            continue
        paras = [re.sub(r"[ \t]+", " ", p).strip() for p in s["body"]]
        paras = [p for p in paras if p]
        history = []
        while paras and HIST.match(paras[-1]):
            history.insert(0, paras.pop())
        text = "\n".join(paras).strip() or "[No text in source]"
        title_no, rest = s["num"].split(":", 1)
        chap = s["num"].rsplit("-", 1)[0]
        catch = s["catch"].rstrip(".").strip()
        base = {
            "jurisdiction": JURISDICTION,
            "code": {"id": "us-nj/statutes", "title": "New Jersey Statutes", "as_of": as_of,
                     "part": f"{CHAPTER_NAMES.get(chap, 'Chapter ' + chap)} (N.J.S.A. {chap}-1 et seq.)"},
            "section": s["num"],
            "history": " ".join(history) or None,
            "source": {"url": SOURCE_URL, "publisher": "New Jersey Legislature, Office of Legislative Services",
                       "document": f"STATUTES.TXT, New Jersey General and Permanent Statutes (updated through {as_of})",
                       "pages": None, "fetched_at": FETCHED_AT, "sha256": sha, "method": "bulk-text"},
            "status": "as_of_source",
            "amended_by": [],
            "license": LICENSE,
        }
        chunks = [text]
        if len(text) > MAX_CHARS:
            chunks, curc = [], ""
            for p in text.split("\n"):
                if curc and len(curc) + len(p) + 1 > MAX_CHARS * 0.6:
                    chunks.append(curc)
                    curc = p
                else:
                    curc = (curc + "\n" + p) if curc else p
            chunks.append(curc)
        for i, chunk in enumerate(chunks, start=1):
            part = f" (part {i} of {len(chunks)})" if len(chunks) > 1 else ""
            units.append(dict(
                id=f"us-nj/statutes/{s['num']}" + (f"/part-{i}" if len(chunks) > 1 else ""),
                citation=f"N.J.S.A. {s['num']}" + part,
                path=[f"Title {title_no}. {TITLE_NAMES.get(title_no, '')}".strip().rstrip("."),
                      f"{CHAPTER_NAMES.get(chap, 'Chapter ' + chap)}", f"{s['num']}. {catch}"],
                title=catch + part,
                text=chunk,
                word_count=len(chunk.split()),
                **base,
            ))
    with open(OUT, "w") as f:
        for u in units:
            f.write(json.dumps(u, ensure_ascii=False) + "\n")
    print(f"as_of={as_of} sections={len(set(u['section'] for u in units))} units={len(units)} words={sum(u['word_count'] for u in units)}", file=sys.stderr)


if __name__ == "__main__":
    main()
