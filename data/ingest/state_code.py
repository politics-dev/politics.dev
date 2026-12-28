#!/usr/bin/env python3
"""Load a state's statutes and constitution from its official source: the part every state shares.

Every state but New Jersey is loaded from an open collection today, by data/ingest/corpora.py, which writes the same
files with the code here. To load a state from its official site instead, give it two files in data/ingest/states/:
<st>.json (its codes, how they are cited, the source entry for data/registry/sources.json) and <st>.py (how to read
its files). This script downloads politely, writes the files, compares them with the source and saves each title as it goes.

  python3 -I data/ingest/state_code.py build wa               every title that is not in the repo yet
  python3 -I data/ingest/state_code.py build wa --titles 9A   only these, again if they are here
  python3 -I data/ingest/state_code.py build wa --all         every title again (a refresh)
  python3 -I data/ingest/state_code.py build wa --save        also commit and push as titles finish
  python3 -I data/ingest/state_code.py check wa               the written files against the source
  python3 -I data/ingest/state_code.py register --save        add every loaded state to the registry and homepages

What it writes, for `us-wa/statutes`, in united-states/states/washington/laws/statutes/:

  README.md               every title, and how much of the code is here
  9A/README.md, toc.tsv   one title: its chapters; every section with its id, file and words
  9A/9a-36-assault.md     one chapter, every section word for word (a long chapter is cut into -1, -2 ...)

A section's id is <code>/<title>/<number>, such as us-wa/statutes/9A/9A.36.011. The constitution is the same,
one article per file, all in laws/constitution/. A title that fails a test is not written, and the rest go on.
Needs lxml (pip install lxml). Downloads are kept in ~/.cache/state-law, outside the repo.
"""
import argparse
import collections
import datetime
import fcntl
import hashlib
import importlib.util
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import urllib.robotparser
import zipfile

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.path.insert(0, os.path.join(REPO, "tools"))
import paths  # noqa: E402
import pdlib as P  # noqa: E402
from codebook import closer  # noqa: E402

HERE = os.path.join(REPO, "data", "ingest", "states")
CORPORA = os.path.join(REPO, "data", "ingest", "corpora.json")      # states taken from open collections (corpora.py)
CACHE = os.path.expanduser("~/.cache/state-law")
AGENT = "law-text-fetch/1.0 (python urllib)"
KINDS = ("constitution", "statutes")
MAX_FILE = 150_000        # bytes in a chapter file: opens on GitHub, and inside its code search limit
SAVE_EVERY = 20 * 60      # seconds between pushes with --save
KEY = re.compile(r"[A-Za-z0-9][A-Za-z0-9.-]{0,40}")     # a title's key: part of the id, and the folder's name
ORDINAL = {2: "second", 3: "third", 4: "fourth", 5: "fifth", 6: "sixth", 7: "seventh", 8: "eighth"}
SQUASH = re.compile(r"[\s|\\\u00a0\u200b\ufeff]|^#+|-{3,}", re.M)


# ---------- what a loader hands over ----------

class Section:
    """One section, exactly as the source has it.

    num      "9A.36.011", as people cite it
    heading  "Assault in the first degree"
    paras    its text, one string per paragraph; tables as Markdown (see table())
    history  the source's own history or credit line, if it has one
    chapter  ("9A.36", "Assault"): the chapter it sits in; ("", "") if the title has none
    raw      all the text the source shows for this section, read without the parser's rules (see visible()).
             The build refuses a section when raw and what it wrote differ by a single character.
    drop     strings in raw that are the website's, not the law's, such as "PDF" or "Print"
    url      the section's own page on the official site, if it has one
    """

    def __init__(self, num, heading, paras, raw, history="", chapter=("", ""), drop=(), url=""):
        self.num, self.heading, self.history = ws(num), ws(heading), ws(history)
        self.paras = [p if "\n" in p else ws(p) for p in paras if p.strip()]
        self.chapter = (ws(chapter[0]), ws(chapter[1]).rstrip("."))
        self.raw, self.drop, self.url = raw, tuple(drop), url

    def words(self):
        return len(" ".join(self.paras).split())


class Blocked(Exception):
    """The site said no (403, robots.txt, a login or CAPTCHA page). Write it down and move on; never work around it."""


def ws(s):
    return re.sub(r"\s+", " ", s or "").strip()


def squash(s):
    return SQUASH.sub("", s)


# ---------- reading HTML ----------

