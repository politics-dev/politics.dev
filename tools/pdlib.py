"""Shared helpers for politics.dev repo tools. Standard library only."""
import csv
import glob
import json
import os
import re
import subprocess
import unicodedata

import paths

KINDS = ("amend", "new-law", "repeal", "cleanup")
ACTIONS = ("replace", "insert-after", "delete", "new-section")
CURRENT = "current-law"     # the law as it stands: the line between a vote's yes list and its no list
# Proposed = on the board (where it sits is the leaderboard's job: there is no pass or fail);
# Replaced = its author wrote a newer version; Held = two or more accounts other than its author flagged
# it for removal (the nightly job sets these and moves them as votes change). Withdrawn, Adopted and
# Removed are set by maintainers.
STATUSES = ("Proposed", "Replaced", "Held", "Withdrawn", "Adopted", "Removed")
OFF_BOARD = ("Replaced", "Held", "Withdrawn", "Removed")   # not on the leaderboard and can't get new votes
VOTE_LISTS = ("yes", "no", "flag")   # yes: should be done, best first; no: not better than the law as it
# stands; flag: should come off the site (troll content, spam, hate, obviously unlawful). Left off: no opinion.
TOPICS = ("housing", "zoning", "transport", "environment", "business", "public-safety", "government",
          "health", "education", "taxes", "civil-rights", "other")
LEVELS = ("local", "county", "state", "national")

# Proposal sections: (heading, required, word cap or None). Caps keep length from winning rankings.
SECTIONS = (
    ("The pitch", True, 120),
    ("The problem", True, 300),
    ("Changes", True, None),
    ("Key claims", True, 400),
    ("Who gains and who pays", True, 300),
    ("Strongest argument against", True, 250),
    ("Sources", True, None),
    ("Left alone", False, 400),
)
REQUIRED_HEADINGS = tuple(h for h, req, _ in SECTIONS if req)

# Which path is what lives in tools/paths.py, the one place the check, auto-merge and tools agree on.
PROPOSAL_RE = paths.PROPOSAL_RE
# One vote file per account: votes/<github-username-lowercase>.json, edited in place (the newest wins).
VOTE_RE = paths.VOTE_RE
BY_PROPOSAL_DIR = paths.BY_PROPOSAL_DIR   # generated nightly: every vote's reason, one file per proposal
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
HANDLE_RE = re.compile(r"^[A-Za-z0-9](?:[A-Za-z0-9-]{0,38})$")

# Characters that hide text from a human reader: zero-width, bidi controls, tag chars.
HIDDEN_RE = re.compile("[\u200b-\u200f\u202a-\u202e\u2060-\u2064\u2066-\u2069\ufeff\U000e0000-\U000e007f]")
HTML_RE = re.compile(r"<\s*/?\s*[a-zA-Z][^>]*>")


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def split_front_matter(text):
    """Return (dict, body). Supports `key: value`, `key: [a, b]` and `key:` + `  - item` lists."""
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---", 4)
    if end < 0:
        return None, text
    block = text[4:end]
    body = text[end + 4:].lstrip("\n")
    data, key = {}, None
    for line in block.split("\n"):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        m = re.match(r"^\s+-\s*(.*)$", line)
        if m and key is not None:
            if not isinstance(data.get(key), list):
                data[key] = []
            data[key].append(_scalar(m.group(1)))
            continue
        m = re.match(r"^([A-Za-z_][A-Za-z0-9_-]*)\s*:\s*(.*)$", line)
        if not m:
            raise ValueError(f"front matter line not understood: {line!r}")
        key, val = m.group(1), m.group(2).strip()
        if val.startswith("[") and val.endswith("]"):
            inner = val[1:-1].strip()
            data[key] = [_scalar(x) for x in re.split(r"\s*,\s*", inner)] if inner else []
        elif val == "":
            data[key] = []
        else:
            data[key] = _scalar(val)
    return data, body


def _scalar(v):
    v = v.strip()
    if len(v) >= 2 and v[0] == v[-1] == '"':
        try:
            return json.loads(v)
        except ValueError:
            return v[1:-1]
    if len(v) >= 2 and v[0] == v[-1] == "'":
        return v[1:-1]
    # Strip trailing comments (`value  # note`).
    v = re.sub(r"\s+#.*$", "", v)
    return v


