#!/usr/bin/env python3
"""Check the written law files against the official files they came from, character for character.

Layout (paragraph breaks, markdown table bars, footnote markers, the notes the build adds such as
*Source:*) is ignored; every other character must match. The US Code's footnotes are checked too. Run by the build scripts after writing;
exits 1 on any mismatch so a refresh with a parsing problem never reaches a pull request.

  python3 -I verify_laws.py usc  <united-states/laws> <folder with usc01.xml ...>
  python3 -I verify_laws.py cfr  <united-states/laws> <folder with the eCFR bulk title files (or the older part files)>
  python3 -I verify_laws.py nj   <united-states/states/new-jersey/laws> <STATUTES-TEXT.zip>
  python3 -I verify_laws.py dc   <united-states/states/district-of-columbia/laws> <checkout of DCCouncil/law-xml-codified>
"""
import glob
import os
import re
import sys
import zipfile

from lxml import etree

NS = "{http://xml.house.gov/schemas/uslm/1.0}"
SQUASH = re.compile(r"[\s.\u2014|\-^\\]")


def squash(t):
    return SQUASH.sub("", t)


def split(path):
    text = open(path, encoding="utf-8").read()
    fm, body = text.split("\n---\n", 1)
    return fm, body


def report(kind, n, bad):
    print(f"{kind}: checked {n} sections, {len(bad)} differ from the source")
    for b in bad[:10]:
        print("  ", b)
    return 1 if bad or not n else 0


def verify_usc(laws, xml_dir):
    def raw(sec):
        out = []

        def walk(e, top=False):
            if e.tag in (NS + "notes", NS + "sourceCredit", NS + "note"):
                return
            if e.tag == NS + "ref" and e.get("class") == "footnoteRef":
                return
            if e.text:
                out.append(e.text)
            for c in e:
                if top and c.tag in (NS + "num", NS + "heading"):
                    if c.tail:
                        out.append(c.tail)
                    continue
                walk(c)
                if c.tail:
                    out.append(c.tail)
        walk(sec, True)
        return squash("".join(out))

    def notes(sec):
        """The section's own footnotes, without their numbers."""
        return [squash("".join(e.itertext())[len("".join(num.itertext())) if (num := e.find(NS + "num")) is not None else 0:])
                for e in sec.iter(NS + "note")
                if (e.get("type") == "footnote" or (e.get("id") or "").startswith("fn"))
                and not any(a.tag == NS + "notes" for a in e.iterancestors())]

    index, bad, n = {}, [], 0
    for path in sorted(glob.glob(os.path.join(laws, "usc", "*", "*", "*.md"))):
        if os.path.basename(path) == "README.md":
            continue
        fm, body = split(path)
        t = re.search(r"^code: us/usc/(\d+)", fm, re.M).group(1)
        sid = re.search(r"^id: us/usc/\d+/(.+)$", fm, re.M).group(1)
        if t not in index:
            root = etree.parse(os.path.join(xml_dir, f"usc{int(t):02d}.xml")).getroot()
            index[t] = {}
            for x in root.iter(NS + "section"):
                if x.get("identifier") and not any(a.tag in (NS + "notes", NS + "note", NS + "quotedContent") for a in x.iterancestors()):
                    index[t].setdefault(x.get("identifier"), []).append(x)
        nth = {"second": 1, "third": 2, "fourth": 3}
        m = re.match(r"^(.+)-(second|third|fourth)$", sid)   # a number Congress used twice
        found = index[t].get(f"/us/usc/t{t}/s{m.group(1) if m else sid}", [])
        k = nth[m.group(2)] if m else 0
        sec = found[k] if len(found) > k else None
        lines = [l for l in body.split("\n") if l.strip() and not l.startswith(("# ", "*Source:*")) and not re.match(r"^\[\^\d+\]:", l)]
        mine = squash(re.sub(r"\[\^\d+\]", "", " ".join(lines)).replace("---", " "))
        n += 1
        # The squash above ignores periods and dashes (the layout adds ".—" after headings), so also catch a doubled period.
        if sec is None or raw(sec) != mine or "..—" in body:
            bad.append(path)
            continue
        # Footnotes: every one we wrote must be the official note, word for word, never blank.
        official = notes(sec)
        if any(not t or t not in official for t in map(squash, re.findall(r"(?m)^\[\^\d+\]:[ \t]*(.*)$", body))):
            bad.append(path + " (a footnote is blank or differs)")
    return report("US Code", n, bad)


