#!/usr/bin/env python3
"""Lay out a city or county code from LOCUS so people and agents can find things in it.

  python3 tools/codebook.py us-ks-humboldt [more place ids]   # one place's code, or several
  python3 tools/codebook.py --state ks                        # every LOCUS code in a state
  python3 tools/codebook.py --state ks --check                # fails if any page is out of date

It reads a code folder (<place>/laws/city-code-locus/ or county-code-locus/) as it stands, in either
layout: the part-NNN.md files data/ingest/locus_local.py writes, or the chapter files this writes.
Then it writes, in the same folder:

  NN-name.md      the law, one file per chapter (about 150 KB at most; a longer chapter is split)
  sections.tsv    every section: id, number, title, summary, topics, everyday words, words, kind, file
  topics/*.md     the sections on one topic, then what the county, state and nation have on it
  README.md       the chapters, how to search, and where the text comes from

and, one level up, <place>/laws/guide.json: chapter names, quick answers and topic counts. Run
tools/build_places.py after this: it puts them on the place's homepage and writes the state's topic pages.

The section text and ids never change: every run compares each section with what it read before it
writes anything. To recategorize, edit the topics in sections.tsv (or the topic list in
data/topics.json, or the names in guide.json) and run this again; only the pages change.

What is written by hand or by AI, and kept: the summary, topics and also columns of sections.tsv, and
name, about, answers, missing, model and written in guide.json. The rest is generated. A chapter
gets its file name when it first gets a name, and keeps it after that, so links don't break.
"""
import argparse
import collections
import csv
import io
import json
import os
import re
import sys
import textwrap

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paths  # noqa: E402
import pdlib as P  # noqa: E402

TOPICS_JSON = os.path.join("data", "topics.json")
GUIDE = "guide.json"
FIELDS = ("id", "number", "title", "summary", "topics", "also", "words", "kind", "file")
LABELS = ("summary", "topics", "also")
MAX_FILE = 150_000      # bytes in a chapter file: easy to open on GitHub, and inside its code search limit
ROW_BYTES = 370         # allowance per section for its table row, anchor and id line
TABLE_VIEW = 512 * 1024   # GitHub shows a .tsv as a table with a filter box up to this size
ABOUT = "AI-written guide, not the law: summaries, topics, chapter names and answers can be wrong. Read the section."
LICENSE_NOTE = "license: \"Text via LOCUS, CC BY-NC 4.0 (see LICENSE.md in this folder); the law itself is public domain\""
FRONT = "front"
GAP = 0.05                              # a guide missing more of its sections than this says so


# ---------- headings: the section number, the chapter it belongs to, a readable title ----------

LATEX_S = re.compile(r"\$?\\S\$?")
PREFIX = re.compile(r"^\s*(?:\*\*|\*|#+\s*)?\s*(?:§\s*§|§|SS(?=\s*\d)|Secs?\.|SECS?\.|Sections?|SECTIONS?|"
                    r"Sec(?=\s+\d)|SEC(?=\s+\d)|Art\.|Rule|Ord\.)?\s*")
NUMBER = re.compile(r"([0-9]{1,6}[A-Za-z]{0,3}(?:[.\-:][0-9]{1,6}[A-Za-z]{0,3})*)(?=$|[\s.:,;)\]*|]|[A-Z][a-z])")
SEP = re.compile(r"[.\-:]")
YEARS = re.compile(r"(?:18|19|20)\d\d-(?:(?:18|19|20)\d\d|\d\d)$")      # a span of years, not a section number


def split_heading(heading):
    """('13-312', 'HEDGE FENCES.') for '§ 13-312 HEDGE FENCES.'; (None, heading) when it has no number."""
    h = LATEX_S.sub("§", heading)
    h = re.sub("[\u2013\u2014\u2011\u2212]", "-", h).strip()
    m = NUMBER.match(h, PREFIX.match(h).end())
    return (m.group(1).rstrip(":"), h[m.end():]) if m and not YEARS.match(m.group(1)) else (None, h)


def natural(key):
    m = re.match(r"(\d+)(.*)", key)
    return (int(m.group(1)), m.group(2).lower()) if m else (10 ** 9, key)