def set_front_matter_field(text, key, value):
    """Rewrite one scalar front matter field in place, keeping everything else byte for byte."""
    end = text.find("\n---", 4)
    head, rest = text[:end], text[end:]
    pat = re.compile(rf"^{re.escape(key)}:.*$", re.M)
    if pat.search(head):
        head = pat.sub(f"{key}: {value}", head, count=1)
    else:
        head = head + f"\n{key}: {value}"
    return head + rest


def norm(text):
    """Normalise for matching quoted law text: NFKC, straight quotes, dashes, one space.
    Footnote markers ([^1], in the federal text) are dropped, so a quote may leave them out."""
    t = re.sub(r"\[\^\d+\]", "", text)
    t = unicodedata.normalize("NFKC", t)
    t = t.replace("\u2018", "'").replace("\u2019", "'").replace("\u201c", '"').replace("\u201d", '"')
    t = t.replace("\u2013", "-").replace("\u2014", "-").replace("\u00a0", " ")
    t = re.sub(r"\s+", " ", t)
    return t.strip()


def words(text):
    """Count words in markdown prose (link targets don't count)."""
    t = re.sub(r"\]\([^)]*\)", "]", text)
    return len(re.findall(r"[A-Za-z0-9\u00C0-\u024F][A-Za-z0-9\u00C0-\u024F'\u2019.,:/$%-]*", t))


def load_places(root):
    """data/registry/places.json, plus the towns, counties and states LOCUS covers (data/locus/places.json).
    Where both name a place, data/registry/places.json wins unless only LOCUS has laws for it."""
    out = {}
    ensure_folders(root, ["data/locus"])
    for rel in (("data", "locus", "places.json"), ("data", "registry", "places.json")):
        path = os.path.join(root, *rel)
        if not os.path.exists(path):
            continue
        with open(path, encoding="utf-8") as f:
            for p in json.load(f):
                if p["id"] in out and out[p["id"]].get("has_laws") and not p.get("has_laws"):
                    continue
                out[p["id"]] = p
    return out


def ancestors(places, pid):
    """The place itself, then each place that contains it, up to the nation."""
    out, seen = [], set()
    while pid and pid not in seen:
        out.append(pid)
        seen.add(pid)
        pid = places.get(pid, {}).get("parent")
    return out


def common_place(places, a, b):
    """The smallest place that contains both."""
    up = ancestors(places, b)
    for p in ancestors(places, a):
        if p in up:
            return p
    return None


LOCAL_ID_RE = re.compile(r"^(us-[a-z]{2}-[a-z0-9-]+)/code(?:/(\d+))?$")
LOCAL_MARK = "<!-- section "
END_MARK = "<!-- end of section text -->"   # written only after a section whose text leaves a code fence open


def section_blocks(text):
    """{section id: (heading, body)} for a file of a LOCUS code, in file order. A section starts with
    `<!-- section <id> -->`; then come either `## <n>. <heading>` and the text (part-NNN.md), or an
    anchor, `## <heading>`, an id line and the text (a chapter file, tools/codebook.py)."""
    out = {}
    for chunk in ("\n" + text).split("\n" + LOCAL_MARK)[1:]:
        sid, _, rest = chunk.partition(" -->\n")
        chapter = rest.startswith("<a name=")
        if chapter:
            rest = rest.split("\n", 2)[-1]                    # past the anchor and the blank line under it
        head, _, body = rest.partition("\n")
        head, body = head[3:], body[1:]                       # "## " and the blank line under the heading
        if chapter:
            body = "\n".join(body.split("\n", 2)[2:])          # past the id line and its blank line
            body = body.split("\n" + END_MARK)[0]
        else:
            head = head.partition(". ")[2]                    # past our own section count, "634. "
        out[sid] = (head, body.rstrip())
    return out


def _git(root, *args, **kw):
    return subprocess.run(["git", "-C", root, *args], capture_output=True, text=True, timeout=600, **kw)


