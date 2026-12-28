#!/usr/bin/env python3
"""Mark exactly which Cherry Hill zoning units later ordinances changed.

The compiled ordinance on chnj.gov is "amended as of November 2022". Ten ordinances adopted since
then change parts of it. A unit they change gets status "amended_after_source" (the server never hands
it out for Propose; it becomes a Capture task). Units in the same section that the ordinance does not
touch stay "as_of_source" and list the ordinance under related_amendments.

The scope table below was read by hand from each ordinance's text (see data/sources/). Definition
changes are matched by term (fuzzy, because several ordinances are OCR'd scans).

Usage: python3 -I flag_amendments.py <us-nj-cherry-hill-zoning.jsonl> <amendments.jsonl>   (rewrites the first file)
"""
import difflib, json, re, sys

SECTIONS, AMENDS = sys.argv[1:3]

# ordinance -> list of (section, unit keys or None for the whole section, what the ordinance says)
SCOPE = {
    "2024-05": [("422", None, "Section 422 repealed and replaced by a new Agricultural-Horticultural Commercial (AHC) Overlay Zone"),
                ("302", None, "Zoning Map amended to add the AHC Overlay Zone")],
    "2024-7": [("516", None, "Section 516 (Stormwater Management) repealed and replaced"),
               ("202", ["PUBLIC ROADWAY OR RAILROAD", "PUBLIC TRANSPORTATION ENTITY"], "Two definitions added to Section 202")],
    "2025-01": [("302", None, "Zoning Map amended (AHC Overlay Zone)")],
    "2025-3": [("901", None, "Fee & Escrow Schedule in Section 901 amended"),
               ("902", ["F"], "Section 902(F) amended"),
               ("905", ["A"], "Section 905(A)(4) and the Tax Map Updates table after it amended")],
    "2025-06": [("301", None, "Section 301 amended to add the RIMU district"),
                ("302", None, "Zoning Map amended to add the RIMU Overlay Zone"),
                ("425", None, "Section 425 (Reserved) replaced by the Residential-Inclusionary Mixed Use (RIMU) Overlay Zone")],
    "2025-8": [("432", ["C"], "Section 432.C (Solar Energy) repealed and replaced")],
    "2026-5": [("301", None, "Section 301 amended to add the TECO district"),
               ("302", None, "Zoning Map amended to add the TECO Overlay Zone")],
    "2026-6": [("202", "DEFS", "Definitions added or superseded in Section 202"),
               ("426", ["A", "F"], "Section 426 subsections A.3 and F.2.b amended"),
               ("427", ["A", "F"], "Section 427 subsections A.3 and F.2.b amended"),
               ("902", None, "Section 902 repealed and replaced"),
               ] + [(str(n), None, "Article X repealed and replaced by new Sections 1001-1025") for n in range(1001, 1020)],
    "2026-10": [("202", "DEFS", "Definitions added or replaced in Section 202"),
                ("401", ["J"], "Section 401.J (Specifically Prohibited Uses) amended to add a prohibition"),
                ("432", ["H"], "New subsection 432.H (Accessory Server Rooms) added")],
    "2026-15": [("516", ["J"], "Section 516.J.1.c.v (stormwater maintenance reporting) amended")],
}
# Sections that exist only in the amendments (not in the November 2022 compilation): Capture adds them.
NEW_SECTIONS = {
    "2024-05": ["422 (AHC Overlay Zone; the compilation shows it as Reserved)"],
    "2025-06": ["425 Residential-Inclusionary Mixed Use (RIMU) Overlay Zone"],
    "2026-5": ["428 Three Executive Campus (TECO) Overlay Zone"],
    "2026-6": ["1001-1025 (new Article X)"],
    "2026-10": ["432.H Accessory Server Rooms"],
}


def norm(t):
    t = t.lower().replace("’", "'")
    t = re.sub(r"[^a-z0-9]+", " ", t).strip()
    return re.sub(r"s\b", "", t)  # crude singular


def defs_in(text, start, end):
    seg = text[text.find(start): (text.find(end) if end and text.find(end) > 0 else None)]
    out = []
    for line in seg.split("\n"):
        m = re.match(r"^\s*[“\"]?([A-Z][A-Za-z0-9’'\-/ ,()&]{1,70}?)[”\"]?\s*(?::|means\b)", line)
        if m and not re.match(r"(?i)^(section|whereas|now|page)", m.group(1)):
            out.append(m.group(1).strip())
    return out


def main():
    units = [json.loads(l) for l in open(SECTIONS, encoding="utf-8")]
    amends = {r["ordinance"]: r for r in (json.loads(l) for l in open(AMENDS, encoding="utf-8"))}
    defs = {u["id"]: u for u in units if u["section"] == "202"}
    term_of = {uid: norm(u["path"][-1]) for uid, u in defs.items()}

    def_terms = {
        "2026-6": defs_in(amends["2026-6"]["text"], "SECTION 1.", "SECTION 2."),
        "2026-10": defs_in(amends["2026-10"]["text"], "Section 1.", "Section 2."),
    }

    hits = {}      # unit id -> [amendment refs]
    related = {}   # section -> [amendment refs]
    new_terms = {}
    for ordn, scope in SCOPE.items():
        a = amends[ordn]
        for sec, keys, what in scope:
            ref = {"ordinance": ordn, "change": what, "url": a["source"]["url"], "text_id": a["id"]}
            related.setdefault(sec, []).append(ref)
            sec_units = [u for u in units if u["section"] == sec]
            if keys is None:
                targets = sec_units
            elif keys == "DEFS" or (sec == "202"):
                terms = def_terms.get(ordn, keys if isinstance(keys, list) else [])
                targets = []
                for t in terms:
                    nt = norm(t)
                    best = difflib.get_close_matches(nt, list(set(term_of.values())), n=1, cutoff=0.86)
                    if best:
                        targets += [defs[uid] for uid, tt in term_of.items() if tt == best[0]]
                    else:
                        new_terms.setdefault(ordn, []).append(t)
            else:
                split = [u for u in sec_units if u.get("unit")]
                if not split:
                    targets = sec_units  # section kept whole: flag it
                else:
                    targets = [u for u in split if u["unit"].split("/")[0] in keys]
                    # new subsection that doesn't exist in the compilation: nothing to flag
            for u in targets:
                hits.setdefault(u["id"], [])
                if ref not in hits[u["id"]]:
                    hits[u["id"]].append(ref)

    for u in units:
        u["amended_by"] = hits.get(u["id"], [])
        u["status"] = "amended_after_source" if u["amended_by"] else "as_of_source"
        rel = [r for r in related.get(u["section"], []) if r not in u["amended_by"]]
        u["related_amendments"] = rel
    with open(SECTIONS, "w", encoding="utf-8") as f:
        for u in units:
            f.write(json.dumps(u, ensure_ascii=False) + "\n")
    flagged = sum(1 for u in units if u["status"] == "amended_after_source")
    print(f"flagged {flagged} of {len(units)} units", file=sys.stderr)
    print(json.dumps({"new_definition_terms_not_in_compilation": new_terms, "new_sections": NEW_SECTIONS}, indent=1, ensure_ascii=False), file=sys.stderr)


if __name__ == "__main__":
    main()
