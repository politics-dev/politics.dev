#!/usr/bin/env python3
"""Write a homepage (README.md) for every place: the nation, each state, county and town.

  python3 tools/build_places.py            # writes united-states/**/README.md (place folders only) and state topic pages
  python3 tools/build_places.py --check    # fails if any homepage is out of date

A homepage says what the place is, links up to the places that contain it and down to the places in
it, lists its own laws and the laws above it, its proposals (best first, from proposals/
leaderboard.json), and the one-line prompt to help. A place whose code tools/codebook.py
has laid out opens with that code's guide (<place>/laws/guide.json): quick answers, topics, chapters.
A state or county page lists every place in it that has laws, and a state with guides gets one page per
topic, <state>/topics/<topic>.md, linking each town's page on it. Generated from data/registry/,
data/locus/index.json, each code's toc.tsv, the guides and the proposals; never edit one by hand. The nightly
job reruns it so the proposals stay current. Only place folders get a README here: a code folder's
README (united-states/.../laws/<code>/README.md) belongs to the script that writes that code.
"""
import argparse
import collections
import json
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import codebook  # noqa: E402
import paths  # noqa: E402
import pdlib as P  # noqa: E402

REPO_URL = "https://github.com/politics-dev/politics.dev"
KIND = {"national": "Nation", "state": "State", "county": "County", "local": "Town"}
LOCUS_KIND = {"city": "City", "town": "Town", "township": "Township", "village": "Village", "borough": "Borough",
              "city-county": "City and county", "consolidated": "City and county", "county": "County"}


NO_GUIDE_NOTE = ("What's in a chapter is shown by a few of its own section titles. Quick answers, topics and summaries aren't "
                 "written for this place yet.")
OCR_NOTE = ("**This is a copy, not the official code.** It was read by computer (OCR) from a PDF for [LOCUS]({locus}), so words can be "
            "misread and newer changes can be missing. {when} Check the place's own code before you rely on it.")
PARTIAL = {"us-nj-cherry-hill": "**Only the zoning ordinance and its amendments are here,** not the township's whole code."}
GUIDE_NOTE = ("The answers, topics and chapter names here are an AI-written guide, not the law, and can be wrong. "
              "State law can also override a town's rule. Open a section for its exact words.")


def md(s):
    return str(s).replace("|", "\\|").replace("[", "\\[").replace("]", "\\]")


def state_notes(root):
    """Each state's official site, and what our copy of its statutes lacks (data/ingest/corpora.json). New Jersey and D.C.
    come from their official sites and are checked every week."""
    path = os.path.join(root, "data", "ingest", "corpora.json")
    if not os.path.exists(path):
        return {}
    with open(path, encoding="utf-8") as f:
        states = json.load(f)["states"]
    return {f"us-{st}": (s["home"], " ".join(x for x in (s.get("notice"), s.get("asks")) if x)) for st, s in states.items()}


def how_current(as_of):
    """A sentence on how current a LOCUS copy is, from its as_of line: the first clause of what the code says of itself."""
    said = re.match(r"The code's own text says: (.*)", as_of or "", re.S)
    if not said:
        return "It was collected before June 2026."
    clause = re.split(r"(?<!No)(?<!Ord)\. |;|, and |, as codified|, of the |, except", said.group(1).strip())[0].rstrip(".")
    return f"This copy is {md(clause[0].lower() + clause[1:])}."


def rel(src_folder, target):
    """A link from a file in src_folder to target (both repo-relative)."""
    return os.path.relpath(target, src_folder or ".").replace(os.sep, "/")


def short_prompt(root):
    with open(os.path.join(root, "README.md"), encoding="utf-8") as f:
        m = re.search(r"## Contribute with your agent.*?```\n(.*?)\n```", f.read(), re.S)
    return m.group(1).strip() if m else f"Read {REPO_URL} and help me improve our laws."