def prefetch(root, wanted):
    """Download every file under the given paths in one go, in a clone made with --filter=blob:none. Left to
    itself, git asks the server for the files of a new folder one at a time."""
    remote = re.search(r"^remote\.(.+)\.promisor true$", _git(root, "config", "--get-regexp", r"^remote\..*\.promisor$").stdout, re.M)
    if not remote:
        return
    blobs = {line.split()[2] for line in _git(root, "ls-tree", "-r", "HEAD", "--", *wanted).stdout.splitlines()}
    _git(root, "-c", "fetch.negotiationAlgorithm=noop", "fetch", remote.group(1), "--no-tags", "--no-write-fetch-head",
         "--recurse-submodules=no", "--filter=blob:none", "--stdin", input="".join(f"{b}\n" for b in sorted(blobs)))


def _check_out(root, tracked, patterns):
    """Add tracked paths to a sparse checkout, and the patterns that keep them there. Does nothing elsewhere.

    `git sparse-checkout add` checks every file in the repo against every pattern, which took most of a
    minute for one town. So this writes the patterns itself and checks out only these paths."""
    try:
        if not tracked or _git(root, "config", "--get", "core.sparseCheckout").stdout.strip() != "true":
            return
        prefetch(root, tracked)
        if _git(root, "config", "--get", "core.sparseCheckoutCone").stdout.strip() == "true":
            # `git clone --sparse` lists whole folders only. The same list means the same without that limit.
            _git(root, "config", "--worktree", "core.sparseCheckoutCone", "false")
        listing = os.path.join(root, _git(root, "rev-parse", "--git-path", "info/sparse-checkout").stdout.strip())
        with open(listing, "a", encoding="utf-8") as f:
            f.writelines(f"{p}\n" for p in patterns)
        _git(root, "checkout", "--quiet", "--ignore-skip-worktree-bits", "HEAD", "--", *tracked)
    except (OSError, subprocess.SubprocessError):
        pass


def is_here(root, folder):
    """Whether a folder of law is on disk. One that holds only its toc.tsv (ensure_tocs) is not: its text is still to fetch."""
    full = os.path.join(root, folder)
    return os.path.isdir(full) and os.listdir(full) != ["toc.tsv"]


def ensure_folders(root, folders):
    """Bring folders a sparse checkout left out into it. Returns the ones still missing."""
    want = [f for f in folders if not is_here(root, f)]
    tracked = [f for f in want if _git(root, "ls-tree", "HEAD", "--", f).stdout]
    _check_out(root, tracked, [f"/{f}/" for f in tracked])
    return [f for f in want if not is_here(root, f)]


def ensure_local(root, folder):
    """A LOCUS code's folder or a full code's section folder may be left out of the sparse checkout AGENTS.md
    recommends (data/sparse-checkout.txt). Fetch it when it is missing. Returns whether it is there now."""
    return not ensure_folders(root, [folder])


def ensure_tocs(root, folder):
    """The toc.tsv of every title of a state's code. The recommended clone leaves a state's statutes out,
    lists included; this adds only the lists, so a search can read them."""
    page = os.path.join(root, folder, "README.md")
    if not os.path.exists(page):
        _check_out(root, [f"{folder}/README.md"], [f"/{folder}/README.md"])
    fm = split_front_matter(read(page))[0] if os.path.exists(page) else None
    if not fm or len(glob.glob(os.path.join(root, folder, "*", "toc.tsv"))) >= int(fm.get("titles_loaded") or 0):
        return
    titles = _git(root, "ls-tree", "--name-only", "HEAD", "--", f"{folder}/").stdout.splitlines()
    lists = _git(root, "ls-tree", "--name-only", "HEAD", "--", *(f"{t}/toc.tsv" for t in titles)).stdout.splitlines()
    _check_out(root, lists, [f"/{folder}/*/toc.tsv"])


SAFE_ID_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9/:._()-]*$")
STATE_TITLE_RE = re.compile(r"^us-[a-z]{2}/statutes/[A-Za-z0-9][A-Za-z0-9.-]*$")   # us-wa/statutes/9A (data/ingest/state_code.py)
TOC_FIELDS = ("id", "path", "citation", "title", "place", "code", "article", "status", "words")


def write_toc(path, rows, root=None):
    """A full code's table of contents: one line per section, the fields of TOC_FIELDS, tab-separated.
    Each row's "path" is relative to the repo root (root, by default this repo); the file stores it
    relative to the toc.tsv's own folder, so a code's folder can move without rewriting its toc."""
    root = root or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    here = os.path.dirname(os.path.abspath(path))
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(TOC_FIELDS)
        for r in rows:
            r = dict(r, path=os.path.relpath(os.path.join(root, r["path"]), here).replace(os.sep, "/"))
            w.writerow([("" if r.get(k) is None else str(r.get(k))).replace("\t", " ").replace("\n", " ") for k in TOC_FIELDS])