def verify_cfr(laws, ecfr_dir):
    skip = {"HEAD", "CITA", "SECAUTH", "FTNT", "EFFDNOT", "FTREF", "XREF"}

    def raw(sec):
        keys = set()
        for f in sec.iter("FTNT"):
            for p in f.iter("P"):
                m = re.match(r"^(\d+[a-z]?|[a-z])\s", " ".join("".join(p.itertext()).split()))
                if m:
                    keys.add(m.group(1))
        out = []

        def walk(e, top=False):
            tag = e.tag if isinstance(e.tag, str) else ""
            if tag in skip and not top:
                return
            if tag == "SU" and re.fullmatch(r"(\d+[a-z]?|[a-z])([\s,]+(\d+[a-z]?|[a-z]))*", (e.text or "").strip()) and (
                    (e.getnext() is not None and e.getnext().tag == "FTREF") or (e.text or "").strip() in keys):
                return   # a footnote number, written as [^n]
            if e.text and tag not in skip:
                out.append(e.text)
            for c in e:
                walk(c)
                if c.tail:
                    out.append(c.tail)
        walk(sec, True)
        return squash("".join(out))

    bulk = bool(glob.glob(os.path.join(ecfr_dir, "ECFR-title*.xml")))
    if bulk:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import us_national as U

    def bulk_index(t):
        """Section id -> DIV8 for one title, numbered the way us_national.build_cfr_bulk numbers them."""
        p = os.path.join(ecfr_dir, f"ECFR-title{t}.xml")
        out = {}
        if not os.path.exists(p):
            return None
        for part in etree.parse(p, etree.XMLParser(huge_tree=True)).getroot().iter("DIV5"):
            if part.get("TYPE") != "PART":
                continue
            seen = {}
            for x in part.iter("DIV8"):
                if x.get("TYPE") != "SECTION" or any(a.tag == "DIV9" for a in x.iterancestors()):
                    continue
                parsed = U.cfr_head(" ".join("".join(x.findtext("HEAD") or "").split()), part.get("N") or "")
                if not parsed:
                    continue
                num = parsed[0]
                k = out.setdefault("#n", {}).get(num, 0) + 1
                out["#n"][num] = k
                out[num if k == 1 else f"{num}-{U.ORDINAL.get(k, str(k))}"] = x
        return out

    trees, bad, n = {}, [], 0
    paths = glob.glob(os.path.join(laws, "cfr", "*", "part-*", "*.md")) + glob.glob(os.path.join(laws, "cfr", "*", "part-*", "*", "*.md"))
    for path in sorted(paths, key=lambda p: (int(p.split(os.sep + "cfr" + os.sep)[1].split(os.sep)[0]), p)):
        if os.path.basename(path) == "README.md":
            continue
        fm, body = split(path)
        src = re.search(r'^source: "?([^"\n]+)"?$', fm, re.M).group(1)
        sid = re.search(r"^id: \"?us/cfr/\d+/([^\"\n]+)\"?$", fm, re.M).group(1)
        if bulk:
            key = re.search(r"^code: us/cfr/(\d+)$", fm, re.M).group(1)
            if key not in trees:
                trees.clear()   # one title at a time: the big titles are large trees
                trees[key] = bulk_index(key)
        else:
            m = re.search(r"title-(\d+)\.xml\?part=(\w+)(?:&subpart=(\w+))?", src)
            key = f"t{m.group(1)}p{m.group(2)}{m.group(3) or ''}.xml"
            if key not in trees:
                p = os.path.join(ecfr_dir, key)
                trees[key] = {x.get("N"): x for x in etree.parse(p).getroot().iter("DIV8")} if os.path.exists(p) else None
        if trees[key] is None:
            continue   # a section kept from an earlier edition whose part was not refetched
        sec = trees[key].get(sid)
        keep = [l for l in body.split("\n") if not l.startswith(("# ", "*Source:*", "*Authority:*", "*Effective date note",
                                                                 "*Amendment note", "[^")) or re.match(r"^\[\^\d+\][^:]", l)]
        mine = re.sub(r"\[\^\d+\]", "", "\n".join(keep))
        mine = mine.replace("[image in the official text]", "").replace("[Image in the official text.]", "")
        mine = re.sub(r"^\| --- .*$", "", mine, flags=re.M)
        n += 1
        if sec is None or raw(sec) != squash(mine).replace("|---", ""):
            bad.append(path)
    return report("Regulations", n, bad)