def html(data):
    from lxml import html as H
    if isinstance(data, bytes):
        m = re.search(rb"charset=[\"']?([A-Za-z0-9_-]+)", data[:4096])
        for enc in ([m.group(1).decode()] if m else []) + ["utf-8", "cp1252"]:
            try:
                data = data.decode(enc)
                break
            except (UnicodeDecodeError, LookupError):
                continue
        else:
            data = data.decode("cp1252", "replace")
    return H.fromstring(re.sub(r"^\s*<\?xml[^>]*\?>", "", data))


HIDDEN = {"script", "style", "noscript", "head"}
BLOCK = {"p", "div", "li", "h1", "h2", "h3", "h4", "h5", "h6", "blockquote", "pre", "dd", "dt", "section", "article",
         "ul", "ol", "dl", "center", "table", "tr"}


def visible(els):
    """Every character a reader sees in an element, or in several, in order."""
    out = []

    def walk(e):
        if not isinstance(e.tag, str):
            return
        if e.tag.lower() in HIDDEN:
            return
        out.append(e.text or "")
        for c in e:
            walk(c)
            out.append(c.tail or "")
    for e in els if isinstance(els, (list, tuple)) else [els]:
        walk(e)
        out.append("\n")
    return "".join(out)


def table(t):
    """An HTML table as a Markdown one."""
    rows = []
    for tr in t.iter("tr"):
        cells = [ws(visible(td)).replace("|", "\\|") for td in tr if td.tag in ("td", "th")]
        if any(cells):
            rows.append(cells)
    if not rows:
        return ""
    width = max(map(len, rows))
    rows = [r + [""] * (width - len(r)) for r in rows]
    if width == 1:
        return "\n\n".join(r[0] for r in rows)
    return "\n".join(["| " + " | ".join(rows[0]) + " |", "|" + " --- |" * width] + ["| " + " | ".join(r) + " |" for r in rows[1:]])


def paragraphs(els):
    """The text of an element, or of several, as paragraphs: one per block element or <br>, tables as Markdown."""
    out, buf = [], []

    def flush():
        t = ws("".join(buf))
        buf.clear()
        if t:
            out.append(t)

    def walk(e):
        if not isinstance(e.tag, str) or e.tag.lower() in HIDDEN:
            return
        tag = e.tag.lower()
        if tag == "table":
            flush()
            t = table(e)
            if t:
                out.append(t)
            return
        if tag == "br":
            flush()
            return
        if tag in BLOCK:
            flush()
        buf.append(e.text or "")
        for c in e:
            walk(c)
            buf.append(c.tail or "")
        if tag in BLOCK:
            flush()
    for e in els if isinstance(els, (list, tuple)) else [els]:
        walk(e)
        flush()
    return out


# ---------- downloading ----------

class Hops(urllib.request.HTTPRedirectHandler):
    """Follows redirects and remembers where the last one led, so a refusal can name the right host."""
    last = ""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        Hops.last = newurl
        return super().redirect_request(req, fp, code, msg, headers, newurl)


