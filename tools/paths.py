#!/usr/bin/env python3
"""Where things live in the repo, and what kind of file each path is.

Every tool asks this module instead of matching paths itself, so the check, the auto-merge
rule and the other tools can't drift apart. It reads only the standard library and the places
and codes lists in data/registry/ (places.tsv, codes.tsv).

Kinds of path:
  proposal    a proposal a contributor may add
  vote        one account's vote file, votes/<login>.json
  generated   written by the nightly job; nobody edits it by hand
  invalid     inside a contribution area, but not a valid proposal or vote file name
  maintainer  everything else: only maintainers change it

The layout is Atlas+: every place has a folder under united-states/ (data/registry/places.tsv
gives it), its laws sit in <place>/laws/<code>/ (data/registry/codes.tsv), its proposals in
<place>/proposals/, and the top-level proposals/ holds the generated board only. Build paths with
place_folder() and code_dir() below; never by hand.

CLI (used by .github/workflows/merge.yml, which runs this file from main, never from a PR):
  python3 tools/paths.py classify < paths.txt
  python3 tools/paths.py merge-ok --author <login> < files.txt   # lines: "<status> <path>"
"""
import datetime
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NATION = "united-states"   # the top place folder; every place, law and proposal sits under it
PLACES_TSV = os.path.join("data", "registry", "places.tsv")
CODES_TSV = os.path.join("data", "registry", "codes.tsv")
INDEX_JSON = os.path.join("data", "registry", "index.json")
SPARSE_TXT = os.path.join("data", "sparse-checkout.txt")
BLOCKED_TSV = os.path.join("data", "registry", "blocked.tsv")

DATE = r"\d{4}-\d{2}-\d{2}"
SLUG = r"[a-z0-9][a-z0-9-]{2,59}"
LOGIN = r"[a-z0-9][a-z0-9-]{0,38}"
PROPOSAL_NAME = rf"(?P<date>{DATE})-(?P<slug>{SLUG})\.md"
# re.ASCII: \d must not match other scripts' digits. fullmatch: "$" would also match before a final newline.
PROPOSAL_RE = re.compile(rf"(?P<folder>united-states(?:/[a-z0-9-]+)*)/proposals/{PROPOSAL_NAME}", re.ASCII)
VOTE_RE = re.compile(rf"votes/(?P<login>{LOGIN})\.json", re.ASCII)
BY_PROPOSAL_DIR = "votes/_by-proposal"
BOARD_RE = re.compile(r"proposals/(?:README\.md|leaderboard\.json|[a-z-]+\.md)", re.ASCII)
BOARD_DIR = "proposals"   # generated: README.md (the leaderboard), leaderboard.json, one page per state

# Characters that never belong in a path: control characters (a newline could pose as two lines),
# backslashes, and the zero-width or direction-changing ones that hide text from a reader.
BAD_CHAR_RE = re.compile("[\x00-\x1f\x7f\\\\\u200b-\u200f\u202a-\u202e\u2060-\u2064\u2066-\u2069\ufeff]")

_folders = {}   # registry root -> {folder: place id}
_codes = {}     # registry root -> {code id: row}


def _tsv(path):
    with open(path, encoding="utf-8") as f:
        head = f.readline().rstrip("\n").split("\t")
        return [dict(zip(head, line.rstrip("\n").split("\t"))) for line in f if line.strip()]


def place_folders(root=ROOT):
    """{folder: place id} for every place in the registry of the checkout at root. The default is
    the checkout this file is in: in CI that is main, never the pull request."""
    if root not in _folders:
        _folders[root] = {r["folder"]: r["id"] for r in _tsv(os.path.join(root, PLACES_TSV))}
    return _folders[root]


def place_folder(pid, root=ROOT):
    """The folder of a place id (us-nj-cherry-hill -> united-states/states/new-jersey/.../cherry-hill), or None."""
    for folder, p in place_folders(root).items():
        if p == pid:
            return folder
    return None


def codes(root=ROOT):
    """{code id: row} for every code of law in data/registry/codes.tsv (row["folder"] is where it lives)."""
    if root not in _codes:
        _codes[root] = {r["code"]: r for r in _tsv(os.path.join(root, CODES_TSV))}
    return _codes[root]


def code_dir(code, root=ROOT):
    """The folder for a code id or a part of one: us/usc -> united-states/laws/usc,
    us/usc/42 -> united-states/laws/usc/42, us-nj-newark/code -> .../newark/laws/city-code-locus."""
    if not code or malformed(code):
        return None
    reg = codes(root)
    parts = code.split("/")
    for i in range(len(parts), 0, -1):
        base = "/".join(parts[:i])
        if base in reg:
            return "/".join([reg[base]["folder"]] + parts[i:])
    return None


def state_topic_page(folder, slug):
    """The page that lists every town in a state (its folder) with sections on one topic of data/topics.json."""
    return f"{folder}/topics/{slug}.md"


def blocked_accounts(root=ROOT):
    """Logins a maintainer blocked in data/registry/blocked.tsv (lowercase)."""
    path = os.path.join(root, BLOCKED_TSV)
    if not os.path.exists(path):
        return set()
    with open(path, encoding="utf-8") as f:
        rows = [line.rstrip("\n").split("\t") for line in f]
    return {r[0].strip().lower() for r in rows[1:] if r and r[0].strip()}


def malformed(rel):
    """Why a path can't be a repo path at all, or None."""
    if not rel or rel != rel.strip():
        return "empty, or starts or ends with a space"
    if BAD_CHAR_RE.search(rel):
        return "contains a control, hidden or backslash character"
    if rel.startswith("/") or rel.endswith("/") or "//" in rel:
        return "is not a plain relative path"
    if any(seg in (".", "..") for seg in rel.split("/")):
        return "contains . or .. segments"
    return None