def read_toc(path):
    with open(path, encoding="utf-8", newline="") as f:
        rows = csv.reader(f, delimiter="\t")
        head = next(rows, None) or []
        for r in rows:
            e = dict(zip(head, r))
            e["words"] = int(e["words"]) if str(e.get("words", "")).isdigit() else 0
            e["article"] = e.get("article") or None
            e["path"], _, anchor = e["path"].partition("#")
            if anchor:                       # a chapter file with many sections (data/ingest/state_code.py)
                e["anchor"] = e["id"]
            yield e


class LawIndex(dict):
    """Section id -> entry, from data/registry/index.json (the featured sections, with acts and topics).

    Two kinds of law are looked up on demand instead, so they never load at once:
      * full codes (the whole U.S. Code, eCFR, NJ statutes, D.C. Code): every section is listed in the
        toc.tsv of the code's folder, e.g. united-states/laws/usc/42/toc.tsv for `us/usc/42/1983`. A state
        loaded by data/ingest/state_code.py keeps many sections in one chapter file: the entry has an `anchor`;
      * LOCUS city and county codes (ids `<place>/code/<n>`): each code folder's sections.tsv (laid out in
        chapters by tools/codebook.py) or toc.tsv (part files).
    Folders come from data/registry/codes.tsv through paths.code_dir(). Iterating gives only index.json."""

    def __init__(self, root, items):
        super().__init__((x["id"], x) for x in items)
        self.root = root
        self._local = None
        self._tocs = {}
        self._full = {}
        self._asked = set()

    def _toc_path(self, code):
        folder = paths.code_dir(code, self.root)
        if not folder:
            return None
        path = os.path.join(self.root, folder, "toc.tsv")
        if STATE_TITLE_RE.match(code) and code not in self._asked and not os.path.exists(path):
            self._asked.add(code)        # a title of a state's statutes: the recommended clone leaves its list out too
            tracked = subprocess.run(["git", "-C", self.root, "ls-files", "--", f"{folder}/toc.tsv"], capture_output=True, text=True)
            if tracked.stdout.strip():
                ensure_local(self.root, folder)
        return path

    def _full_toc(self, code):
        if code not in self._full:
            path = self._toc_path(code)
            toc = None
            if path and os.path.exists(path):
                folder = paths.code_dir(code, self.root)
                toc = {}
                for e in read_toc(path):
                    e["path"] = f"{folder}/{e['path']}"   # stored relative to the toc.tsv's folder
                    toc[e["id"]] = e
            self._full[code] = toc
        return self._full[code]

    def code_of(self, sid):
        """The full code a section id belongs to (the longest prefix with a toc.tsv), or None."""
        if not SAFE_ID_RE.match(sid or "") or ".." in sid:
            return None
        parts = sid.split("/")
        for i in range(len(parts) - 1, 0, -1):
            code = "/".join(parts[:i])
            path = self._toc_path(code)
            if path and os.path.exists(path):
                return code
        return None

    def _full_section(self, sid):
        code = self.code_of(sid)
        toc = self._full_toc(code) if code else None
        return toc.get(sid) if toc else None

    def local_places(self):
        """{place id: {id, folder, code}} for every LOCUS code, from data/registry/codes.tsv."""
        if self._local is None:
            self._local = {c["place"]: {"id": c["place"], "folder": c["folder"], "code": code}
                           for code, c in paths.codes(self.root).items() if c.get("source") == "locus"}
        return self._local

    def local_folder_for(self, sid):
        """The folder of the LOCUS code a section or code id belongs to, or None."""
        m = LOCAL_ID_RE.match(sid or "")
        place = self.local_places().get(m.group(1)) if m else None
        return place["folder"] if place else None

    def _toc(self, place):
        if place["id"] not in self._tocs:
            toc = {}
            if ensure_local(self.root, place["folder"]):
                folder = os.path.join(self.root, place["folder"])
                listing = "sections.tsv" if os.path.exists(os.path.join(folder, "sections.tsv")) else "toc.tsv"
                with open(os.path.join(folder, listing), encoding="utf-8", newline="") as f:
                    rows = csv.reader(f, delimiter="\t")
                    head = next(rows, [])
                    for row in rows:
                        r = dict(zip(head, row))
                        if listing == "sections.tsv":
                            title = " ".join(x for x in (f"§ {r['number']}" if r["number"] else "", r["title"]) if x)
                            toc[r["id"]] = (r["file"], title, int(r["words"]))
                        elif len(r) >= 6:
                            toc[r["section"]] = (r["part"], r["heading"], int(r["words"]) if r["words"].isdigit() else 0)
            self._tocs[place["id"]] = toc
        return self._tocs[place["id"]]

    def _local_section(self, sid):
        m = LOCAL_ID_RE.match(sid or "")
        if not m or m.group(2) is None:
            return None
        place = self.local_places().get(m.group(1))
        hit = self._toc(place).get(sid) if place else None
        if not hit:
            return None
        part, heading, words_ = hit
        return {"id": sid, "path": f"{place['folder']}/{part}", "citation": sid, "title": heading,
                "place": place["id"], "code": place["code"], "article": None, "status": "as_of_source",
                "words": words_, "anchor": sid}

    def get(self, key, default=None):
        if dict.__contains__(self, key):
            return dict.__getitem__(self, key)
        if not isinstance(key, str):
            return default
        hit = self._local_section(key) if LOCAL_ID_RE.match(key) else self._full_section(key)
        return hit if hit is not None else default

    def __contains__(self, key):
        if dict.__contains__(self, key):
            return True
        if not isinstance(key, str):
            return False
        m = LOCAL_ID_RE.match(key)
        if m and m.group(2) is None:
            return m.group(1) in self.local_places()      # a local code id, for new-section changes
        toc = self._toc_path(key) if SAFE_ID_RE.match(key) and ".." not in key else None
        if toc and os.path.exists(toc):
            return True                                    # a full code id, for new-section changes
        return self.get(key) is not None