class Web:
    """Downloads one host at a time, slowly, and keeps every file, so a rerun asks for nothing twice.

    robots.txt is obeyed. A 403, a robots.txt that says no, or `Blocked` raised by a loader (a login or
    CAPTCHA page) stops the state: the answer is to ask the publisher, not to try another way in."""

    def __init__(self, st, delay=1.0):
        self.dir = os.path.join(CACHE, st)
        self.delay, self.last, self.robots, self.asked = delay, {}, {}, 0
        self.opener = urllib.request.build_opener(Hops)
        os.makedirs(self.dir, exist_ok=True)

    def _open(self, url):
        host = urllib.parse.urlsplit(url).netloc
        for attempt in range(6):
            wait = self.last.get(host, 0) + self.delay - time.monotonic()
            if wait > 0:
                time.sleep(wait)
            self.last[host] = time.monotonic()
            self.asked += 1
            try:
                req = urllib.request.Request(url, headers={"User-Agent": AGENT})
                Hops.last = url
                with self.opener.open(req, timeout=300) as r:
                    return r.read()
            except urllib.error.HTTPError as e:
                if e.code not in (429, 500, 502, 503, 504) or attempt == 5:
                    raise
                pause = e.headers.get("Retry-After", "")
                time.sleep(min(int(pause), 600) if pause.isdigit() else 5 * 2 ** attempt)
            except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
                if "403" in str(e) or attempt == 5:     # the cloud environment's own network rules
                    raise Blocked(f"cannot reach {urllib.parse.urlsplit(Hops.last).netloc} (asked for {url}): {e}. If the network "
                                  "policy refused it, that host has to be added under Allowed domains") from None
                time.sleep(5 * 2 ** attempt)

    def allowed(self, url):
        parts = urllib.parse.urlsplit(url)
        if parts.netloc not in self.robots:
            rp = urllib.robotparser.RobotFileParser()
            try:
                rp.parse(self._open(f"{parts.scheme}://{parts.netloc}/robots.txt").decode("utf-8", "replace").splitlines())
            except urllib.error.HTTPError as e:
                rp.parse(["User-agent: *", "Disallow: /"] if e.code in (401, 403) or e.code >= 500 else [])
            self.robots[parts.netloc] = rp
            self.delay = max(self.delay, float(rp.crawl_delay(AGENT) or 0))
        return self.robots[parts.netloc].can_fetch(AGENT, url)

    def file(self, url, key=None):
        """The path of a downloaded copy of url. key names an environment variable: its value replaces `{key}` in
        the address, or is added as `key=`. The address is kept and printed without it."""
        path = os.path.join(self.dir, hashlib.sha256(url.encode()).hexdigest()[:24])
        if not os.path.exists(path):
            if not self.allowed(url):
                raise Blocked(f"robots.txt does not allow {url}")
            full = url
            if key:
                if not os.environ.get(key):
                    raise Blocked(f"{key} is not set in this environment")
                value = urllib.parse.quote(os.environ[key])
                full = url.replace("{key}", value) if "{key}" in url else url + ("&" if "?" in url else "?") + "key=" + value
            try:
                data = self._open(full)
            except urllib.error.HTTPError as e:
                if e.code in (401, 403):
                    raise Blocked(f"{e.code} from {url}") from None
                raise RuntimeError(f"{e.code} from {url}") from None
            with open(path + ".part", "wb") as f:
                f.write(data)
            os.replace(path + ".part", path)
            with open(os.path.join(self.dir, "index.tsv"), "a", encoding="utf-8") as f:
                f.write(f"{os.path.basename(path)}\t{url}\t{len(data)}\n")
        return path

    def get(self, url, key=None):
        with open(self.file(url, key), "rb") as f:
            return f.read()

    def html(self, url):
        page = html(self.get(url))
        page.make_links_absolute(url)
        return page

    def json(self, url, key=None):
        return json.loads(self.get(url, key))

    def zip(self, url):
        return zipfile.ZipFile(self.file(url))


# ---------- a state ----------

def corpora():
    if not os.path.exists(CORPORA):
        return {"datasets": {}, "states": {}}
    with open(CORPORA, encoding="utf-8") as f:
        return json.load(f)


def corpus_meta(st):
    """What <st>.json would say, for a state that corpora.py takes from an open collection."""
    data = corpora()
    if st not in data["states"]:
        sys.exit(f"no data/ingest/states/{st}.json, and {st} is not in data/ingest/corpora.json")
    s = data["states"][st]
    d = data["datasets"][s["from"]]
    source = {"publisher": s["publisher"], "home": s["home"], "via": d["name"],
              "via_home": d["home"] + (f"/cic-code-{st}" if s["from"] == "public-resource" else ""),
              "download": d["file"].format(st=st), "format": "One file per state in an open collection",
              "updates": "When corpora.json points at a newer release",
              "license": "The text of a state's laws is public domain (Georgia v. Public.Resource.Org, 590 U.S. 255 (2020)). The copy: "
                         + d["credit"].format(st=st) + ".",
              "refresh": f"python3 -I data/ingest/corpora.py build {st}"}
    if s.get("notice") or s.get("asks"):
        source["notice"] = " ".join(x for x in (s.get("notice"), s.get("asks")) if x)
    return {"state": st, "codes": {"statutes": {"name": s["name"], "cite": s["cite"], "unit": s.get("unit", "Title"),
                                                "chapter_unit": s.get("chapter_unit", "Chapter"), "source": source}}}


def origin(src, link=False):
    """Who the words come from, for a sentence: the publisher, and the collection that copied it if there is one."""
    via = src.get("via")
    return src["publisher"] + (", by way of " + (f"[{via}]({src['via_home']})" if link else via) if via else "")


