#!/usr/bin/env python3
"""Extract the text of zoning amendments Cherry Hill adopted after the November 2022 compilation.
Text PDFs use pdftotext; scanned PDFs are OCR'd with tesseract (method "ocr": check before quoting).

Usage: python3 -I cherry_hill_amendments.py <raw_dir> <out.jsonl> <fetched_at ISO>
Expects <raw_dir>/doc_<DocumentCenter id>.pdf for each id below.
"""
import concurrent.futures as cf, hashlib, json, os, re, subprocess, sys, tempfile

RAW, OUT, FETCHED_AT = sys.argv[1:4]

JURISDICTION = {"id": "us-nj-cherry-hill", "name": "Cherry Hill Township", "display": "Cherry Hill, NJ", "level": "city",
                "country": "US", "state": "NJ", "county": "Camden", "fips": "3400712280"}
LICENSE = {"status": "public-domain", "basis": "Enacted municipal law is not subject to copyright (government edicts doctrine). Text from the Township's own publication."}

# (ordinance, DocumentCenter id, file name on chnj.gov, what the Township says it changes, zoning sections touched)
DOCS = [
    ("2024-05", "16587", "ORDINANCE-2024-05-AMENDING-THE-CHT-ZONING-ORDINANCE", "Section 422 (AHC Overlay Zone)", ["422"]),
    ("2024-7", "17355", "Ordinance-2024-7-Stormwater-Zoning-Ordinance-Amendment_Signed-and-Adopted-12-30-2024", "Sections 516 & 202 (Stormwater and Definitions)", ["516", "202"]),
    ("2025-01", "17706", "ORDINANCE-2025-01-AMENDING-THE-CHERRY-HILL-TOWNSHIP-ORDINANCE", "Section 302 via 422 (AHC Overlay Zoning Map Amendments)", ["302", "422"]),
    ("2025-3", "20666", "Ordinance-2025-3-Application-and-Escrow-Fees", "Section 901 (Application and Escrow Fees)", ["901"]),
    ("2025-06", "19039", "ORDINANCE-2025-06-RIMU-OVERLAY-ZONE-SECTION-425---ADOPTED-09-29-2025", "Sections 301, 302, 425 (RIMU Overlay Zone)", ["301", "302", "425"]),
    ("2025-8", "19503", "Ordinance-2025-8--Community-Solar_Final_SIGNED", "Section 432.C (Solar Energy)", ["432"]),
    ("2026-5", "20596", "Section-428-Three-Executive-Campus-TECO-Overlay-Zone-Ordinance-2026-5", "Section 428 (TECO Overlay Zone)", ["428"]),
    ("2026-6", "20665", "Ordinance-2026-6-Consolidated-Ordinances", "Sections 202, 426, 427, 902, 1001-1025 (GTTOD, PATCO, Affordable Housing)", ["202", "426", "427", "902"] + [str(n) for n in range(1001, 1026)]),
    ("2026-10", "21254", "2026-10_Ordinance-Data-Centers_Signed", "Sections 401, 432, 202 (Data Centers, Accessory Uses, Definitions)", ["401", "432", "202"]),
    ("2026-15", "21906", "Ordinance-2026-15_Signed-10-26-2026", "Section 516.J (Stormwater Maintenance & Repair)", ["516"]),
]


def page_count(pdf):
    out = subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout
    return int(re.search(r"Pages:\s+(\d+)", out).group(1))


def text_page(pdf, n):
    return subprocess.run(["pdftotext", "-layout", "-f", str(n), "-l", str(n), pdf, "-"], capture_output=True, text=True).stdout


def ocr_page(pdf, n):
    with tempfile.TemporaryDirectory() as d:
        base = os.path.join(d, "p")
        subprocess.run(["pdftoppm", "-r", "300", "-gray", "-f", str(n), "-l", str(n), "-png", pdf, base], check=True)
        png = [f for f in os.listdir(d) if f.endswith(".png")][0]
        # one OpenMP thread per tesseract: several in parallel otherwise thrash the CPU
        env = dict(os.environ, OMP_THREAD_LIMIT="1")
        return subprocess.run(["tesseract", os.path.join(d, png), "-", "--psm", "6"], capture_output=True, text=True, env=env).stdout


def clean(t):
    lines = [l.rstrip() for l in t.replace("\f", "\n").split("\n")]
    out, blank = [], 0
    for l in lines:
        if not l.strip():
            blank += 1
            if blank > 1:
                continue
        else:
            blank = 0
        out.append(l.strip() if not re.search(r"\S {4,}\S", l.strip()) else l)
    return "\n".join(out).strip()


def process(item):
    ordn, did, fname, scope, secs = item
    pdf = os.path.join(RAW, f"doc_{did}.pdf")
    sha = hashlib.sha256(open(pdf, "rb").read()).hexdigest()
    n = page_count(pdf)
    pages, methods = [], set()
    for i in range(1, n + 1):
        t = text_page(pdf, i)
        if len(t.split()) < 25:
            t = ocr_page(pdf, i)
            methods.add("ocr")
        else:
            methods.add("pdf-text")
        pages.append(clean(t))
    text = "\n\n".join(f"[page {i}]\n{p}" for i, p in enumerate(pages, start=1))
    method = "ocr" if methods == {"ocr"} else ("mixed" if "ocr" in methods else "pdf-text")
    return {
        "id": f"us-nj-cherry-hill/ordinances/{ordn}",
        "jurisdiction": JURISDICTION,
        "kind": "amending_ordinance",
        "ordinance": ordn,
        "title": f"Cherry Hill Township Ordinance {ordn}: {scope}",
        "amends": [f"us-nj-cherry-hill/zoning/{s}" for s in secs],
        "amends_scope": scope,
        "text": text,
        "word_count": len(text.split()),
        "source": {"url": f"https://chnj.gov/DocumentCenter/View/{did}/{fname}", "publisher": "Township of Cherry Hill",
                   "pages": n, "fetched_at": FETCHED_AT, "sha256": sha, "method": method},
        "note": "OCR text from a scanned, signed ordinance: may contain recognition errors; verify against the PDF before quoting." if "ocr" in methods else None,
        "license": LICENSE,
    }


def main():
    with cf.ThreadPoolExecutor(max_workers=4) as ex:
        recs = list(ex.map(process, DOCS))
    with open(OUT, "w") as f:
        for r in recs:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
            print(r["ordinance"], r["source"]["method"], r["source"]["pages"], r["word_count"], file=sys.stderr)


if __name__ == "__main__":
    main()