def load_index(root):
    path = os.path.join(root, paths.INDEX_JSON)
    with open(path, encoding="utf-8") as f:
        items = json.load(f)
    return LawIndex(root, items)


def law_body(root, entry, cache={}):
    """The normalized text a Before: quote must appear in: the section's file, or for the local
    layer (several sections per file) just that section's heading and text."""
    p = os.path.join(root, entry["path"])
    key = (p, entry.get("anchor"))
    if key not in cache:
        if not os.path.exists(p):   # a folder the sparse checkout left out (a LOCUS code, or a full code's sections)
            ensure_local(root, os.path.dirname(entry["path"]))
        _, body = split_front_matter(read(p))
        if entry.get("anchor"):
            body = "\n\n".join(section_blocks(body).get(entry["anchor"], ("", "")))
        cache[key] = norm(body)
    return cache[key]


def sections_by_heading(body, level=2):
    """Split markdown into {heading: text} for one heading level (ignores fenced blocks)."""
    out, cur, buf, fence = {}, None, [], None
    marker = "#" * level + " "
    for line in body.split("\n"):
        s = line.strip()
        if fence:
            if s.startswith(fence):
                fence = None
            buf.append(line)
            continue
        if s.startswith("~~~") or s.startswith("```"):
            fence = s[:3]
            buf.append(line)
            continue
        if line.startswith(marker) and not line.startswith(marker + "#"):
            if cur is not None:
                out[cur] = "\n".join(buf).strip("\n")
            cur, buf = line[len(marker):].strip(), []
        else:
            buf.append(line)
    if cur is not None:
        out[cur] = "\n".join(buf).strip("\n")
    return out


# A change's red and green block, written by tools/law_diff.py. Its lines start with a space, -, + or @,
# so only the closing fence can start with a backtick.
EDIT_RE = re.compile(r"(?m)^Edit:[ \t]*\n```diff[ \t]*\n((?:[ +@-].*\n)*)```[ \t]*\n(?:[ \t]*\n)*")