def sentence_case(s, keep=()):
    """'HEDGE FENCES; HEIGHT' -> 'Hedge fences; height'. Text that isn't all capitals is left alone."""
    letters = re.sub(r"[^A-Za-z]", "", s)
    if len(letters) < 4 or sum(c.isupper() for c in letters) < 0.8 * len(letters):
        return s
    dotted = re.compile(r"\b(?:[A-Z]\.){2,}")          # K.S.A., U.S.
    out = "".join(p if dotted.fullmatch(p) else p.lower() for p in re.split(r"(\b(?:[A-Z]\.){2,})", s))
    for word in keep:
        out = re.sub(rf"\b{re.escape(word.lower())}\b", word, out)
    return re.sub(r"^(\W*)([a-z])", lambda m: m.group(1) + m.group(2).upper(), out)


def title_of(heading, keep=()):
    num, rest = split_heading(heading)
    t = re.sub(r"\s+", " ", rest).strip(" .:;,-*#|")
    t = sentence_case(t, keep)
    return num or "", (t[:140].rstrip() + "…" if len(t) > 140 else t) or ("" if num else "(no heading)")


SAY_LITTLE = re.compile(r"(?:(?:short )?title|definitions?|purpose|intent|scope|applicability|application|authority|general(?: provisions)?|"
                        r"penalt(?:y|ies)|violations?|severability|repealed?|reserved|enforcement|same|created|established|"
                        r"establishment|findings|exceptions?|exemptions|administration|powers(?: and duties)?|duties|membership|meetings|"
                        r"(?:article|chapter|part|division|section|title) [\w:.-]+)\b[^a-z]*(?:reserved\W*)?$", re.I)


def some_titles(titles, most=4, width=44):
    """'Hedge fences; Sidewalk repair; Tree trimming': a few of a chapter's own section titles, spread over it. It
    stands in for what a chapter is about until someone writes that."""
    short, long = {}, {}
    for t in titles:
        t = re.sub(r"\s*(?:--|\u2014)\s*", ": ", re.split(r"\[|(?<=[A-Za-z)])[.;](?=\s|$)", t)[0]).strip(" .:;,-")
        if re.search(r"[A-Za-z]{3}", t) and not SAY_LITTLE.match(t) and t != "(no heading)":
            t = sentence_case(t)
            (short if len(t) <= width else long).setdefault(t.lower(), textwrap.shorten(t, width, placeholder="…"))
    pool = list(short.values()) if len(short) > 1 else [*short.values(), *long.values()]
    step = max(1, len(pool) / most)
    return "; ".join(pool[int(i * step)] for i in range(min(most, len(pool))))


def slug(name, limit=48):
    s = re.sub(r"[^a-z0-9]+", "-", name.lower().replace("'", "").replace("\u2019", "")).strip("-")
    return s if len(s) <= limit else s[:limit].rsplit("-", 1)[0]


# ---------- chapters: which sections belong together, and where a long chapter is cut ----------

def chapter_groups(rows):
    """(unit, [(key, [row index])]) from the numbers in the headings. unit is 'Title' for codes numbered
    title.chapter.section, else 'Chapter'. key is the first number ('13'), 'b1' where a second numbering
    starts over in the same code (a county code followed by its zoning regulations), or 'front' for what
    comes before the first numbered section. Sections without a number stay in the chapter they sit in."""
    tokens = [split_heading(r["heading"])[0] for r in rows]
    shapes = collections.Counter(tuple(SEP.findall(t)) for t in tokens if t and SEP.search(t))
    if not shapes:
        return "Chapter", [(FRONT, list(range(len(rows))))] if rows else []
    shape = shapes.most_common(1)[0][0]
    keys = []
    for t in tokens:
        seps = SEP.findall(t) if t else []
        keys.append((SEP.split(t)[0].lstrip("0") or "0") if seps and seps[0] == shape[0] else None)
    # one misread number between two sections that agree is an OCR slip
    known = [i for i, k in enumerate(keys) if k]
    for _ in range(2):
        for a, b, c in zip(known, known[1:], known[2:]):
            if keys[a] == keys[c] != keys[b]:
                keys[b] = keys[a]
    groups = []
    for i, k in enumerate(keys):
        if groups and (k is None or groups[-1][0] == k):
            groups[-1][1].append(i)
        else:
            groups.append([k or FRONT, [i]])
    # a few stray numbers inside one chapter (15, 334, 210, 15): put them back into it. A short chapter 2
    # between two chapters 1 is not stray: there the numbering went on, then started over.
    i = 0
    while i < len(groups):
        for j in range(min(len(groups) - 1, i + 4), i + 1, -1):
            goes_on = 0 < natural(groups[i + 1][0])[0] - natural(groups[i][0])[0] <= 2
            if groups[j][0] == groups[i][0] and not goes_on and sum(len(g[1]) for g in groups[i + 1:j]) <= 5:
                groups[i][1] = [x for g in groups[i:j + 1] for x in g[1]]
                del groups[i + 1:j + 1]
                break
        else:
            i += 1
    # numbers before chapter 1 that aren't chapters are front matter: ordinance years, and a few sections
    # numbered 2 or 3 (an adopting ordinance) when the real chapter 2 comes later
    while len(groups) > 1:
        at = 1 if groups[0][0] == FRONT else 0
        if at + 1 >= len(groups) or len(groups[at][1]) > 5:
            break
        key, after = groups[at][0], [g[0] for g in groups[at + 1:]]
        if not (re.fullmatch(r"(18|19|20)\d\d", key) or (key in after and natural(after[0]) < natural(key))):
            break
        if at:
            groups[0][1] += groups.pop(1)[1]
        else:
            groups[0][0] = FRONT
    out, used, series = [], set(), 0
    for k, ix in groups:
        if k in used:
            used, series = set(), series + 1
        used.add(k)
        out.append((restart_prefix(series) + k, ix))
    return ("Title" if len(shape) >= 2 else "Chapter"), out