def tracked_files(root):
    """Every file git tracks, so a partial (sparse) clone writes the same pages as a full one."""
    try:
        out = subprocess.run(["git", "-C", root, "ls-files", "-z", "--", "united-states"],
                             capture_output=True, check=True).stdout
        return set(out.decode().split("\0")) - {""}
    except (OSError, subprocess.CalledProcessError):   # not a git checkout: look at the disk
        return {os.path.relpath(os.path.join(d, f), root).replace(os.sep, "/")
                for d, _, fs in os.walk(os.path.join(root, "united-states")) for f in fs}


def count_toc(root, folder):
    """(sections, words) for a full code: every toc.tsv under its folder."""
    n = w = 0
    for dirpath, dirnames, files in os.walk(os.path.join(root, folder)):
        dirnames.sort()
        if "toc.tsv" in files:
            for e in P.read_toc(os.path.join(dirpath, "toc.tsv")):
                n += 1
                w += e["words"]
    return n, w


def loaded_size(root, folder):
    """(sections, words) of a code data/ingest/state_code.py wrote, from its README: a sparse clone has no other list."""
    path = os.path.join(root, folder, "README.md")
    fm = P.split_front_matter(P.read(path))[0] if os.path.exists(path) else None
    return (int(fm["sections"]), int(fm["words"])) if fm and fm.get("titles_loaded") else None


def load_guides(root, codes):
    """{code id: guide} for the codes tools/codebook.py has laid out. guide.json sits beside the code folder,
    not in it, so a sparse clone has it."""
    out = {}
    for folder in sorted({os.path.dirname(c["folder"]) for c in codes.values() if c.get("source") == "locus"}):
        path = os.path.join(root, folder, "guide.json")
        if os.path.exists(path):
            with open(path, encoding="utf-8") as f:
                out.update({code: g for code, g in json.load(f).items() if code in codes})
    return out


ANSWERS_SHOWN = 12          # quick answers a homepage shows before "More answers"


def guide_lines(here, code, g, topics, questions, title=""):
    """The part of a homepage that helps someone find a rule: quick answers, topics, chapters, gaps."""
    folder = rel(here, code["folder"])
    unit = g.get("unit", "Chapter").lower()
    count = len({c["key"] for c in g["chapters"]} - {"front"})
    tail = f" ({title})" if title else ""
    find = f"[Search every section]({folder}/sections.tsv) by typing a word in the box above the table, or ask an agent to run " \
        if g.get("filter") else f"To search every section, start from a {'topic' if g.get('topics') else 'chapter'}, or ask an agent to run "
    note = GUIDE_NOTE if g.get("topics") or any(c.get("name") or c.get("about") for c in g["chapters"]) else NO_GUIDE_NOTE
    lines = [f"{g['sections']:,} sections of law in {count:,} {unit}s. {find}`python3 tools/find.py {code['place']} <words>`.", "", note]
    if g.get("blank"):
        lines += ["", codebook.gap_note(g["blank"], g["sections"])]
    if g.get("answers"):
        said = [f"- **{md(a['q'])}** {md(re.sub(r'([ap][.]m[.])[.]', r'\1', a['a']))} ({cited(a, folder)})" for a in g["answers"]]
        lines += ["", f"## Quick answers{tail}", "", *said[:ANSWERS_SHOWN]]
        if said[ANSWERS_SHOWN:]:
            lines += ["", f"<details><summary>More answers ({len(said) - ANSWERS_SHOWN})</summary>", "", *said[ANSWERS_SHOWN:], "", "</details>"]
        silent = [q["name"] for q in questions if q["key"] in g.get("silent", [])]
        if silent:
            lines += ["", f"We found no section on these here, which doesn't mean there's no rule: {md('; '.join(silent))}."]
    if g.get("topics"):
        lines += ["", f"## Laws by topic{tail}", "", "| Topic | Sections | What it covers |", "| --- | ---: | --- |"]
        lines += [f"| [{md(t['name'])}]({folder}/topics/{t['slug']}.md) | {g['topics'][t['slug']]:,} | {md(t['covers'])} |"
                  for t in topics if t["slug"] in g["topics"]]
    lines += ["", f"## Laws by {unit}{tail}", "", f"| {unit.capitalize()} | What's in it | Sections |", "| --- | --- | ---: |"]
    lines += [f"| [{md(c['label'])}]({folder}/{c['file']}) | {md(c.get('about') or c.get('titles', ''))} | {c['sections']:,} |" for c in g["chapters"]]
    if g.get("missing"):
        lines += ["", f"## Not in this copy{tail}", ""] + [f"- {md(x)}" for x in g["missing"]]
    return lines