class State:
    def __init__(self, st):
        self.st = st
        own = os.path.join(HERE, st + ".json")
        if os.path.exists(own):
            with open(own, encoding="utf-8") as f:
                self.meta = json.load(f)
        else:
            self.meta = corpus_meta(st)
        self.place = f"us-{st}"
        self.folder = paths.place_folder(self.place, REPO)
        if not self.folder or not self.folder.startswith("united-states/states/"):
            sys.exit(f"{self.place} is not a state in data/registry/places.tsv")
        self.name = next(r["name"] for r in paths._tsv(os.path.join(REPO, paths.PLACES_TSV)) if r["id"] == self.place)
        self._loader = None

    @property
    def loader(self):
        if self._loader is None:
            path = os.path.join(HERE, self.st + ".py")
            spec = importlib.util.spec_from_file_location(f"state_{self.st}", path)
            self._loader = importlib.util.module_from_spec(spec)
            sys.modules.setdefault("state_code", sys.modules[__name__])      # so a loader can `import state_code`
            spec.loader.exec_module(self._loader)
        return self._loader

    def kinds(self):
        return [k for k in KINDS if k in self.meta["codes"]]

    def code_folder(self, kind):
        return f"{self.folder}/laws/{kind}"

    def files(self):
        """What belongs to this state alone, and is saved with it."""
        return [self.code_folder("constitution"), self.code_folder("statutes"),
                f"data/ingest/states/{self.st}.json", f"data/ingest/states/{self.st}.py"]

    def title_folder(self, kind, key):
        return self.code_folder(kind) + ("" if kind == "constitution" else f"/{key}")


def slug(s, limit=60):
    s = re.sub(r"[^a-z0-9]+", "-", s.lower().replace("'", "").replace("\u2019", "")).strip("-")
    return s if len(s) <= limit else s[:limit].rsplit("-", 1)[0]


def scalar(v):
    return json.dumps(str(v), ensure_ascii=False)


def edition_free(text):
    return re.sub(r"^(as_of|fetched): .*$", "", text, flags=re.M)


def write(rel, text):
    """Write a file unless only its edition or date moved, so a refresh touches only what changed."""
    path = os.path.join(REPO, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    text = re.sub(r"\n{3,}", "\n\n", text).rstrip() + "\n"
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            if edition_free(f.read()) == edition_free(text):
                return
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def cite(meta, key, num):
    return meta["cite"].format(num=num, title=key, name=meta.get("names", {}).get(key, key))


def prepare(state, kind, key, secs, compare=True):
    """[(id, anchor, Section)] for a title, and what is wrong with it. A number used twice (two versions of a
    section, or the legislature's own slip) keeps its id the first time; then -second, -third."""
    code = f"{state.place}/{kind}" + ("" if kind == "constitution" else f"/{key}")
    out, bad, seen = [], [], collections.Counter()
    for s in secs:
        tail = re.sub(r"[^A-Za-z0-9:._()-]+", "-", s.num).strip("-")
        if not tail:
            bad.append(f"a section without a number: {s.heading[:60]!r}")
            continue
        seen[tail.lower()] += 1
        if seen[tail.lower()] > 1:
            tail += "-" + ORDINAL.get(seen[tail.lower()], str(seen[tail.lower()]))
        sid = f"{code}/{tail}"
        if not P.SAFE_ID_RE.match(sid):
            bad.append(f"{s.num}: not usable as an id")
        want = squash(s.raw)
        for d in s.drop:
            want = want.replace(squash(d), "", 1)
        have = squash(" ".join([s.num, s.heading, *s.paras, s.history]))
        if compare and letters(want) != letters(have):
            bad.append(f"{s.num}: the text differs from the source {first_difference(letters(want), letters(have))}")
        joined = " ".join([s.heading, *s.paras])
        if "\ufffd" in joined or re.search("\u00e2\u20ac|\u00c3[\u0080-\u00bf]", joined):
            bad.append(f"{s.num}: broken characters (wrong text encoding)")
        if re.search(r"</?(p|div|span|br|td|font)\b|&(nbsp|amp|lt|gt|sect|#\d+);", joined, re.I):
            bad.append(f"{s.num}: leftover HTML")
        out.append((sid, tail, s))
    if not out:
        bad.append("no sections")
    return out, bad


def letters(s):
    """What the comparison with the source looks at: everything except spaces and the separators a layout adds
    around a number or a heading (a section sign, a period, a dash)."""
    return re.sub(r"[.\u00a7\u2014\u2013-]", "", s)


def first_difference(a, b):
    i = next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))
    return f"at character {i}: source {a[max(0, i - 20):i + 40]!r}, ours {b[max(0, i - 20):i + 40]!r}"


def block(sid, anchor, s, meta, key):
    paras = [re.sub(r"^(#+\s)", r"\\\1", p) for p in s.paras] or ["[No text in source]"]
    body = "\n\n".join(paras)
    if s.history:
        body += f"\n\n*History:* {s.history}"
    end = closer(body)
    head = cite(meta, key, s.num) + (f". {s.heading}" if s.heading else "")
    official = f" · [official page]({s.url})" if s.url else ""
    return (f"{P.LOCAL_MARK}{sid} -->\n<a name=\"{anchor}\"></a>\n\n## {head}\n\n<sub>[{sid}](#{anchor}){official}</sub>\n\n{body}\n"
            + (f"{P.END_MARK}\n{end}\n" if end else ""))