def restart_prefix(series):
    """'' for the first numbering in a code, 'b' for the second ... 'z', then 'za', 'zb': New York City's starts over 60 times."""
    letters = ""
    while series > 25:
        letters, series = letters + "z", series - 26
    return letters + chr(ord("a") + series) if series or letters else ""


def restarts(prefix):
    """The other way: 1 for '', 2 for 'b', 27 for 'za'."""
    return 26 * (len(prefix) - 1) + ord(prefix[-1]) - ord("a") + 1 if prefix else 1


def subgroup(number):
    """The level under the chapter: the chapter in 10.48.010, the article (hundreds) in 13-312."""
    comps = SEP.split(number or "")
    if len(comps) >= 3:
        return comps[1]
    m = re.match(r"\d+", comps[1]) if len(comps) == 2 else None
    return int(m.group(0)) // 100 if m else None


def cut(rows, ix):
    """Split one chapter's rows into files of at most MAX_FILE, about equal, at a new article or
    chapter where one starts in the last third of a file, else between two sections."""
    cost = [len(rows[i]["body"].encode()) + len(rows[i]["heading"].encode()) + ROW_BYTES for i in ix]
    out, start = [], 0
    while start < len(ix):
        left = sum(cost[start:])
        if left <= MAX_FILE:
            out.append(ix[start:])
            break
        aim = left / -(-left // MAX_FILE)
        size, best = cost[start], None
        end = start + 1
        while end < len(ix) and size + cost[end] <= MAX_FILE:
            sub = subgroup(rows[ix[end]]["number"])
            fresh = sub is not None and sub != subgroup(rows[ix[end - 1]]["number"])
            score = (not (fresh and size >= MAX_FILE * 2 / 3), abs(size - aim))
            if best is None or score < best[0]:
                best = (score, end)
            size += cost[end]
            end += 1
        stop = end if best is None or end == len(ix) else best[1]
        out.append(ix[start:stop])
        start = stop
    return out


def base_file(key, unit_width):
    if key == FRONT:
        return "0" * unit_width + "-front-matter"
    m = re.match(r"([a-z]*)(\d+)(.*)", key)
    return f"{m.group(1)}{m.group(2).zfill(unit_width)}{m.group(3).lower()}"


def plan_chapters(rows, old):
    """(unit, chapters): one entry per chapter file, keeping what guide.json already says about each."""
    unit, groups = chapter_groups(rows)
    covered = [n for c in old for n in range(c["first"], c["last"] + 1)] if old else []
    have = {r["n"] for r in rows}
    fits = bool(old) and len(covered) == len(set(covered)) and have <= set(covered)
    entries = []
    if fits:      # the files are settled: keep their edges
        for c in old:
            entries.append((c, [i for i, r in enumerate(rows) if c["first"] <= r["n"] <= c["last"]]))
        entries = [(c, ix) for c, ix in entries if ix]
    else:
        known = {(c["key"], c.get("part")): c for c in old}
        for key, ix in groups:
            pieces = cut(rows, ix)
            for n, piece in enumerate(pieces, 1):
                part = n if len(pieces) > 1 else None
                was = known.get((key, part)) or known.get((key, None)) or known.get((key, 1)) or {}
                c = {"key": key, "name": was.get("name", ""), "about": was.get("about", "") if (key, part) in known else "",
                     "file": was.get("file", "") if (key, part) in known else ""}
                if part:
                    c.update(part=part, parts=len(pieces))
                entries.append((c, piece))
    digits = sorted(len(re.sub(r"\D", "", k)) for k, _ in groups if k != FRONT) or [2]
    width = max(2, digits[len(digits) // 2])
    out, taken = [], set()
    for c, ix in entries:
        c = dict(c)
        tail = f"-{c['part']}" if c.get("part") else ""
        plain = base_file(c["key"], width) + tail + ".md"
        if not c.get("file") or c["file"] == plain:
            named = base_file(c["key"], width) + (f"-{slug(c['name'])}" if slug(c.get("name") or "") and c["key"] != FRONT else "") + tail
            c["file"] = named + ".md"
        if c["file"] in taken:
            c["file"] = c["file"][:-3] + f"-s{rows[ix[0]]['n']}.md"
        taken.add(c["file"])
        c.update(first=rows[ix[0]]["n"], last=rows[ix[-1]]["n"], sections=len(ix), label=label(c, unit))
        order = ("key", "file", "label", "name", "about", "part", "parts", "first", "last", "sections")
        out.append(({k: c[k] for k in order if k in c} | {k: v for k, v in c.items() if k not in order}, ix))
    return unit, out


def has_words(chapters, topics):
    """Whether anyone has written a guide to this code yet (names, descriptions or topics)."""
    return bool(topics) or any(c.get("name") or c.get("about") for c in chapters)


def gap_note(blank, total):
    """What a page says when a good part of its sections have no summary."""
    return (f"{blank:,} of the {total:,} sections here have no summary or topic yet, so a topic can be missing some of its sections. "
            "Look through the chapters too.")


def label(c, unit):
    """'Chapter 13. Streets and sidewalks (part 1 of 2)'."""
    if c["key"] == FRONT:
        s = c.get("name") or "Front matter"
    else:
        m = re.match(r"([a-z]*)(.*)", c["key"])
        n = restarts(m.group(1))
        again = {1: "", 2: " (second numbering)", 3: " (third numbering)"}.get(n, f" (numbering {n})")
        s = f"{unit} {m.group(2)}{again}" + (f". {c['name']}" if c.get("name") else "")
    return s + (f" (part {c['part']} of {c['parts']})" if c.get("part") else "")


# ---------- reading and writing a code folder ----------

def read_table(path):
    with open(path, encoding="utf-8", newline="") as f:
        rows = csv.reader(f, delimiter="\t")
        head = next(rows, [])
        return [dict(zip(head, r)) for r in rows if r]


def read_code(folder):
    """Every section of a code folder, in order: id, n, heading, body, kind, and its labels if it has any.
    Fails if the files and the section list don't name the same sections."""
    blocks = collections.OrderedDict()
    for name in sorted(os.listdir(folder)):
        if name.endswith(".md") and name not in ("README.md", "LICENSE.md"):
            with open(os.path.join(folder, name), encoding="utf-8", newline="") as f:
                got = P.section_blocks(f.read())
            twice = blocks.keys() & got.keys()
            if twice:
                raise ValueError(f"{folder}: {min(twice)} is in two files")
            blocks.update(got)
    listing = next((os.path.join(folder, n) for n in ("sections.tsv", "toc.tsv") if os.path.exists(os.path.join(folder, n))), None)
    if not listing:
        raise ValueError(f"{folder}: no sections.tsv or toc.tsv")
    info = {r.get("id") or r.get("section"): r for r in read_table(listing)}
    if info.keys() != blocks.keys():
        odd = sorted(info.keys() ^ blocks.keys())
        raise ValueError(f"{folder}: {len(odd)} sections are only in {os.path.basename(listing)} or only in the text ({odd[0]})")
    out = []
    for sid, (heading, body) in blocks.items():
        r = info[sid]
        out.append({"id": sid, "n": int(sid.rsplit("/", 1)[1]), "heading": heading, "body": body,
                    "kind": r.get("kind", r.get("function", "")), "words": int(r["words"]),
                    **{k: r.get(k, "") for k in LABELS}})
    out.sort(key=lambda r: r["n"])
    return out


def write_sections(rows):
    """sections.tsv as text, from rows that have every field in FIELDS."""
    f = io.StringIO()
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(FIELDS)
    for r in rows:
        w.writerow([re.sub(r"\s+", " ", str(r[k])).strip() for k in FIELDS])
    return f.getvalue()


def label_key(heading, body):
    """What a section's labels hang on when LOCUS is refreshed: its title and text, not its number."""
    return re.sub(r"\s+", " ", split_heading(heading)[1]).strip().lower() + "\n" + body


def md(s):
    """Text for a table cell or a link: nothing in it reads as Markdown."""
    return re.sub(r"([\\`*_\[\]<>|])", r"\\\1", re.sub(r"\s+", " ", str(s)))


def closer(body):
    """What closes a code fence or comment the section's own text leaves open, or ''. OCR text does that
    now and then, and it would hide every section after it."""
    fence = None
    for line in body.split("\n"):
        m = re.match(r" {0,3}(`{3,}|~{3,})(.*)$", line)
        if not m:
            continue
        if fence is None:
            fence = m.group(1)
        elif m.group(1)[0] == fence[0] and len(m.group(1)) >= len(fence) and not m.group(2).strip():
            fence = None
    if fence:
        return fence
    return "-->" if body.rfind("<!--") > body.rfind("-->") else ""


def block(r):
    end = closer(r["body"])
    return (f"{P.LOCAL_MARK}{r['id']} -->\n<a name=\"{r['n']}\"></a>\n\n## {r['heading']}\n\n"
            f"<sub>[{r['id']}](#{r['n']})</sub>\n\n{r['body']}\n" + (f"{P.END_MARK}\n{end}\n" if end else ""))


class Repo:
    """The registry lists the pages need: places, codes and topics."""

    def __init__(self, root=paths.ROOT):
        self.root = root
        self.places = {r["id"]: r for r in paths._tsv(os.path.join(root, paths.PLACES_TSV))}
        self.codes = {code: dict(r, code=code) for code, r in paths.codes(root).items()}
        self.names = {k: v["name"] for k, v in P.load_places(root).items()}
        self.index = P.load_index(root)
        with open(os.path.join(root, TOPICS_JSON), encoding="utf-8") as f:
            self.topics = json.load(f)
        self.guides = {}    # code -> its topic counts, for the codes this run has laid out

    def chain(self, pid):
        """The places that contain pid, nation first, then pid itself."""
        out = []
        while pid and pid in self.places:
            out.append(pid)
            pid = self.places[pid]["parent"]
        return out[::-1]

    def name(self, pid):
        return self.names.get(pid) or self.places[pid]["name"]

    def crumbs(self, here, pid):
        return [f"[{md(self.name(a))}]({rel(here, self.places[a]['folder'] + '/README.md')})" for a in self.chain(pid)]

    def has_topic(self, code, topic):
        """Whether a county's or state's code has a page on this topic."""
        if code not in self.guides:
            g = read_guide(os.path.join(self.root, guide_path(self.codes[code])))
            self.guides[code] = g.get(code, {}).get("topics", {})
        return topic in self.guides[code]

    def law_link(self, ref):
        """(repo path, name) of a section, or of a chapter or part folder of a full code."""
        e = self.index.get(ref)
        if e:
            return e["path"], f"{e['citation']}, {e['title']}"
        folder = paths.code_dir(ref, self.root)
        if not folder:
            return None, None
        parts = ref.split("/")
        unit = parts[-1].replace("part-", "part ").replace("ch", "chapter ")
        name = {"usc": f"{parts[2]} U.S.C. {unit}", "cfr": f"{parts[2]} C.F.R. {unit}"}.get(parts[1], ref)
        return f"{folder}/README.md", name


def rel(src_folder, target):
    return os.path.relpath(target, src_folder or ".").replace(os.sep, "/")


# ---------- the pages ----------

def what(r):
    """A section's line in a table: its number and title, linked, and what it says."""
    name = " ".join(x for x in (f"§ {r['number']}" if r["number"] else "", r["title"]) if x)
    return name, r["summary"] or ""


def sections(n):
    return f"{n:,} section{'' if n == 1 else 's'}"


def table(rows, link):
    out = ["| Section | What it says |", "| --- | --- |"]
    for r in rows:
        name, says = what(r)
        out.append(f"| [{md(name)}]({link(r)}) | {md(says)} |")
    return out


def chapter_page(repo, code, c, rows, source):
    here = code["folder"]
    lines = ["---", f"code: {code['code']}", f"place: {code['place']}", f"chapter: {json.dumps(c['label'], ensure_ascii=False)}",
             f"sections: \"{c['first']}-{c['last']}\"", f"source: {source}", LICENSE_NOTE, "---", "",
             f"# {md(c['label'])}", "", " › ".join(repo.crumbs(here, code["place"]) + ["[All chapters](README.md)", f"**{md(c['label'])}**"]), ""]
    if c.get("about"):
        lines += [md(c["about"]), ""]
    lines += [f"{sections(len(rows))}. The law starts [below the list](#{rows[0]['n']}): OCR text as LOCUS collected it, so check the "
              "official code before relying on a section.", "", "## In this chapter", "",
              "AI-written guide, not the law. Open a section for its exact words.", ""]
    lines += table(rows, lambda r: f"#{r['n']}")
    return "\n".join(lines) + "\n\n" + "\n".join(block(r) for r in rows)


def topic_page(repo, code, t, rows, chapters):
    here = f"{code['folder']}/topics"
    pid = code["place"]
    name = repo.name(pid)
    lines = [f"# {md(t['name'])}: {md(name)}", "",
             " › ".join(repo.crumbs(here, pid) + ["[All chapters](../README.md)", f"**{md(t['name'])}**"]), "",
             f"{sections(len(rows))} about {t['covers']}. AI-written guide, not the law: open a section for its exact words. "
             "If a rule isn't here, it may still exist: under another topic, in a rule book the town adopts by reference, or in "
             "county, state or federal law.", "", f"## {md(name)}", ""]
    by_file = collections.defaultdict(list)
    for r in rows:
        by_file[r["file"]].append(r)
    for c in chapters:
        if by_file.get(c["file"]):
            lines += [f"### [{md(c['label'])}](../{c['file']})", ""]
            lines += table(by_file[c["file"]], lambda r: f"../{r['file']}#{r['n']}") + [""]
    lines += ["## Above this town" if repo.places.get(pid, {}).get("level") != "county" else "## Above this county", ""]
    for a in repo.chain(pid)[:-1][::-1]:
        level = repo.places[a]["level"]
        own = sorted(k for k, v in repo.codes.items() if v["place"] == a)
        if level == "national":
            links = [(repo.law_link(x["id"]), x["note"]) for x in t.get("above", [])]
            links = [f"[{md(n)}]({rel(here, p)}): {note}" for (p, n), note in links if p]
            home = f"[all federal law]({rel(here, repo.places[a]['folder'] + '/README.md')})"
            lines.append(f"- **{md(repo.name(a))}:** " + ("; ".join(links) + f"; {home}" if links else
                         f"no pointer on this topic yet; see {home}"))
        elif not own:
            lines.append(f"- **{md(repo.name(a))}:** " + ("the state's statutes aren't in this repo yet" if level == "state"
                         else "none in this repo"))
        else:
            links = []
            for k in own:
                folder = repo.codes[k]["folder"]
                page = f"{folder}/topics/{t['slug']}.md" if repo.has_topic(k, t["slug"]) else f"{folder}/README.md"
                links.append(f"[{md(repo.codes[k]['name'])}]({rel(here, page)})")
            lines.append(f"- **{md(repo.name(a))}:** " + "; ".join(links))
    state = next((a for a in repo.chain(pid) if repo.places[a]["level"] == "state"), None)
    if state:       # tools/build_places.py writes this page
        page = paths.state_topic_page(repo.places[state]["folder"], t["slug"])
        lines += ["", f"The same topic in other places: [{md(t['name'])} across {md(repo.name(state))}]({rel(here, page)})."]
    return "\n".join(lines) + "\n"


def code_page(repo, code, unit, chapters, rows, counts, old, tsv_bytes, blank=0):
    """The code folder's README: its chapters, its topics, how to search it, and today's provenance lines."""
    here = code["folder"]
    written = has_words(chapters, counts)
    head, _, rest = old.partition("\n---\n")
    head = re.sub(r"(?m)^(?:parts|files): .*$", f"files: {len(chapters)}", head)
    facts = [re.sub(r" in [\d,]+ (?:part file\(s\)|chapter files)", f" in {len(chapters):,} chapter files", x)
             for x in rest.split("\n") if x.startswith("- **")]
    pid = code["place"]
    lines = [head, "---", "", f"# {md(repo.name(pid))}: code of ordinances", "", " › ".join(repo.crumbs(here, pid) + ["**All chapters**"]), "",
             "Chapter names, topics and summaries are an AI-written guide, not the law. Open a section for its exact words." if written
             else "What's in a chapter is shown by a few of its own section titles. Summaries and topics aren't written yet.", "",
             *([gap_note(blank, len(rows)), ""] if blank else []),
             "## Chapters", "", f"| {unit} | What's in it | Sections |", "| --- | --- | ---: |"]
    lines += [f"| [{md(c['label'])}]({c['file']}) | {md(c.get('about') or c.get('titles', ''))} | {c['sections']:,} |" for c in chapters]
    if counts:
        lines += ["", "## Topics", ""]
        lines.append(" · ".join(f"[{md(t['name'])}](topics/{t['slug']}.md) ({counts[t['slug']]:,})" for t in repo.topics if t["slug"] in counts))
    lines += ["", "## Search", ""]
    if tsv_bytes <= TABLE_VIEW:
        lines.append("- On GitHub: open [sections.tsv](sections.tsv) and type a word in the box above the table. It covers every "
                     "section's title" + (", summary, topics and everyday words." if written else "."))
    else:
        lines.append(f"- On GitHub: start from a {'topic' if counts else 'chapter'} above. "
                     "([sections.tsv](sections.tsv) lists every section, but it is too big for GitHub to show as a table.)")
    lines += [f"- With an agent: `python3 tools/find.py {pid} <words>`, then `python3 tools/law.py <section id>` for the exact text.",
              f"- Section ids are `{code['code']}/<n>` and don't change when a chapter or topic is renamed.", "",
              "## Where this text comes from", ""]
    lines += [x for x in facts if not x.startswith("- **Layout:**")]
    lines.append("- **Layout:** we split the text into chapter files and added the lists, anchors and id lines. Chapter numbers come from the "
                 "section numbers; each section's text is unchanged.")
    return "\n".join(lines) + "\n"


def with_cites(answers, rows, code):
    """Quick answers, each with the sections it rests on spelled out, so a homepage can link them
    without the code folder checked out."""
    by_n = {r["n"]: r for r in rows}
    out = []
    for a in answers:
        lost = [n for n in a.get("sections", []) if n not in by_n]
        if lost or not a.get("sections"):
            raise ValueError(f"{code}: the answer to {a.get('q')!r} needs sections that exist"
                             + (f"; there is no {code}/{lost[0]}" if lost else ""))
        cites = [{"n": n, "name": f"§ {by_n[n]['number']}" if by_n[n]["number"] else textwrap.shorten(by_n[n]["title"], 48, placeholder="…"),
                  "file": by_n[n]["file"]}
                 for n in a["sections"]]
        out.append(dict(a, cites=cites))
    return out


def guide_path(code):
    return os.path.dirname(code["folder"]) + "/" + GUIDE


def read_guide(path):
    if not os.path.exists(path):
        return {}
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def lay_out(repo, code, labels=None, guides=None):
    """{repo path: text} for one code: every file of its folder except LICENSE.md, plus its place's guide.json.
    labels (from label_key) fill sections that have none: what a refresh carries over. Raises if any
    section's heading or text would differ from what was read."""
    folder = os.path.join(repo.root, code["folder"])
    rows = read_code(folder)
    place = repo.name(code["place"])
    keep = [place.split(",")[0]]
    keep += [repo.name(a).split(",")[0] for a in repo.chain(code["place"])[1:-1]]
    known = {t["slug"] for t in repo.topics}
    for r in rows:
        r["number"], r["title"] = title_of(r["heading"], [w for w in keep if w])
        if labels and not r["summary"]:
            r.update(labels.get(label_key(r["heading"], r["body"]), {}))
        odd = [t for t in r["topics"].split(";") if t and t not in known]
        if odd:
            raise ValueError(f"{r['id']}: topic {odd[0]!r} is not in {TOPICS_JSON}")
    gpath = guide_path(code)
    guides = read_guide(os.path.join(repo.root, gpath)) if guides is None else guides
    mine = guides.get(code["code"], {})
    unit, plan = plan_chapters(rows, mine.get("chapters", []))
    for c, ix in plan:
        c.pop("titles", None)
        if not c.get("about"):
            c["titles"] = some_titles(rows[i]["title"] for i in ix)
    chapters = [c for c, _ in plan]
    for c, ix in plan:
        for i in ix:
            rows[i]["file"] = c["file"]
    tally = collections.Counter(t for r in rows for t in r["topics"].split(";") if t)
    counts = {t["slug"]: tally[t["slug"]] for t in repo.topics if tally[t["slug"]]}
    repo.guides[code["code"]] = counts
    blank = sum(not r["summary"] for r in rows)
    if not counts or blank <= GAP * len(rows):
        blank = 0

    source = next(line[8:] for name in sorted(os.listdir(folder)) if name.endswith(".md") and name not in ("README.md", "LICENSE.md")
                  for line in P.read(os.path.join(folder, name)).split("\n")[:12] if line.startswith("source: "))
    out = {}
    for c, ix in plan:
        out[f"{code['folder']}/{c['file']}"] = chapter_page(repo, code, c, [rows[i] for i in ix], source)
    tsv = write_sections(rows)
    out[f"{code['folder']}/sections.tsv"] = tsv
    for t in repo.topics:
        if t["slug"] in counts:
            on = [r for r in rows if t["slug"] in r["topics"].split(";")]
            out[f"{code['folder']}/topics/{t['slug']}.md"] = topic_page(repo, code, t, on, chapters)
    out[f"{code['folder']}/README.md"] = code_page(repo, code, unit, chapters, rows, counts,
                                                   P.read(os.path.join(folder, "README.md")), len(tsv.encode()), blank)
    entry = {"about": ABOUT, "model": mine.get("model", ""), "written": mine.get("written", ""), "sections": len(rows),
             "filter": len(tsv.encode()) <= TABLE_VIEW, "unit": unit,
             "chapters": chapters, "answers": with_cites(mine.get("answers", []), rows, code["code"]),
             "silent": mine.get("silent", []), "missing": mine.get("missing", []), "topics": counts}
    if blank:
        entry["blank"] = blank
    guides = dict(guides, **{code["code"]: dict({k: v for k, v in mine.items() if k not in entry and k != "blank"}, **entry)})
    out[gpath] = json.dumps(guides, ensure_ascii=False, indent=1) + "\n"

    back = {}
    for c in chapters:
        back.update(P.section_blocks(out[f"{code['folder']}/{c['file']}"]))
    if back != {r["id"]: (r["heading"], r["body"]) for r in rows}:
        bad = next((r["id"] for r in rows if back.get(r["id"]) != (r["heading"], r["body"])), "an extra section")
        raise ValueError(f"{code['code']}: the text of {bad} would change; nothing written")
    return out


def stale_files(root, folder, out):
    """Files in a code folder the layout doesn't write: old part files, toc.tsv, renamed chapters, topics with nothing in them."""
    gone = []
    for d, _, files in os.walk(os.path.join(root, folder)):
        for name in files:
            p = os.path.relpath(os.path.join(d, name), root).replace(os.sep, "/")
            if p not in out and p != f"{folder}/LICENSE.md":
                gone.append(p)
    return sorted(gone)


def apply(root, folder, out):
    """Write the pages, then delete what they replace. Returns (written, deleted)."""
    wrote = 0
    for p, text in out.items():
        full = os.path.join(root, p)
        if os.path.exists(full):
            with open(full, encoding="utf-8", newline="") as f:
                if f.read() == text:
                    continue
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w", encoding="utf-8", newline="") as f:
            f.write(text)
        wrote += 1
    gone = stale_files(root, folder, out)
    for p in gone:
        os.remove(os.path.join(root, p))
    return wrote, len(gone)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("place", nargs="*", help="place ids, such as us-ks-humboldt")
    ap.add_argument("--state", help="every LOCUS code in a state, by its two letters")
    ap.add_argument("--check", action="store_true", help="write nothing; fail if a page is out of date")
    ap.add_argument("--root", default=paths.ROOT)
    args = ap.parse_args()
    if not args.place and not args.state:
        ap.error("name a place id, or --state")
    root = os.path.abspath(args.root)
    repo = Repo(root)
    prefix = f"us-{args.state.lower()}-" if args.state else None
    todo = [c for c in repo.codes.values() if c["source"] == "locus"
            and (c["place"] in args.place or (prefix and c["place"].startswith(prefix)))]
    unknown = set(args.place) - {c["place"] for c in todo}
    if unknown or not todo:
        sys.exit(f"no LOCUS code for {', '.join(sorted(unknown)) or args.state} (data/registry/codes.tsv lists them)")
    todo.sort(key=lambda c: (len(repo.chain(c["place"])), c["place"]))   # a county before its towns, which link to it
    stale = []
    for c in todo:
        if not P.ensure_local(root, c["folder"]):
            sys.exit(f"{c['folder']} is not checked out (python3 tools/get.py {c['place']})")
        try:
            out = lay_out(repo, c)
        except ValueError as e:
            sys.exit(str(e))
        if args.check:
            for p, text in out.items():
                full = os.path.join(root, p)
                if not os.path.exists(full) or open(full, encoding="utf-8", newline="").read() != text:
                    stale.append(p)
            stale += stale_files(root, c["folder"], out)
        else:
            wrote, gone = apply(root, c["folder"], out)
            files = sum(1 for p in out if p.startswith(c["folder"] + "/") and "/topics/" not in p) - 2
            print(f"{c['place']}: {files} chapter files; wrote {wrote}, deleted {gone}")
    if stale:
        sys.exit(f"{len(stale)} files are out of date (first: {stale[0]}); run python3 tools/codebook.py")
    if args.check:
        print(f"All pages of {len(todo)} codes are up to date.")


if __name__ == "__main__":
    main()