def parse_changes(changes_text):
    """Parse `### Change N: title` blocks. Returns list of dicts and a list of errors."""
    changes, errors = [], []
    blocks = re.split(r"(?m)^### ", changes_text)
    for blk in blocks[1:]:
        edit = EDIT_RE.search(blk)
        blk = EDIT_RE.sub("", blk)   # generated from Before and After: never read as the change itself
        title, _, rest = blk.partition("\n")
        ch = {"title": title.strip(), "section": None, "action": None, "before": None, "after": None, "why": None, "placement": None,
              "edit": edit.group(1).rstrip("\n") if edit else None}
        lines = rest.split("\n")
        i = 0
        while i < len(lines):
            line = lines[i]
            m = re.match(r"^\s*(?:[-*]\s*)?(Section|Action|Placement)\s*:\s*(.+?)\s*$", line)
            if m:
                ch[m.group(1).lower()] = m.group(2).strip("` ")
                i += 1
                continue
            m = re.match(r"^\s*(?:\*\*)?(Before|After)(?:\*\*)?\s*:?\s*(?:\*\*)?\s*$", line)
            if m:
                which = m.group(1).lower()
                j = i + 1
                while j < len(lines) and not lines[j].strip():
                    j += 1
                if j < len(lines) and lines[j].strip().startswith("~~~"):
                    k = j + 1
                    buf = []
                    while k < len(lines) and not lines[k].strip().startswith("~~~"):
                        buf.append(lines[k])
                        k += 1
                    if k >= len(lines):
                        errors.append(f"{ch['title']}: {m.group(1)} block has no closing ~~~")
                    ch[which] = "\n".join(buf)
                    i = k + 1
                    continue
                errors.append(f"{ch['title']}: {m.group(1)}: must be followed by a ~~~ fenced block")
                i = j
                continue
            m = re.match(r"^\s*(?:\*\*)?Why(?:\*\*)?\s*:?\s*(?:\*\*)?\s*(.*)$", line)
            if m:
                why = [m.group(1)]
                k = i + 1
                while k < len(lines) and not re.match(r"^\s*(?:[-*]\s*)?(Section|Action|Placement|Before|After)\b", lines[k]):
                    why.append(lines[k])
                    k += 1
                ch["why"] = "\n".join(why).strip()
                i = k
                continue
            i += 1
        changes.append(ch)
    return changes, errors


def list_files(root, sub, suffix):
    base = os.path.join(root, sub)
    out = []
    if not os.path.isdir(base):
        return out
    if os.path.islink(base):
        return out
    for dirpath, _, files in os.walk(base):
        for f in files:
            if os.path.islink(os.path.join(dirpath, f)):
                continue  # a link could point outside the repo; check.py reports it
            if f.endswith(suffix) and f.upper() not in ("README.MD",):
                out.append(os.path.relpath(os.path.join(dirpath, f), root).replace(os.sep, "/"))
    return sorted(out)


def load_proposals(root, registry=paths.ROOT):
    """{proposal id: {id, path, fm, body}} for every proposal in the checkout at root. Place folders
    come from registry's places list: the tools' own checkout (in CI, main, never the pull request)."""
    out = {}
    for rel in paths.proposal_files(root, registry):
        try:
            fm, body = split_front_matter(read(os.path.join(root, rel)))
        except ValueError:
            continue
        if fm is None:
            continue
        pid = paths.classify(rel, registry)[1]["id"]
        out[pid] = {"id": pid, "path": rel, "fm": fm, "body": body}
    return out


def vote_file(rel):
    """The account a vote file belongs to, or None."""
    m = VOTE_RE.fullmatch(rel)
    return m.group("login") if m else None


def vote_entries(data, lst):
    """The well-formed {id, why} entries of one list in a vote file, first mention only."""
    out = data.get(lst) if isinstance(data.get(lst), list) else []
    return [e for e in out if isinstance(e, dict) and isinstance(e.get("id"), str) and isinstance(e.get("why"), str)]


def load_votes(root):
    """Every vote file, as {account: data} with the path attached. Files that aren't valid JSON
    objects are skipped (check.py reports them)."""
    out = {}
    for rel in list_files(root, "votes", ".json"):
        acct = vote_file(rel)
        if not acct:
            continue
        try:
            data = json.loads(read(os.path.join(root, rel)))
        except ValueError:
            continue
        if isinstance(data, dict):
            data["_account"], data["_path"] = acct, rel
            out[acct] = data
    return out