def named(s, limit=110):
    """A section's heading; where the state gives it none (all of California), its first words, so a list says what it is."""
    if s.heading or not s.paras:
        return s.heading
    first = ws(s.paras[0])
    return first if len(first) <= limit else first[:limit].rsplit(" ", 1)[0].rstrip(" ,;:") + " \u2026"


def link(here, target):
    return os.path.relpath(target, here).replace(os.sep, "/")


def md(s):
    return re.sub(r"([\\`*_\[\]<>|])", r"\\\1", ws(s))


def pack(entries, meta, key):
    """[(file name, chapter label, entries, text of each)]: one file per chapter, cut where it grows too long."""
    chapters = []
    for e in entries:
        c = e[2].chapter
        if not chapters or chapters[-1][0] != c:
            chapters.append((c, []))
        chapters[-1][1].append((e, block(*e[:2], e[2], meta, key)))
    out, used = [], collections.Counter()
    for (num, name), items in chapters:
        parts, size = [[]], 0
        for it in items:
            n = len(it[1].encode()) + 200
            if parts[-1] and size + n > MAX_FILE:
                parts.append([])
                size = 0
            parts[-1].append(it)
            size += n
        base = slug(f"{num} {name}") or "sections"
        used[base] += 1
        if used[base] > 1:
            base += f"-{ORDINAL.get(used[base], used[base])}"
        unit = meta.get("chapter_unit", "Chapter")
        label = (f"{unit} {num}" if num else "") + (". " if num and name else "") + name
        for i, part in enumerate(parts, 1):
            out.append((base + (f"-part-{i}" if len(parts) > 1 else "") + ".md",
                        (label or "Sections") + (f" (part {i} of {len(parts)})" if len(parts) > 1 else ""), part))
    return out


def write_title(state, kind, key, label, entries, as_of):
    meta = state.meta["codes"][kind]
    here = state.title_folder(kind, key)
    code = f"{state.place}/{kind}" + ("" if kind == "constitution" else f"/{key}")
    files = pack(entries, meta, key)
    twice = [f for f, n in collections.Counter(f[0] for f in files).items() if n > 1]
    if twice:
        sys.exit(f"{here}: two chapters would share a file, so one would be lost: {', '.join(twice)}")
    crumbs = [f"[United States]({link(here, 'united-states/README.md')})", f"[{state.name}]({link(here, state.folder + '/README.md')})"]
    crumbs += [f"[{md(meta['name'])}]({'README.md' if kind == 'constitution' else '../README.md'})"]
    if kind != "constitution":
        crumbs += [f"[{md(label)}](README.md)"]
    rows, listing = [], []
    for fname, chapter, items in files:
        words = sum(s.words() for (_, _, s), _ in items)
        lines = ["---", f"code: {code}", f"place: {state.place}", f"title: {scalar(label)}", f"chapter: {scalar(chapter)}",
                 f"sections: {len(items)}", f"words: {words}", f"as_of: {scalar(as_of)}",
                 f"source: {scalar(meta['source']['home'])}", "---", "", f"# {md(chapter)}", "",
                 " › ".join(crumbs + [f"**{md(chapter)}**"]), "",
                 f"{len(items):,} section{'' if len(items) == 1 else 's'}, word for word from {origin(meta['source'])}. {as_of}.", ""]
        lines += [f"- [{md(cite(meta, key, s.num))}{'. ' + md(named(s)) if named(s) else ''}](#{a})" for (_, a, s), _ in items]
        write(f"{here}/{fname}", "\n".join(lines) + "\n\n" + "\n".join(b for _, b in items))
        first, last = items[0][0][2].num, items[-1][0][2].num
        listing.append(f"| [{md(chapter)}]({fname}) | {md(first)}{' to ' + md(last) if last != first else ''} | {len(items):,} | {words:,} |")
        for (sid, a, s), _ in items:
            rows.append({"id": sid, "path": f"{here}/{fname}#{a}", "citation": cite(meta, key, s.num), "title": named(s),
                         "place": state.place, "code": code, "article": chapter, "status": "as_of_source", "words": s.words()})
    keep = {f[0] for f in files} | {"README.md", "toc.tsv"}
    for old in os.listdir(os.path.join(REPO, here)):
        if old not in keep and os.path.isfile(os.path.join(REPO, here, old)):
            os.remove(os.path.join(REPO, here, old))       # a chapter that was renamed or repealed
    P.write_toc(os.path.join(REPO, here, "toc.tsv"), rows, REPO)
    if kind != "constitution":
        n, w = len(rows), sum(r["words"] for r in rows)
        write(f"{here}/README.md", "\n".join(
            [f"# {md(label)}", "", " › ".join(crumbs[:-1] + [f"**{md(label)}**"]), "",
             f"{n:,} sections, {w:,} words. Code id: `{code}`. {as_of}. [toc.tsv](toc.tsv) lists every section with its id and file.", "",
             f"| {meta.get('chapter_unit', 'Chapter')} | From and to | Sections | Words |", "| --- | --- | ---: | ---: |"] + listing))
    return rows