def real_date(d):
    try:
        datetime.date.fromisoformat(d)
        return "2020-01-01" <= d <= "2099-12-31"
    except ValueError:
        return False


def in_contribution_area(rel):
    top = rel.split("/", 1)[0]
    if top in ("votes", "proposals"):
        return True
    if top == NATION:
        return "/proposals/" in rel or rel.endswith("/proposals")
    return False


def classify(rel, root=ROOT):
    """(kind, info). info holds id/date/slug/place for proposals, login for votes, or a reason."""
    why = malformed(rel)
    if why:
        return "invalid", {"reason": f"the path {why}"}
    if rel.startswith(BY_PROPOSAL_DIR + "/"):
        return "generated", {}
    m = VOTE_RE.fullmatch(rel)
    if m:
        return "vote", {"login": m.group("login")}
    if rel == "votes/README.md":
        return "maintainer", {}
    m = PROPOSAL_RE.fullmatch(rel)
    if m and not real_date(m.group("date")):
        return "invalid", {"reason": f"{m.group('date')} is not a real date"}
    if m:
        place = place_folders(root).get(m.group("folder"))
        if not place:
            return "invalid", {"reason": f"`{m.group('folder')}` is not a place folder in {PLACES_TSV}"}
        stem = f"{m.group('date')}-{m.group('slug')}"
        return "proposal", {"id": f"{place}/{stem}", "date": m.group("date"), "slug": m.group("slug"),
                            "place": place}
    if BOARD_RE.fullmatch(rel):
        return "generated", {}
    if in_contribution_area(rel):
        if rel.split("/", 1)[0] == "votes":
            return "invalid", {"reason": "a vote file is votes/<your-github-username-lowercase>.json"}
        if rel.split("/", 1)[0] == "proposals":
            return "invalid", {"reason": "the top-level proposals/ folder is the generated board; a proposal goes "
                                         "in its place's folder, <place folder>/proposals/YYYY-MM-DD-short-slug.md"}
        return "invalid", {"reason": "a proposal file is <place folder>/proposals/YYYY-MM-DD-short-slug.md "
                                     "(lowercase letters, digits, hyphens)"}
    return "maintainer", {}


def has_link(root, rel):
    """True if the path, or any folder on the way to it, is a symbolic link."""
    parts = rel.split("/")
    return any(os.path.islink(os.path.join(root, *parts[:i])) for i in range(1, len(parts) + 1))


def proposal_files(root=ROOT, registry=ROOT):
    """Every proposal file in the checkout at root, as repo-relative paths, looking in the place
    folders of registry's places list. Links are left out: a link in a pull request could point at
    a file outside it (check.py reports them)."""
    dirs = [f + "/proposals" for f in sorted(place_folders(registry))]
    out = []
    for d in dirs:
        full = os.path.join(root, d)
        if not os.path.isdir(full):
            continue
        for name in sorted(os.listdir(full)):
            rel = f"{d}/{name}"
            if classify(rel, registry)[0] == "proposal" and not has_link(root, rel):
                out.append(rel)
    return out


def contribution_files(root=ROOT, registry=ROOT):
    """Every file inside a contribution area (for the local check, which must see stray files too)."""
    dirs = ["votes", BOARD_DIR] + [f + "/proposals" for f in sorted(place_folders(registry))]
    out = []
    for d in dirs:
        full = os.path.join(root, d)
        if not os.path.isdir(full):
            continue
        for dirpath, dirnames, filenames in os.walk(full):
            reld = os.path.relpath(dirpath, root).replace(os.sep, "/")
            if reld == BY_PROPOSAL_DIR or reld.startswith(BY_PROPOSAL_DIR + "/"):
                dirnames[:] = []
                continue
            for n in sorted(filenames + [x for x in dirnames if os.path.islink(os.path.join(dirpath, x))]):
                out.append(f"{reld}/{n}")
    return out


def merge_verdict(lines, author, root=ROOT):
    """(ok, reasons) for auto-merging a pull request. lines are "<status> <path>" from the PR's file list.
    Auto-merge only when every file is a new proposal or the author's own vote file."""
    author = (author or "").lower()
    reasons = []
    if not lines:
        reasons.append("no files")
    if author in blocked_accounts(root):
        reasons.append(f"{author} is blocked ({BLOCKED_TSV})")
    for line in lines:
        status, _, rel = line.partition(" ")
        kind, info = classify(rel, root)
        if kind == "proposal":
            if status != "added":
                reasons.append(f"{rel}: proposals are only added; changing one needs a maintainer")
        elif kind == "vote":
            if info["login"] != author:
                reasons.append(f"{rel}: not the author's own vote file")
            elif status not in ("added", "modified"):
                reasons.append(f"{rel}: vote files are added or changed, not {status}")
        else:
            reasons.append(f"{rel}: {kind} file")
    return not reasons, reasons


def main(argv):
    if len(argv) < 2 or argv[1] not in ("classify", "merge-ok"):
        print(__doc__)
        return 2
    data = sys.stdin.read()
    lines = data.split("\n")
    if lines and lines[-1] == "":
        lines.pop()
    if argv[1] == "classify":
        for rel in lines:
            kind, info = classify(rel)
            print(f"{kind}\t{rel}\t{info.get('id') or info.get('login') or info.get('reason') or ''}")
        return 0
    author = argv[argv.index("--author") + 1] if "--author" in argv else ""
    ok, reasons = merge_verdict(lines, author)
    for r in reasons:
        print(r)
    print("auto-merge: yes" if ok else "auto-merge: no")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
