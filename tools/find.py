#!/usr/bin/env python3
"""Find the sections of a place's laws that match everyday words, in one town or across a whole state.

    python3 tools/find.py "Humboldt, KS" chickens
    python3 tools/find.py us-ks-humboldt fence height        # a place id works too
    python3 tools/find.py "Humboldt, KS" chickens --up       # also search its county, state and the nation
    python3 tools/find.py Kansas eviction notice             # a state's own statutes
    python3 tools/find.py Kansas eviction notice --text      # every word of them, not only the titles
    python3 tools/find.py Kansas chickens --inside           # and every town and county in it, one line each
    python3 tools/find.py us service animal                  # the nation: titles of the U.S. Code and rules

It searches every code the place has: titles, everyday words, summaries and topics where the code has a
sections.tsv, then the full text; titles only for the nation, the states and D.C., whose codes are big
(--text reads a state's or D.C.'s whole). Across a state it reads quick answers and section lists, not the full text. It also looks for the
words laws use for everyday ones (data/everyday-words.json): "airbnb" finds "short-term rental". It fetches what
your sparse clone left out. Then tools/law.py prints a section's exact text. Quick answers and summaries are an
AI-written guide, not the law. Needs only Python 3 and git.
"""
import argparse
import csv
import glob
import json
import math
import os
import re
import shutil
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paths  # noqa: E402
import pdlib as P  # noqa: E402

SHOW = 15
LISTS = ("sections.tsv", "toc.tsv")      # a LOCUS code's list of sections, with summaries or without
STOP = set("a an and any are as at be by can do does for from have how i if in is it may me my near of on or our the "
           "there to we what when where who with you your".split())
WEIGHT = {"title": 6.0, "also": 5.0, "summary": 3.0, "topics": 1.5, "text": 1.0}
TYPES = re.compile(r"\s(?:charter township|city and borough|township|village|borough|town|city|municipality|plantation)$")


# ---------- the place ----------

def plain(s):
    return re.sub(r"[^a-z0-9]+", " ", s.lower().replace("'", "").replace("\u2019", "")).strip()


def find_places(root, asked):
    """Every place that a name or id can mean: [(id, name)], one entry when it is clear."""
    names = {pid: p["name"] for pid, p in P.load_places(root).items()}
    if asked.lower() in names:
        return [(asked.lower(), names[asked.lower()])]
    states = {r["state"]: r["name"] for r in paths._tsv(os.path.join(root, paths.PLACES_TSV)) if r["level"] == "state"}
    want = plain(asked)
    if want in ("us", "usa", "united states", "america", "federal", "nation"):
        return [("us", names["us"])]
    if want in ("d c", "washington dc", "washington d c"):
        return [("us-dc", names["us-dc"])]
    for pid, name in names.items():             # a state's name means the state: "New York, NY" is the city
        if ", " not in name and want == plain(name):
            return [(pid, name)]
    exact, loose = [], []
    for pid, name in names.items():
        town, comma, st = name.partition(", ")
        full = states.get(st.lower(), st)
        if not comma:
            forms = {plain(name), pid[3:]}          # a state: its name or its two letters
        else:
            forms = {plain(town), plain(f"{town} {st}"), plain(f"{town} {full}")}
        if want in forms:
            exact.append((pid, name))
        elif comma and want in {plain(f"{TYPES.sub('', town.lower())} {x}") for x in ("", st, full)}:
            loose.append((pid, name))
    return sorted(exact or loose, key=lambda x: x[1])


def split_place(root, place, words):
    """(place, words, what the place can mean) for a name typed without quotes: New York eviction notice."""
    found = find_places(root, place)
    longer = [(n, find_places(root, " ".join([place, *words[:n]]))) for n in range(1, min(4, len(words)))]
    longer = sorted((x for x in longer if x[1]), key=lambda x: len(x[1]) > 1)
    if not longer:
        return place, words, found
    n, others = longer[0]
    if not found or len(found) > len(others) or others[0][0] == "us-dc":
        return " ".join([place, *words[:n]]), words[n:], others
    if len(found) == 1:
        names, ids = (" or ".join(x[k] for x in others[:3]) for k in (1, 0))
        print(f"Searching {found[0][1]}. For {names}, ask with {ids} instead.\n")
    return place, words, found