def write_code_page(state, kind, titles, as_of):
    """The code's README: every title the source lists, and which are here. Its front matter says how much is
    loaded, which `status` and tools/build_places.py read without opening the titles."""
    meta = state.meta["codes"][kind]
    here = state.code_folder(kind)
    unit = meta.get("unit", "Title")
    table_, n, w, loaded = [], 0, 0, 0
    for key, label in titles:
        toc = os.path.join(REPO, state.title_folder(kind, key), "toc.tsv")
        if not os.path.exists(toc):
            table_.append(f"| {md(label)} | not loaded yet | |")
            continue
        rows = [r for r in P.read_toc(toc)]
        if kind == "constitution":
            by = collections.OrderedDict()
            for r in rows:
                by.setdefault((r["path"], r["article"]), []).append(r)
            table_ = [f"| [{md(a)}]({p}) | {len(rs):,} | {sum(r['words'] for r in rs):,} |" for (p, a), rs in by.items()]
        else:
            table_.append(f"| [{md(label)}]({key}/README.md) | {len(rows):,} | {sum(r['words'] for r in rows):,} |")
        n, w, loaded = n + len(rows), w + sum(r["words"] for r in rows), loaded + 1
    src = meta["source"]
    where = f"`{state.place}/{kind}`" + ("" if kind == "constitution" else f"; a section is `{state.place}/{kind}/<{unit.lower()}>/<number>`")
    write(f"{here}/README.md", "\n".join(
        ["---", f"code: {state.place}/{kind}", f"place: {state.place}", f"name: {scalar(meta['name'])}", f"sections: {n}", f"words: {w}",
         f"titles_loaded: {loaded}", f"titles_listed: {len(titles)}", f"as_of: {scalar(as_of)}",
         f"fetched: {datetime.datetime.now(datetime.timezone.utc):%Y-%m-%dT%H:%M:%SZ}", f"source: {scalar(src['home'])}", "---", "",
         f"# {md(meta['name'])}", "",
         f"[United States]({link(here, 'united-states/README.md')}) › [{state.name}]({link(here, state.folder + '/README.md')}) › "
         f"**{md(meta['name'])}**", "",
         f"{n:,} sections, {w:,} words, copied word for word from {origin(src, link=True)}. Official site: {src['home']}. {as_of}. "
         f"Code id: {where}.", ""]
        + ([f"**Not complete yet:** {loaded:,} of {len(titles):,} {unit.lower()}s are here.", ""] if loaded < len(titles) else [])
        + ([src["notice"], ""] if src.get("notice") else [])
        + ["To find a section, run `python3 tools/find.py \"" + state.name + "\" <words>`.", "",
           f"| {unit if kind != 'constitution' else 'Article'} | Sections | Words |", "| --- | ---: | ---: |"] + table_))


# ---------- saving ----------

def git(*args, check=True):
    return subprocess.run(["git", "-C", REPO, *args], check=check, capture_output=True, text=True)