def cited(answer, folder):
    """The sections a quick answer rests on, as links."""
    return ", ".join(f"[{md(c['name'])}]({os.path.normpath(folder + '/' + c['file'])}#{c['n']})" for c in answer["cites"])


def topic_across(name, topic, towns, back, answers):
    """A state's page on one topic: how every town answers the common questions on it (answers: question, rows),
    then every place with sections on that topic, by name."""
    lines = [f"# {md(topic['name'])} across {md(name)}", "", back, "",
             f"{len(towns):,} {'places in this repo have' if len(towns) != 1 else 'place in this repo has'} sections about {topic['covers']}. Compare how each one handles it, or find an idea "
             "worth adapting. Topics and answers are an AI-written guide, not the law, and a place that isn't listed can still have a rule."]
    for q, rows in answers:
        lines += ["", f"## {md(q['q'])}", "", "| Place | Answer | Law |", "| --- | --- | --- |"]
        lines += [f"| {md(n)} | {md(a)} | {law} |" for n, a, law in rows]
    lines += ["", *(["## All sections on this topic", ""] if answers else []), "| Place | Sections |", "| --- | ---: |"]
    lines += [f"| [{md(n)}]({link}) | {count:,} |" for n, link, count in towns]
    return "\n".join(lines) + "\n"