def verify_nj(laws, zip_path):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import nj_laws as N
    _, secs = N.parse_statutes(zip_path)
    raw = zipfile.ZipFile(zip_path).read("STATUTES.TXT").decode("cp1252", errors="replace").replace("\r\n", "\n")
    lines = raw.split("\n")
    first = next(i for i, l in enumerate(lines) if N.HEAD.match(l))
    kept = [l for l in lines[first:] if not re.match(r"^TITLE\s+\d+[A-Z]?\s", l)]
    lost = len(squash("".join(kept))) - len(squash("".join(s["num"] + s["catch"] + "".join(s["paras"]) + s["history"] for s in secs)))
    # Only section-number dots and the editor's "reallocated" lines may go missing: about one character a section.
    print(f"NJ statutes: parser kept all but {lost:,} characters of {len(secs):,} sections")
    by = {}
    for s in secs:
        by.setdefault(s["num"], []).append(squash(s["history"] + "".join(s["paras"])))   # a number codified twice has two
    bad, n = [], 0
    for path in sorted(glob.glob(os.path.join(laws, "statutes", "*", "*.md"))):
        if os.path.basename(path) == "README.md":
            continue
        fm, body = split(path)
        if not re.search(r"^(act: |index: toc$)", fm, re.M):
            continue   # the Municipal Land Use Law, written by tools/laws_to_files.py from data/sections
        sid = re.search(r'^id: "?us-nj/statutes/([^"\n]+)"?$', fm, re.M).group(1)
        num = re.sub(r"-(second|third|fourth|fifth|sixth)$", "", sid)
        body = re.sub(r"^# .*$", "", body, count=1, flags=re.M).replace("*History:* ", "").replace("[No text in source]", "")
        n += 1
        if squash(body) not in by.get(num, []):
            bad.append(path)
    code = report("NJ statutes", n, bad)
    if lost > 2 * len(secs):
        print("  the parser dropped more text than section-number punctuation explains")
        code = 1
    return code


def verify_dc(laws, repo):
    """Every D.C. Code file against the Council's XML: all text in the section except its number and heading,
    the annotations and the codification instructions."""
    ns = "{https://code.dccouncil.us/schemas/dc-library}"
    codify = "{https://code.dccouncil.us/schemas/codify}"
    files = {}
    for dp, _, fns in os.walk(os.path.join(repo, "us", "dc", "council", "code", "titles")):
        if os.path.basename(dp) == "sections":
            for fn in fns:
                files.setdefault(fn[:-4], os.path.join(dp, fn))

    def raw(sec):
        out = []

        def walk(e, top=False):
            if not isinstance(e.tag, str) or e.tag.startswith(codify) or e.tag in (ns + "annotations", ns + "reason"):
                return
            if e.text and not (top is False and False):
                out.append(e.text)
            for c in e:
                if top and c.tag in (ns + "num", ns + "heading", ns + "prefix"):
                    continue
                walk(c)
                if c.tail:
                    out.append(c.tail)
        walk(sec, True)
        return squash("".join(out))

    bad, n = [], 0
    for path in sorted(glob.glob(os.path.join(laws, "code", "*", "*", "*.md"))):
        if os.path.basename(path) == "README.md":
            continue
        fm, body = split(path)
        num = re.search(r'^id: "?us-dc/code/([^"\n]+)"?$', fm, re.M).group(1)
        src = files.get(num.replace(":", "~"))   # the Council names 28:1-101's file 28~1-101.xml
        lines = [l for l in body.split("\n") if l.strip() and not l.startswith(("# ", "*History:*", "*Status (Council):*"))]
        mine = squash(" ".join(lines).replace("---", " "))
        n += 1
        if src is None or raw(etree.parse(src).getroot()) != mine:
            bad.append(path)
    return report("D.C. Code", n, bad)


def main():
    if len(sys.argv) != 4 or sys.argv[1] not in ("usc", "cfr", "nj", "dc"):
        sys.exit(__doc__)
    kind, laws, src = sys.argv[1:]
    sys.exit({"usc": verify_usc, "cfr": verify_cfr, "nj": verify_nj, "dc": verify_dc}[kind](laws, src))


if __name__ == "__main__":
    main()