def save(paths_, message):
    """Commit these files, and only these, and push. Safe to run for several states at once."""
    branch = git("branch", "--show-current").stdout.strip()
    if branch in ("", "main", "master"):
        sys.exit("--save needs a branch of its own, not main")
    mine = [p for p in paths_ if os.path.exists(os.path.join(REPO, p))]
    with open(os.path.join(git("rev-parse", "--absolute-git-dir").stdout.strip(), "state-code.lock"), "w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        git("add", "-A", "--sparse", "--", *mine)
        if git("diff", "--cached", "--quiet", "--", *mine, check=False).returncode:
            git("commit", "-q", "-m", message, "--", *mine)
        for attempt in range(5):
            r = git("push", "-q", "-u", "origin", branch, check=False)
            if r.returncode == 0:
                return print(f"  saved: {message}", flush=True)
            time.sleep(2 * 2 ** attempt)
    sys.exit(f"committed, but the push failed: {r.stderr.strip()[-400:]}")


# ---------- commands ----------

def cmd_build(args):
    state = State(args.state)
    web = Web(state.st, args.delay)
    failed = []
    for kind in [args.kind] if args.kind else state.kinds():
        meta = state.meta["codes"][kind]
        only = set(args.titles.split(",")) if args.titles else None
        try:
            titles = [(str(k), ws(label)) for k, label in state.loader.titles(kind, web)]
            as_of = ws(state.loader.edition(kind, web)).rstrip(".")
        except Blocked as e:
            sys.exit(f"BLOCKED {state.st}: {e}")
        keys = [k for k, _ in titles]
        wrong = [k for k in keys if not KEY.fullmatch(k)]
        if wrong or len({k.lower() for k in keys}) != len(keys) or not keys:
            sys.exit(f"title keys must be short, plain and different from each other: {wrong or keys[:5]}")
        if only and only - set(keys):
            sys.exit(f"no such title: {', '.join(sorted(only - set(keys)))}")
        saved = time.monotonic()
        for i, (key, label) in enumerate(titles, 1):
            here = os.path.exists(os.path.join(REPO, state.title_folder(kind, key), "toc.tsv"))
            if (only and key not in only) or (here and not only and not args.all):
                continue
            try:
                entries, bad = prepare(state, kind, key, state.loader.sections(kind, key, web))
                want = state.loader.expected(kind, key, web) if hasattr(state.loader, "expected") else None
                if want is not None and want != len(entries):
                    bad.append(f"the source lists {want:,} sections, the parser found {len(entries):,}")
            except Blocked as e:
                write_code_page(state, kind, titles, as_of)
                if args.save:
                    save(state.files(), f"{meta['name']}: titles loaded before the site refused")
                sys.exit(f"BLOCKED {state.st} at {kind} {key}: {e}")
            if bad:
                failed.append(f"{kind} {key}")
                print(f"[{i}/{len(titles)}] {label}: NOT WRITTEN, {len(bad):,} problems", *bad[:args.show], sep="\n    ", flush=True)
                continue
            rows = write_title(state, kind, key, label, entries, as_of)
            print(f"[{i}/{len(titles)}] {label}: {len(rows):,} sections, {sum(r['words'] for r in rows):,} words", flush=True)
            if args.save and time.monotonic() - saved > SAVE_EVERY:
                write_code_page(state, kind, titles, as_of)
                save(state.files(), f"{meta['name']}: {i} of {len(titles)} titles")
                saved = time.monotonic()
        write_code_page(state, kind, titles, as_of)
    print(f"{web.asked:,} downloads; the rest came from {web.dir}")
    if args.save:
        save(state.files(), f"{state.name}: statutes and constitution from the official source"
             + (f" ({len(failed)} titles still to fix)" if failed else ""))
    if failed:
        sys.exit(f"{len(failed)} not written: {', '.join(failed[:20])}")


def cmd_check(args):
    """Read the files back the way the other tools do and compare every section with the source again."""
    state = State(args.state)
    web = Web(state.st, args.delay)
    bad = []
    for kind in [args.kind] if args.kind else state.kinds():
        meta = state.meta["codes"][kind]
        total = empty = 0
        for key, label in state.loader.titles(kind, web):
            key = str(key)
            folder = os.path.join(REPO, state.title_folder(kind, key))
            if not os.path.exists(os.path.join(folder, "toc.tsv")):
                bad.append(f"{kind} {key}: not loaded")
                continue
            entries, wrong = prepare(state, kind, key, state.loader.sections(kind, key, web))
            bad += [f"{kind} {key}: {w}" for w in wrong]
            toc, text = {r["id"]: r for r in P.read_toc(os.path.join(folder, "toc.tsv"))}, {}
            for f in sorted({r["path"] for r in toc.values()}):
                with open(os.path.join(folder, f), encoding="utf-8") as h:
                    data = h.read()
                if len(data.encode()) > 1_000_000:
                    bad.append(f"{kind} {key}: {f} is over 1 MB, too big to read on GitHub")
                text.update(P.section_blocks(data))
            if [e[0] for e in entries] != list(toc) or set(text) != set(toc):
                bad.append(f"{kind} {key}: the files and the source do not have the same sections")
                continue
            for sid, _, s in entries:
                head, body = text[sid]
                want = squash(cite(meta, key, s.num) + s.heading + " ".join(s.paras or ["[No text in source]"])
                              + ("*History:* " + s.history if s.history else ""))
                if letters(squash(head + body)) != letters(want):
                    bad.append(f"{sid}: the written text differs from the source")
                empty += not s.paras
            total += len(entries)
        print(f"{state.place}/{kind}: {total:,} sections compared with the source, {empty:,} without text")
        if total and empty > total * 0.15:
            bad.append(f"{kind}: {empty:,} of {total:,} sections have no text; the parser is probably missing them")
    print(*bad[:args.show], sep="\n")
    if bad:
        sys.exit(f"{len(bad):,} problems")
    print("No differences.")


def front(path):
    return P.split_front_matter(P.read(path))[0] or {} if os.path.exists(path) else {}


def loaded_states():
    own = {f[:2] for f in (os.listdir(HERE) if os.path.isdir(HERE) else []) if re.fullmatch(r"[a-z]{2}\.json", f)}
    for st in sorted(own | set(corpora()["states"])):
        s = State(st)
        if any(front(os.path.join(REPO, s.code_folder(k), "README.md")).get("titles_loaded") for k in s.kinds()):
            yield s


def cmd_register(args):
    """Rewrite the lists every state shares. Only one session runs this at a time; after a merge conflict in
    them, take either side and run it again."""
    path = os.path.join(REPO, "data", "registry", "sources.json")
    with open(path, encoding="utf-8") as f:
        reg = json.load(f)
    for s in loaded_states():
        for kind in s.kinds():
            fm = front(os.path.join(REPO, s.code_folder(kind), "README.md"))
            if not fm.get("titles_loaded"):
                continue
            src = dict(s.meta["codes"][kind]["source"])
            src.pop("notice", None)
            entry = {"id": f"{s.st}-{kind}", "name": s.meta["codes"][kind]["name"], **src, "covers": [s.code_folder(kind) + "/"],
                     "edition": fm.get("as_of", ""), "version": fm.get("as_of", ""), "fetched_at": fm.get("fetched", "")}
            entry.setdefault("refresh", f"python3 -I data/ingest/state_code.py build {s.st} --kind {kind} --all")
            entry.setdefault("check", {"kind": "manual", "note": "By hand for now: run the refresh command."})
            entry.setdefault("license", "Public domain: the text of a state's laws carries no copyright "
                                        "(Georgia v. Public.Resource.Org, 590 U.S. 255 (2020)).")
            at = next((i for i, x in enumerate(reg["sources"]) if x["id"] == entry["id"]), None)
            if at is None:
                locus = next(i for i, x in enumerate(reg["sources"]) if x["id"] == "locus")
                reg["sources"].insert(locus, entry)
            else:
                reg["sources"][at] = entry
    fixed = [x for x in reg["sources"] if not re.fullmatch(r"[a-z]{2}-(statutes|constitution)", x["id"]) or x["id"][:2] == "nj"]
    states = sorted((x for x in reg["sources"] if x not in fixed), key=lambda x: x["id"])
    cut = next(i for i, x in enumerate(fixed) if x["id"] == "locus")
    reg["sources"] = fixed[:cut] + states + fixed[cut:]
    with open(path, "w", encoding="utf-8") as f:
        json.dump(reg, f, ensure_ascii=False, indent=2)
        f.write("\n")
    for cmd in (["data/ingest/build_registry.py"], ["tools/sources.py", "render"], ["tools/build_places.py"]):
        print("$ python3", *cmd, flush=True)
        subprocess.run([sys.executable, *cmd], cwd=REPO, check=True)
    if args.save:
        changed = [x[3:] for x in git("status", "--porcelain", "-z", "--untracked-files=all", "--no-renames").stdout.split("\0") if x]
        shared = [x for x in changed if x.startswith("data/registry/") or x.startswith("sources/")
                  or (x.startswith("united-states/") and "/laws/" not in x)]
        save(shared, "Registry and homepages: the states loaded so far") if shared else print("nothing to save")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name, fn in (("build", cmd_build), ("check", cmd_check)):
        p = sub.add_parser(name)
        p.set_defaults(fn=fn)
        p.add_argument("state", help="two letters, such as wa")
        p.add_argument("--kind", choices=KINDS)
        p.add_argument("--delay", type=float, default=1.0, help="seconds between downloads from one site (1 or more)")
        p.add_argument("--show", type=int, default=8, help="how many problems to print")
        if name == "build":
            p.add_argument("--titles", help="only these title keys, separated by commas")
            p.add_argument("--all", action="store_true", help="titles that are already here too")
            p.add_argument("--save", action="store_true", help="commit and push as titles finish")
    p = sub.add_parser("register")
    p.set_defaults(fn=cmd_register)
    p.add_argument("--save", action="store_true", help="commit and push the shared lists")
    args = ap.parse_args()
    if getattr(args, "delay", 1) < 1:
        ap.error("--delay must be 1 or more")
    args.fn(args)


if __name__ == "__main__":
    main()