# ---------- words ----------

def stem(w):
    """Fold plurals: 'chickens' -> 'chicken', 'nuisances' -> 'nuisance', 'parties' -> 'party'."""
    if len(w) > 4 and w.endswith("ies"):
        return w[:-3] + "y"
    if len(w) > 4 and re.search(r"(?:ss|sh|ch|x)es$", w):
        return w[:-2]
    if len(w) > 3 and w.endswith("s") and not w.endswith(("ss", "us", "is")):
        return w[:-1]
    return w


def tokens(s):
    return [stem(w) for w in re.findall(r"[a-z0-9]+(?:'[a-z]+)?", s.lower().replace("\u2019", "'"))]


def near(word, others):
    """1 when a word is among others, less when one starts with the other ('burn', 'burning')."""
    if word in others:
        return 1.0
    if len(word) >= 4 and any(o.startswith(word) for o in others):
        return 0.6
    if len(word) >= 6 and any(len(o) >= 4 and word.startswith(o) and word[len(o):] in ("ing", "ed", "er") for o in others):
        return 0.4
    return 0.0


def text_pattern(word):
    """A word in running text, singular or plural, or as the start of a longer one from four letters up."""
    base = re.escape(word[:-1] if word.endswith("y") and len(word) > 4 else word)
    ending = r"(?:y|ies)\b" if word.endswith("y") and len(word) > 4 else (r"\w*" if len(word) >= 4 else r"s?\b")
    return re.compile(rf"\b{base}{ending}", re.I)


class Word(str):
    """A word of a search that has other words in the law: law holds them, each a tuple of stems."""
    law = ()


def everyday(root):
    """{words people say: [the law's words]}, as tuples of stems, from data/everyday-words.json."""
    path = os.path.join(root, "data", "everyday-words.json")
    if not os.path.exists(path):
        return {}
    with open(path, encoding="utf-8") as f:
        entries = json.load(f)["words"]

    def stems(phrase):
        return tuple(w for w in tokens(phrase.replace("-", " ")) if w not in STOP)
    out = {}
    for e in entries:
        for said in e["say"]:
            out.setdefault(stems(said), []).extend(stems(w) for w in e["law"])
    return out


def with_law_words(query, root):
    """The query's words. Each word of an everyday phrase (the longest one that fits) carries the law's words for it."""
    known = everyday(root)
    longest = max(map(len, known), default=0)
    out, i = [], 0
    while i < len(query):
        n = next((n for n in range(min(longest, len(query) - i), 0, -1) if tuple(query[i:i + n]) in known), 0)
        for w in query[i:i + max(n, 1)]:
            word = Word(w)
            word.law = tuple(known[tuple(query[i:i + n])]) if n else ()
            out.append(word)
        i += max(n, 1)
    return out


def law_words(word):
    return getattr(word, "law", ())


def phrase_pattern(way):
    """The words of a phrase, next to each other in running text."""
    return re.compile(r"[\s-]+".join(text_pattern(w).pattern for w in way), re.I)


# ---------- the sections of a code ----------