def build(root):
    """{path: text} for every place homepage, and every state's topic pages."""
    places_tsv = {r["id"]: r for r in paths._tsv(os.path.join(root, paths.PLACES_TSV))}
    tracked = tracked_files(root)
    names = P.load_places(root)
    codes = paths.codes(root)
    index = P.load_index(root)
    locus = {}
    lp = os.path.join(root, "data", "locus", "index.json")
    if os.path.exists(lp):
        with open(lp, encoding="utf-8") as f:
            locus = {e["id"]: e for e in json.load(f)}
    board = {}
    bp = os.path.join(root, "proposals", "leaderboard.json")
    if os.path.exists(bp):
        with open(bp, encoding="utf-8") as f:
            board = json.load(f).get("proposals", {})
    proposals = P.load_proposals(root)
    prompt = short_prompt(root)
    guides = load_guides(root, codes)
    lacks = state_notes(root)
    topics, questions = [], []
    if guides:
        with open(os.path.join(root, "data", "topics.json"), encoding="utf-8") as f:
            topics = json.load(f)
        with open(os.path.join(root, "data", "questions.json"), encoding="utf-8") as f:
            questions = json.load(f)

    children = collections.defaultdict(list)
    for pid, r in places_tsv.items():
        if r["parent"]:
            children[r["parent"]].append(pid)

    # Size of each code: LOCUS from its index, featured-only codes from index.json, full codes from their toc.tsv.
    featured = collections.Counter()
    featured_words = collections.Counter()
    for e in index.values():
        featured[e["code"]] += 1
        featured_words[e["code"]] += e["words"]
    size = {}
    for code, c in codes.items():
        if c.get("source") == "locus":
            e = locus.get(c["place"], {})
            size[code] = (e.get("sections", 0), e.get("words", 0))
        else:
            n, w = loaded_size(root, c["folder"]) or count_toc(root, c["folder"])
            size[code] = (n, w) if n else (featured[code], featured_words[code])
    by_place = collections.defaultdict(list)
    for code, c in codes.items():
        by_place[c["place"]].append(code)

    def name(pid):
        return names.get(pid, {}).get("name") or places_tsv[pid]["name"]

    def with_laws(pid):
        """Every place inside pid that has laws of its own, by name."""
        out, todo = [], list(children.get(pid, []))
        while todo:
            k = todo.pop()
            todo += children.get(k, [])
            if by_place.get(k):
                out.append(k)
        return sorted(out, key=lambda k: (name(k), k))

    def kind(pid):
        r = places_tsv[pid]
        if pid in locus and locus[pid].get("type") in LOCUS_KIND:
            return LOCUS_KIND[locus[pid]["type"]]
        return KIND.get(r["level"], "Place")

    def chain(pid):
        out = []
        while pid:
            out.append(pid)
            pid = places_tsv[pid]["parent"]
        return out[::-1]

    states_with_proposals = {a for p in proposals for a in chain(proposals[p]["fm"].get("place", ""))
                             if a in places_tsv and places_tsv[a]["level"] == "state"}

    def code_line(here, code, sized=True):
        """A code's line on a homepage. The laws above a place leave out their size: a weekly refresh of federal
        or state law would otherwise rewrite every homepage under it."""
        c = codes[code]
        n, w = size[code]
        folder = c["folder"]
        target = f"{folder}/README.md" if f"{folder}/README.md" in tracked else folder
        note = " (OCR copy from [LOCUS](" + rel(here, "data/locus/README.md") + "), CC BY-NC 4.0)" if c.get("source") == "locus" else ""
        count = "" if not sized else f": {n:,} sections, {w:,} words" if n else ": sections listed in its folder"
        return f"- [{md(c['name'])}]({rel(here, target)}){count}{note}"

    out = {}
    for pid, r in places_tsv.items():
        here = r["folder"]
        lines = ["<!-- Generated by tools/build_places.py from the files in this repo. Don't edit by hand. -->", f"# {md(name(pid))}", ""]
        crumbs = [f"[{md(name(a))}]({rel(here, places_tsv[a]['folder'] + '/README.md')})" for a in chain(pid)[:-1]]
        lines.append(" › ".join(crumbs + [f"**{md(name(pid))}**"]) if crumbs else f"**{md(name(pid))}**")
        lines += ["", "Federal district." if pid == "us-dc" else f"{kind(pid)}.", ""]

        own = sorted(by_place.get(pid, []))
        if any(codes[c].get("source") == "locus" for c in own):
            lines += [OCR_NOTE.format(locus=rel(here, "data/locus/README.md"), when=how_current(locus.get(pid, {}).get("as_of"))), ""]
        if pid in PARTIAL:
            lines += [PARTIAL[pid], ""]
        guided = [c for c in own if c in guides]
        for code in guided:
            lines += guide_lines(here, codes[code], guides[code], topics, questions, codes[code]["name"] if len(guided) > 1 else "") + [""]
        if r["level"] == "state" and own:      # a state's own law comes before the long list of its towns
            lines += [f"## {'D.C.' if pid == 'us-dc' else 'State'} law", "", *(code_line(here, code) for code in own)]
            if f"{here}/laws/README.md" in tracked:
                lines.append("- [laws/README.md](laws/README.md) picks out the acts that matter most, by topic")
            if pid in lacks:
                with open(os.path.join(root, codes[f"{pid}/statutes"]["folder"], "README.md"), encoding="utf-8") as f:
                    as_of = (P.split_front_matter(f.read())[0] or {}).get("as_of", "")
                home, note = lacks[pid]
                lines += ["", f"**This is a copy, not the [official text]({home}).** {as_of}. {note}".rstrip()]
            else:
                lines += ["", "**This is a copy, not the official text.** It is checked against the official site every week."]
            lines.append("")
        inside = with_laws(pid) if r["level"] in ("state", "county") else []
        if inside:
            county = r["level"] == "state"
            lines += [f"## {'Towns and counties' if county else 'Towns'} with laws here ({len(inside):,})", "",
                      "| Place | County | Sections |" if county else "| Place | Sections |", "| --- | --- | ---: |" if county else "| --- | ---: |"]
            for k in inside:
                up = places_tsv[k]["parent"]
                where = "county law" if places_tsv[k]["level"] == "county" else "city and county" if kind(k) == "City and county" else ""
                if places_tsv.get(up, {}).get("level") == "county":
                    where = f"[{md(name(up).split(', ')[0])}]({rel(here, places_tsv[up]['folder'] + '/README.md')})"
                n = sum(size[c][0] for c in by_place[k])
                lines.append(f"| [{md(name(k))}]({rel(here, places_tsv[k]['folder'] + '/README.md')}) | " + (f"{where} | " if county else "") + f"{n:,} |")
            lines.append("")
        if r["level"] == "state":
            across = {t["slug"]: [(k, sum(guides[c]["topics"].get(t["slug"], 0) for c in by_place[k] if c in guides)) for k in inside]
                      for t in topics}
            across = {s: [(k, n) for k, n in ks if n] for s, ks in across.items()}
            if any(across.values()):
                lines += [f"## Compare a topic across {md(name(pid))}", "", " · ".join(
                    f"[{md(t['name'])}]({rel(here, paths.state_topic_page(here, t['slug']))})" for t in topics if across[t["slug"]]), ""]
            for t in topics:
                if across[t["slug"]]:
                    page = paths.state_topic_page(here, t["slug"])
                    at = os.path.dirname(page)
                    towns, answers = [], []
                    for q in (q for q in questions if q["topic"] == t["slug"]):
                        rows = [(name(k), a["a"], cited(a, rel(at, codes[c]["folder"]))) for k in inside for c in sorted(by_place[k])
                                for a in guides.get(c, {}).get("answers", []) if a.get("key") == q["key"]]
                        if rows:
                            answers.append((q, rows))
                    for k, n in across[t["slug"]]:
                        code = next(c for c in sorted(by_place[k]) if t["slug"] in guides.get(c, {}).get("topics", {}))
                        towns.append((name(k), rel(at, f"{codes[code]['folder']}/topics/{t['slug']}.md"), n))
                    back = " › ".join([f"[{md(name(a))}]({rel(at, places_tsv[a]['folder'] + '/README.md')})" for a in chain(pid)] + [f"**{md(t['name'])}**"])
                    out[page] = topic_across(name(pid), t, towns, back, answers)
        if not (own and r["level"] == "state"):
            lines += ["## Laws here" if not guided else "## Where this law comes from", ""]
        if own and r["level"] == "state":
            pass
        elif own:
            lines += [code_line(here, code) for code in own]
            if f"{here}/laws/README.md" in tracked:
                lines.append(f"- [laws/README.md](laws/README.md) picks out the acts that matter most, by topic")
        elif r["level"] == "state":
            lines.append(f"{md(name(pid))}'s own statutes aren't in this repo yet. Know a good public source for them? Say so in a GitHub issue.")
        else:
            lines.append("None in this repo yet. Know where this place publishes its code? Say so in a GitHub issue.")
        above = [a for a in chain(pid)[:-1][::-1] if by_place.get(a)]
        if above:
            lines += ([] if lines[-1] == "" else [""]) + ["## Laws above this place", ""]
            for a in above:
                lines.append(f"**{md(name(a))}**")
                lines += [code_line(here, code, sized=False) for code in sorted(by_place[a])]
                lines.append("")
        if r["level"] == "national":      # the way in to every other page, so it comes before the proposals
            kids = sorted(children.get(pid, []), key=name)
            lines += ["", "## States and D.C.", ""]
            for k in kids:
                n = len(with_laws(k))
                lines.append(f"- [{md(name(k))}]({rel(here, places_tsv[k]['folder'] + '/README.md')})"
                             + (f" · {n:,} town{'s and counties' if n > 1 else ''} with laws" if n else ""))
        mine = sorted((p for p in proposals if proposals[p]["fm"].get("place") == pid),
                      key=lambda p: (-(board.get(p, {}).get("score") or -10**9), p))
        lines += ["", "## Proposals", ""]
        if mine:
            for p in mine:
                b = board.get(p, {})
                st = b.get("status") or proposals[p]["fm"].get("status", "Proposed")
                score = f", {b['score']:+d} points vs the current law" if "score" in b else ", no votes yet"
                title = md(proposals[p]["fm"].get("title", p))
                lines.append(f"- [{title}]({rel(here, proposals[p]['path'])}): {st}{score}")
        else:
            lines.append("None yet. Be the first: see Take part below.")
        state = next((a for a in chain(pid) if places_tsv[a]["level"] == "state"), None)
        if state in states_with_proposals:   # tools/nightly.py writes a state's page once it has a proposal
            page = places_tsv[state]["folder"].rsplit("/", 1)[1]
            lines.append(f"\nEvery proposal in {md(name(state))}: [proposals/{page}.md]({rel(here, f'proposals/{page}.md')}).")
        lines.append(f"The whole board: [proposals/README.md]({rel(here, 'proposals/README.md')}).")

        kids = sorted(children.get(pid, []), key=lambda k: (places_tsv[k]["level"] != "county", name(k)))
        if inside:       # the ones with laws are in the table near the top; fold the rest away
            kids = [k for k in kids if not by_place.get(k)]
            if kids:
                counties = [k for k in kids if places_tsv[k]["level"] == "county"]
                what = "counties" if len(counties) == len(kids) else "towns" if not counties else "counties and towns"
                lines += ["", f"## Other places in {md(name(pid).split(', ')[0])}", "", "<details>",
                          f"<summary>{len(kids):,} {what} with no code of their own here</summary>", ""]
                for k in kids:
                    n = len(with_laws(k))
                    mark = f" · {n:,} town{'s' if n > 1 else ''} with laws" if n else ""
                    lines.append(f"- [{md(name(k))}]({rel(here, places_tsv[k]['folder'] + '/README.md')}){mark}")
                lines += ["", "</details>"]
        elif kids and r["level"] != "national":
            label = {"state": "Counties and towns", "county": "Towns"}.get(r["level"], "Places")
            covered = sum(1 for k in kids if by_place.get(k) or any(by_place.get(g) for g in children.get(k, [])))
            lines += ["", f"## {label} ({len(kids):,}, {covered:,} with laws here)", ""]
            for k in kids:
                mark = " · laws" if by_place.get(k) else ""
                lines.append(f"- [{md(name(k))}]({rel(here, places_tsv[k]['folder'] + '/README.md')}){mark}")

        p_text = prompt.replace("help me improve our laws", f"help me improve the laws of {name(pid)}") \
            if r["level"] != "national" else prompt
        lines += ["", "## Take part", "", "Paste this into a coding agent that can use GitHub as you "
                  f"([how it works]({rel(here, 'README.md')})):", "", "```", p_text, "```", "",
                  f"Get just this place's files: `python3 tools/get.py {pid}`."]
        out[f"{here}/README.md"] = re.sub(r"\n{3,}", "\n\n", "\n".join(lines)).rstrip() + "\n"
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default=paths.ROOT)
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    root = os.path.abspath(args.root)
    pages = build(root)
    stale = []
    gone = [p for p in sorted(tracked_files(root)) if re.fullmatch(r"united-states/states/[^/]+/topics/[^/]+\.md", p)
            and p not in pages and os.path.exists(os.path.join(root, p))]     # a topic no town has any more
    for relp in gone:
        stale.append(relp)
        if not args.check:
            os.remove(os.path.join(root, relp))
    for relp, text in sorted(pages.items()):
        full = os.path.join(root, relp)
        old = open(full, encoding="utf-8").read() if os.path.exists(full) else None
        if old != text:
            stale.append(relp)
            if not args.check:
                os.makedirs(os.path.dirname(full), exist_ok=True)
                with open(full, "w", encoding="utf-8") as f:
                    f.write(text)
    if args.check:
        if stale:
            sys.exit(f"{len(stale)} pages are out of date (first: {stale[0]}); run python3 tools/build_places.py")
        print(f"All {len(pages):,} homepages and state topic pages are up to date.")
    else:
        print(f"Wrote {len(stale):,} of {len(pages):,} homepages and state topic pages.")


if __name__ == "__main__":
    main()