def local_rows(root, code):
    """Sections of a LOCUS code: labels from sections.tsv if it has one, headings from toc.tsv, and the text."""
    folder = os.path.join(root, code["folder"])
    if not P.ensure_local(root, code["folder"]):
        return None
    chapters = os.path.exists(os.path.join(folder, "sections.tsv"))
    text = {}
    for path in sorted(glob.glob(os.path.join(folder, "*.md"))):
        if os.path.basename(path) not in ("README.md", "LICENSE.md"):
            text.update(P.section_blocks(P.read(path)))
    rows = []
    with open(os.path.join(folder, "sections.tsv" if chapters else "toc.tsv"), encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            if chapters:
                title = " ".join(x for x in (f"§ {r['number']}" if r["number"] else "", r["title"]) if x)
                rows.append({"id": r["id"], "title": title, "summary": r["summary"], "also": r["also"], "topics": r["topics"],
                             "link": f"{code['folder']}/{r['file']}#{r['id'].rsplit('/', 1)[1]}", "text": text.get(r["id"], ("", ""))[1]})
            else:
                rows.append({"id": r["section"], "title": r["heading"], "link": f"{code['folder']}/{r['part']}",
                             "text": text.get(r["section"], ("", ""))[1]})
    return rows


def official_rows(root, code, index, words=False):
    """Sections of any other code: titles from its toc.tsv files, or from index.json and the files if it has none.
    With words, the full text of every section too: the whole code is fetched."""
    folder = os.path.join(root, code["folder"])
    if code["code"].endswith("/statutes"):
        P.ensure_tocs(root, code["folder"])
    tocs = sorted(glob.glob(os.path.join(folder, "toc.tsv")) + glob.glob(os.path.join(folder, "*", "toc.tsv")))
    if words:
        folders = [os.path.relpath(os.path.dirname(t), root).replace(os.sep, "/") for t in tocs]
        words = not P.ensure_folders(root, folders or [code["folder"]])
    rows = []
    for toc in tocs:
        here = os.path.relpath(os.path.dirname(toc), root).replace(os.sep, "/")
        text = {}
        for e in P.read_toc(toc):
            link = f"{here}/{e['path']}"
            if words and link not in text:
                page = P.read(os.path.join(root, link))
                text[link] = P.section_blocks(page) if e.get("anchor") else {e["id"]: ("", P.split_front_matter(page)[1])}
            rows.append({"id": e["id"], "title": f"{e['citation']} {e['title']}", "topics": e["article"] or "",
                         "link": link + (f"#{e['id'].rsplit('/', 1)[1]}" if e.get("anchor") else ""),
                         "text": text[link].get(e["id"], ("", ""))[1] if words else ""})
    if tocs:
        return rows
    for e in index.values():
        if e["code"] == code["code"]:
            path = os.path.join(root, e["path"])
            text = P.split_front_matter(P.read(path))[1] if os.path.exists(path) else ""
            rows.append({"id": e["id"], "title": f"{e['citation']} {e['title']}", "link": e["path"], "text": text})
    return rows


LAW_WORDS = 0.3      # what a hit on the law's first word for it counts for, next to the word that was asked; later ones a bit less


def rank(rows, query, total=None):
    """Sections that match, best first, as (score, row). A row that has every word beats one that has some,
    and a rare word counts for more than a common one. A word that isn't in a row can match by the law's
    words for it (with_law_words), for less. total is how many sections rows was picked from, if it was."""
    own = {q: text_pattern(q) for q in query}
    law = {way: phrase_pattern(way) for q in query for way in law_words(q)}
    found = []
    seen = dict.fromkeys(query, 0)
    for r in rows:
        fields = {k: set(tokens(r.get(k, "").replace("-", " "))) for k in ("title", "also", "summary", "topics")}

        def points_for(way, pattern):
            p = sum(WEIGHT[k] * min(near(w, f) for w in way) for k, f in fields.items() if f)
            times = len(pattern.findall(r["text"])) if r.get("text") else 0
            return p + (WEIGHT["text"] * min(times, 5) ** 0.5 if times else 0)
        by_law = {way: points_for(way, pattern) for way, pattern in law.items()}
        points = {}
        for q in query:
            p = max(points_for((q,), own[q]), max((LAW_WORDS * 0.9 ** n * by_law[way] for n, way in enumerate(law_words(q))), default=0))
            if p:
                points[q] = p
                seen[q] += 1
        if points:
            found.append((points, r))
            r["matched"] = len(points)
    rare = {q: 1 + math.log(max(1, total or len(rows)) / n) if n else 0 for q, n in seen.items()}
    out = [(sum(p * rare[q] for q, p in points.items()) * (len(points) / len(query)) ** 2, r) for points, r in found]
    return sorted(out, key=lambda x: -x[0])


def excerpt(row, query):
    """The first place a word turns up in the text, for a section with no summary."""
    for pattern in [text_pattern(q) for q in query] + [phrase_pattern(way) for q in query for way in law_words(q)]:
        m = pattern.search(row.get("text") or "")
        if m:
            a, b = max(0, m.start() - 70), m.end() + 90
            s = re.sub(r"\s+", " ", row["text"][a:b]).strip()
            return ("…" if a else "") + s + ("…" if b < len(row["text"]) else "")
    return ""


# ---------- the answer ----------

def has(word, words):
    """Whether a set of stems has a word, or one of the law's words for it."""
    return any(all(near(w, words) == 1 for w in way) for way in ((word,), *law_words(word)))


def quick_answers(root, codes, query):
    """A place's quick answers (guide.json, tools/codebook.py) that share a word with the query, closest first."""
    found = []
    for code in codes:
        path = os.path.join(root, os.path.dirname(code["folder"]), "guide.json")
        if code["source"] != "locus" or not os.path.exists(path):
            continue
        with open(path, encoding="utf-8") as f:
            guide = json.load(f).get(code["code"], {})
        for a in guide.get("answers", []):
            asked, said = set(tokens(a["q"].replace("-", " "))), set(tokens(a["a"].replace("-", " ")))
            score = sum(1.0 if has(q, asked) else 0.5 if has(q, said) else 0 for q in query)
            if score >= len(query) / 2:
                found.append((score, a, code["code"]))
    return sorted(found, key=lambda x: -x[0])[:2]



def show(root, pid, name, codes, index, query, words, limit, text=False):
    """Print one place's hits. Returns how many there are."""
    hits, total = [], 0
    titles = pid != "us" and not text and any(c["source"] != "locus" and c["code"].endswith(("/statutes", "/code")) for c in codes)
    for code in codes:
        rows = local_rows(root, code) if code["source"] == "locus" else official_rows(root, code, index, text and pid != "us")
        if rows is None:
            print(f"{code['folder']} is not checked out (python3 tools/get.py {pid})", file=sys.stderr)
            continue
        total += len(rows)
        hits += rank(rows, query)
    hits.sort(key=lambda x: -x[0])
    print(f"{name} ({pid}): {len(hits):,} of {total:,} sections match \"{words}\"" + (", best first" if len(hits) > 1 else ""))
    for n, (_, r) in enumerate(hits[:limit], 1):
        print(f"\n{n}. {r['id']}  {r['title'][:150]}")
        says = r.get("summary") or excerpt(r, query)
        if says:
            print(f"   {says}")
        print(f"   {r['link']}")
    if len(hits) > limit:
        print(f"\n{len(hits) - limit:,} more: add a word, or --all")
    if titles:
        print("\nThis searched titles only. Not there? Add --text to search every word of the law too (slower: it downloads the whole code once).")
    return len(hits)


# ---------- a whole state or county ----------

def section_lists(root, codes):
    """{code id: its sections.tsv or toc.tsv}. What a sparse clone left out is written, in one download, to
    .git/pd-lists/ and not to the checkout, so a place's folder is never there with only its list in it."""
    out, missing = {}, []
    for c in codes:
        here = [os.path.join(root, c["folder"], n) for n in LISTS if os.path.exists(os.path.join(root, c["folder"], n))]
        if here:
            out[c["code"]] = here[0]
        else:
            missing.append(c)
    if not missing:
        return out

    def git(*args, **kw):
        return subprocess.run(["git", "-C", root, *args], capture_output=True, text=True, check=True, **kw).stdout
    try:
        head = git("rev-parse", "HEAD").strip()
        store = os.path.join(root, git("rev-parse", "--git-dir").strip(), "pd-lists")
        cache = os.path.join(store, head)
        tracked = git("ls-tree", "-r", "--name-only", "HEAD", "--", *(c["folder"] for c in missing)).split("\n")
        wanted = {}
        for name in LISTS[::-1]:
            wanted.update((os.path.dirname(f), f) for f in tracked if os.path.basename(f) == name)
        new = [f for f in wanted.values() if not os.path.exists(os.path.join(cache, f))]
        if new:
            for old in os.listdir(store) if os.path.isdir(store) else []:
                if old != head:
                    shutil.rmtree(os.path.join(store, old), ignore_errors=True)
            os.makedirs(cache, exist_ok=True)
            print(f"fetching {len(new)} section lists", file=sys.stderr)
            P.prefetch(root, new)
            git(f"--work-tree={cache}", "-c", "core.sparseCheckout=false", "checkout", "HEAD", "--pathspec-from-file=-",
                input="\n".join(new) + "\n", env=dict(os.environ, GIT_INDEX_FILE=os.path.join(cache, "index")))
        out.update((c["code"], os.path.join(cache, wanted[c["folder"]])) for c in missing if c["folder"] in wanted)
    except (OSError, subprocess.SubprocessError) as e:
        print(f"could not fetch {len(missing)} section lists: {e}", file=sys.stderr)
    return out


def full_answer(root, code, query):
    """The first of a place's quick answers that has every word of the query, or None."""
    for score, a, _ in quick_answers(root, [code], query):
        words = set(tokens(f"{a['q']} {a['a']}".replace("-", " ")))
        if all(has(q, words) for q in query):
            return a
    return None


def show_inside(root, name, codes, places, query, words, limit):
    """Print the best hit of each place inside a state or county, best first, from its quick answers and section list."""
    lists = section_lists(root, codes)
    starts = {re.sub(r"(?:ing|ed|er)$", "", w)[:4] for q in query for way in ((q,), *law_words(q)) for w in way}
    rows, total, bare = [], 0, 0
    for c in codes:
        if c["code"] not in lists:
            continue
        labelled = os.path.basename(lists[c["code"]]) == "sections.tsv"
        bare += not labelled
        with open(lists[c["code"]], encoding="utf-8", newline="") as f:
            for r in csv.DictReader(f, delimiter="\t"):
                total += 1
                line = " ".join(v or "" for v in r.values()).lower()
                if not any(x in line for x in starts):
                    continue
                if labelled:
                    title = " ".join(x for x in (f"§ {r['number']}" if r["number"] else "", r["title"]) if x)
                    rows.append({"id": r["id"], "title": title, "summary": r["summary"], "also": r["also"], "topics": r["topics"], "in": c})
                else:
                    rows.append({"id": r["section"], "title": r["heading"], "in": c})
    best = {}
    for _, r in rank(rows, query, total):
        best.setdefault(r["in"]["code"], r)
    answers = {c["code"]: a for c in codes for a in [full_answer(root, c, query)] if a}
    every = [r for r in best.values() if r["matched"] == len(set(query)) or r["in"]["code"] in answers]
    hits = every or list(best.values())
    print(f"{name}: {len(every):,} of {len(lists):,} places inside it match \"{words}\"" + (", best first" if len(every) > 1 else "")
          + ("" if every or not hits else "; these have some of the words"))
    for n, r in enumerate(hits[:limit], 1):
        c = r["in"]
        a = answers.get(c["code"])
        ids = ", ".join(f"{c['code']}/{x}" for x in a["sections"]) if a else r["id"]
        print(f"\n{n}. {places[c['place']]['name']}  {ids}" + ("" if a else f"  {r['title'][:110]}"))
        says = f"{a['q']} {a['a']}" if a else r.get("summary")
        if says:
            print(f"   {says}")
    if len(hits) > limit:
        print(f"\n{len(hits) - limit:,} more places: --all")
    if bare:
        print(f"\n{bare:,} of these places have no summaries yet, so only their section titles were searched: "
              "ask about one place by name to search its full text.")


def topic_pages(root, codes, query):
    """Links to a place's topic pages whose name or scope has one of the words."""
    path = os.path.join(root, "data", "topics.json")
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as f:
        topics = json.load(f)
    out = []
    for t in topics:
        scope = set(tokens(f"{t['name']} {t['covers']}"))
        for code in codes:
            page = f"{code['folder']}/topics/{t['slug']}.md"
            if any(has(q, scope) for q in query) and os.path.exists(os.path.join(root, page)):
                out.append(f"{t['name']}: {page}")
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("place", help="a place's name (\"Humboldt, KS\") or id (us-ks-humboldt)")
    ap.add_argument("words", nargs="+", help="everyday words, such as: chickens, or: fence height")
    ap.add_argument("--up", action="store_true", help="also search the places above it: county, state, nation")
    ap.add_argument("--inside", action="store_true", help="also search every town and county inside a state or county")
    ap.add_argument("--text", action="store_true", help="for a state or D.C.: search the full text, not only the titles")
    ap.add_argument("--all", action="store_true", help=f"every match, not the best {SHOW}")
    ap.add_argument("--root", default=paths.ROOT)
    args = ap.parse_intermixed_args(argv)
    root = os.path.abspath(args.root)
    args.place, args.words, found = split_place(root, args.place, args.words)
    if len(found) != 1:
        if not found:
            town = plain(args.place.partition(",")[0])
            close = sorted(p["name"] for p in P.load_places(root).values() if town and f" {town} " in f" {plain(p['name'])} ")[:8]
            print(f"no place called {args.place!r} in this repo" + (f"; did you mean {'; '.join(close)}?" if close else "")
                  + " (data/registry/places.tsv lists every place)", file=sys.stderr)
        else:
            print(f"{args.place!r} could be any of these; ask again with the state or the id:", file=sys.stderr)
            print("\n".join(f"  {name}  {pid}" for pid, name in found), file=sys.stderr)
        return 2
    pid, name = found[0]
    words = " ".join(args.words)
    query = list(dict.fromkeys(w for w in tokens(words) if w not in STOP)) or list(dict.fromkeys(tokens(words)))
    if not query:
        print("give at least one word to look for", file=sys.stderr)
        return 2
    query = with_law_words(query, root)

    index = P.load_index(root)
    places = P.load_places(root)
    by_place = {}
    for code, r in paths.codes(root).items():
        by_place.setdefault(r["place"], []).append(dict(r, code=code))
    limit = 10 ** 9 if args.all else SHOW
    own = by_place.get(pid, [])
    if own:
        for _, a, code in quick_answers(root, own, query):
            print(f"Quick answer: {a['q']} {a['a']} ({', '.join(f'{code}/{n}' for n in a['sections'])})")
        show(root, pid, name, own, index, query, words, limit, args.text)
        pages = topic_pages(root, own, query)
        if pages:
            print("\nTopic pages: " + "; ".join(pages))
    else:
        print(f"{name} ({pid}): none of its own laws are in this repo yet")
    inside = [c for cs in by_place.values() for c in cs if c["source"] == "locus" and pid in P.ancestors(places, c["place"])[1:]]
    if inside and pid != "us" and (args.inside or not own):
        print()
        show_inside(root, name, sorted(inside, key=lambda c: c["folder"]), places, query, words, limit)
    elif inside and pid != "us":
        print(f"\n{len(inside):,} places inside it have laws here too: add --inside to search them")

    above = [a for a in P.ancestors(places, pid)[1:]]
    if above and args.up:
        for a in above:
            if by_place.get(a):
                print()
                show(root, a, places[a]["name"], by_place[a], index, query, words, limit)
    if above:
        print("\nAbove it:")
        for a in above:
            has = "; ".join(c["name"] for c in by_place.get(a, []))
            print(f"  {places[a]['name']}: " + (f"{has} (python3 tools/find.py {a} {words})" if has else "none of its own laws in this repo yet"))
    print("\nExact text: python3 tools/law.py <id>. Quick answers and one-line summaries are an AI-written guide, not the law.")
    print("No hit doesn't mean there is no rule: try other words, and remember that towns adopt rule books by reference, "
          "that this copy can miss pages, and that county, state and federal law apply too.")
    return 0


if __name__ == "__main__":
    try:
        code = main()
        sys.stdout.flush()
    except BrokenPipeError:      # the reader stopped early: find.py ... | head
        os.dup2(os.open(os.devnull, os.O_WRONLY), sys.stdout.fileno())
        code = 0
    sys.exit(code)
