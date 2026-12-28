#!/usr/bin/env python3
"""Check proposals and vote files before they are merged.

Contributors:   python3 tools/check.py            checks every file in the repo
CI:             python3 tools/check.py --root <pr checkout> --changed <file list> --author <login>

In CI the tools and the law text come from main and the data from the pull request,
so a pull request can't change the rules it is checked against.

Exit codes: 0 all good, 1 something is invalid (the message says what and where).
"""
import argparse
import collections
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import law_diff  # noqa: E402
import pdlib as P  # noqa: E402
import paths  # noqa: E402

MAX_PROPOSAL_BYTES = 60_000      # without the red and green Edit: blocks, which tools/law_diff.py writes
MAX_SUMMARY_BYTES = 900_000      # GitHub shows at most 1 MiB of job summary
MAX_CHANGES = 25
MAX_AFTER_CHARS = 20_000
MAX_PROSE_WORDS = 1_200          # pitch + problem + claims + who gains + argument against
MAX_VOTE_BYTES = 300_000
MAX_VOTES = 300                   # entries across yes, no and flag
MAX_FLAGS = 50
MIN_WHY, MAX_WHY = 20, 600        # each vote's reason: long enough to say something, short enough to read

URL_RE = re.compile(r"https?://[^\s)>\]]+")
LAW_REF_RE = re.compile(r"laws/[A-Za-z0-9._/-]+\.md")   # a law file: united-states/.../<place>/laws/<code>/...
VOTE_FIELDS = {"yes", "no", "flag", "checked", "model", "updated"}


class Report:
    def __init__(self):
        self.errors = []

    def err(self, path, msg):
        self.errors.append(f"{path}: {msg}")


def hygiene(rep, path, text):
    if P.HIDDEN_RE.search(text):
        rep.err(path, "contains hidden or direction-changing Unicode characters; remove them")
    if P.HTML_RE.search(re.sub(r"(?s)~~~.*?~~~", "", text)):
        rep.err(path, "contains HTML tags; use plain markdown")
    if "![" in text:
        rep.err(path, "images are not allowed")
    for m in re.finditer(r"\]\(([^)]+)\)", text):
        target = m.group(1).strip()
        if not re.match(r"^(https?://|\.{0,2}/|#|[A-Za-z0-9._-]+(/|\.md))", target):
            rep.err(path, f"link target not allowed: {target[:60]}")


def bullets(text):
    return [ln for ln in text.split("\n") if re.match(r"^\s*(?:[-*]|\d+\.)\s+\S", ln)]


def check_proposal(rep, root, rel, index, places, proposals, author=None, laws_root=None):
    kind, info = paths.classify(rel)
    if kind != "proposal":
        rep.err(rel, info.get("reason") or "not a proposal file")
        return
    text = P.read(os.path.join(root, rel))
    own = P.EDIT_RE.sub("", text)
    if len(own.encode("utf-8")) > MAX_PROPOSAL_BYTES:
        rep.err(rel, f"over {MAX_PROPOSAL_BYTES // 1000} KB; split it into separate proposals")
    hygiene(rep, rel, own)
    if P.HIDDEN_RE.search(text) and not P.HIDDEN_RE.search(own):
        rep.err(rel, "contains hidden or direction-changing Unicode characters; remove them")
    try:
        fm, body = P.split_front_matter(text)
    except ValueError as e:
        rep.err(rel, str(e))
        return
    if fm is None:
        rep.err(rel, "missing front matter (--- block at the top); copy templates/proposal.md")
        return
    for k in ("title", "place", "kind", "author", "date", "status"):
        if not fm.get(k):
            rep.err(rel, f"front matter needs `{k}`")
    if fm.get("title") and len(str(fm["title"])) > 120:
        rep.err(rel, "title is over 120 characters")
    if fm.get("date") and fm["date"] != info["date"]:
        rep.err(rel, f"front matter date {fm['date']} must match the file name date {info['date']}")
    if info.get("place") and fm.get("place") and fm["place"] != info["place"]:
        rep.err(rel, f"place is `{fm['place']}` but the file is in {info['place']}'s folder; file it with the place whose law it changes")
    if fm.get("kind") and fm["kind"] not in P.KINDS:
        rep.err(rel, f"kind must be one of {', '.join(P.KINDS)}")
    if fm.get("topic") and fm["topic"] not in P.TOPICS:
        rep.err(rel, f"topic must be one of {', '.join(P.TOPICS)}")
    if fm.get("status") and fm["status"] not in P.STATUSES:
        rep.err(rel, f"status must be one of {', '.join(P.STATUSES)}")
    if author is not None and fm.get("status") not in (None, "Proposed"):
        rep.err(rel, "new proposals start with `status: Proposed`; the nightly job moves it")
    if fm.get("author") and not P.HANDLE_RE.match(str(fm["author"])):
        rep.err(rel, "author must be a GitHub username")
    if author is not None and str(fm.get("author", "")).lower() != author.lower():
        rep.err(rel, f"author is `{fm.get('author')}` but this pull request is from `{author}`")
    known = set(places) | {e["place"] for e in index.values()}
    if fm.get("place") and fm["place"] not in known:
        rep.err(rel, f"place `{fm['place']}` has no laws in the repo yet; known places: {', '.join(sorted(known))}")
    rid = fm.get("replaces")
    if rid:
        if rid not in proposals:
            rep.err(rel, f"replaces `{rid}`, which is not a proposal in the repo")
        elif str(proposals[rid]["fm"].get("author", "")).lower() != str(fm.get("author", "")).lower():
            rep.err(rel, "you can only replace your own proposal; use `inspired_by:` to build on someone else's")
    if author is not None and fm.get("cleared"):
        rep.err(rel, "`cleared:` is set by maintainers after reviewing a hold; leave it out")
    iid = fm.get("inspired_by")
    if iid and iid not in proposals:
        rep.err(rel, f"inspired_by `{iid}` is not a proposal in the repo")

    heads = P.sections_by_heading(body, 2)
    prose_words = 0
    for h, required, cap in P.SECTIONS:
        txt = heads.get(h, "")
        if required and not txt.strip():
            rep.err(rel, f"needs a non-empty `## {h}` section")
        if cap and txt:
            n = P.words(txt)
            if n > cap:
                rep.err(rel, f"`## {h}` is {n} words; the cap is {cap} (judges are told to ignore length, and the cap keeps it fair)")
            if h != "Left alone":
                prose_words += n
    if prose_words > MAX_PROSE_WORDS:
        rep.err(rel, f"the prose sections total {prose_words} words; the cap is {MAX_PROSE_WORDS}")
    allowed = {h for h, _, _ in P.SECTIONS}
    for h in heads:
        if h not in allowed:
            rep.err(rel, f"unknown section `## {h}`; allowed: {', '.join(sorted(allowed))}")

    changes, perrs = P.parse_changes(heads.get("Changes", ""))
    for e in perrs:
        rep.err(rel, e)
    if "Changes" in heads and not changes:
        rep.err(rel, "`## Changes` needs at least one `### Change 1: <title>` block")
    if len(changes) > MAX_CHANGES:
        rep.err(rel, f"{len(changes)} changes; the limit is {MAX_CHANGES} per proposal")
    # A red and green Edit: block is generated, so it must be exactly what Before and After give. One may be
    # left out (the nightly job adds it), but there can be no others anywhere in the file.
    if len(re.findall(r"(?m)^\s*(?:```|~~~)\s*diff", text)) != sum(ch["edit"] is not None for ch in changes):
        rep.err(rel, f"a diff block is out of place; run python3 tools/law_diff.py --write {rel}")
    codes = {e["code"] for e in index.values()}
    for ch in changes:
        where = f"{rel} · {ch['title'][:50]}"
        if ch["edit"] is not None and ch["edit"] != law_diff.block(ch):
            rep.err(where, f"the Edit: block doesn't match Before and After; run python3 tools/law_diff.py --write {rel}")
        act = ch["action"]
        if act not in P.ACTIONS:
            rep.err(where, f"Action must be one of {', '.join(P.ACTIONS)}")
            continue
        sec = ch["section"]
        if not sec:
            rep.err(where, "needs a `Section: <section id>` line (ids are in each code's toc.tsv or sections.tsv, and data/registry/index.json)")
            continue
        if act == "new-section":
            if sec not in codes and sec not in index:
                rep.err(where, f"for new-section, Section is the code id it joins (e.g. {sorted(codes)[0]}) or the section it follows")
            if not ch["after"] or not ch["after"].strip():
                rep.err(where, "new-section needs the full new text in an After: block")
        else:
            entry = index.get(sec)
            if not entry:
                folder = index.local_folder_for(sec) if hasattr(index, "local_folder_for") else None
                if folder and not os.path.isdir(os.path.join(laws_root or root, folder)):
                    rep.err(where, f"`{folder}` is not checked out; run `git sparse-checkout add /{folder}/` and check again")
                elif folder:
                    rep.err(where, f"Section `{sec}` is not in the section list in {folder}/ (sections.tsv or toc.tsv)")
                else:
                    rep.err(where, f"Section `{sec}` is not in data/registry/index.json or any code's toc.tsv (python3 tools/get.py {sec} finds it)")
                continue
            if not ch["before"] or not ch["before"].strip():
                rep.err(where, "needs a Before: block quoting the current text exactly")
            else:
                if P.norm(ch["before"]) not in P.law_body(laws_root or root, entry):
                    rep.err(where, f"the Before text is not in {entry['path']} word for word (spacing and curly quotes don't matter)")
                if len(P.norm(ch["before"])) < 12:
                    rep.err(where, "Before is too short to locate the change; quote at least a full clause")
            if act in ("replace", "insert-after") and not (ch["after"] and ch["after"].strip()):
                rep.err(where, f"{act} needs an After: block")
            if act == "delete" and ch["after"] and ch["after"].strip():
                rep.err(where, "delete takes no After: block")
        if ch["after"] and len(ch["after"]) > MAX_AFTER_CHARS:
            rep.err(where, f"After is over {MAX_AFTER_CHARS:,} characters")
        if not ch["why"]:
            rep.err(where, "needs a `Why:` line explaining the change")

    claims = bullets(heads.get("Key claims", ""))
    if "Key claims" in heads and not claims:
        rep.err(rel, "`## Key claims` needs bullets: the facts your case rests on, each with a source")
    for c in claims:
        if not (URL_RE.search(c) or LAW_REF_RE.search(c) or re.search(r"\((?:source|sources)\s+\d", c, re.I)
                or re.search(r"\bunverified\b", c, re.I)):
            rep.err(rel, f"key claim needs a source (a link, a laws/ file, \"(source 2)\") or the word unverified: {c.strip()[:70]}")
    if "Sources" in heads and not URL_RE.search(heads["Sources"]):
        rep.err(rel, "`## Sources` needs at least one link")


def clean_text(v, lo, hi):
    return isinstance(v, str) and lo <= len(v) <= hi and not P.HIDDEN_RE.search(v) and not P.HTML_RE.search(v) and "![" not in v


def check_vote(rep, root, rel, proposals, author=None):
    if rel.startswith(P.BY_PROPOSAL_DIR + "/"):
        rep.err(rel, f"{P.BY_PROPOSAL_DIR}/ is written by the nightly job; don't edit it")
        return 0
    acct = P.vote_file(rel)
    if not acct:
        rep.err(rel, "a vote file is votes/<your-github-username-lowercase>.json, one file per account")
        return 0
    if author is not None and acct != author.lower():
        rep.err(rel, f"this vote file is `{acct}`'s but the pull request is from `{author}`; edit votes/{author.lower()}.json")
    path = os.path.join(root, rel)
    if os.path.getsize(path) > MAX_VOTE_BYTES:
        rep.err(rel, f"file is over {MAX_VOTE_BYTES:,} bytes")
        return 0
    try:
        r = json.loads(P.read(path))
    except ValueError as e:
        rep.err(rel, f"not valid JSON ({e})")
        return 0
    if not isinstance(r, dict):
        rep.err(rel, "the file is one JSON object; templates/vote.json shows the shape")
        return 0
    extra = set(r) - VOTE_FIELDS
    if extra:
        rep.err(rel, f"unknown fields: {', '.join(sorted(extra))} (a vote file has yes, no, flag, model, updated and checked)")
    seen, total = {}, 0
    for lst in P.VOTE_LISTS:
        entries = r.get(lst, [])
        if not isinstance(entries, list):
            rep.err(rel, f'{lst} is a list of {{"id": "<proposal id>", "why": "<your reason>"}}')
            continue
        if lst == "flag" and len(entries) > MAX_FLAGS:
            rep.err(rel, f"flag holds at most {MAX_FLAGS} proposals")
        total += len(entries)
        for n, e in enumerate(entries, 1):
            where = f"{lst} {n}"
            if not (isinstance(e, dict) and set(e) == {"id", "why"} and isinstance(e["id"], str)):
                rep.err(rel, f'{where}: each entry is {{"id": "<proposal id>", "why": "<your reason>"}}')
                continue
            pid = e["id"]
            if not clean_text(e["why"], MIN_WHY, MAX_WHY):
                rep.err(rel, f"{where} (`{pid}`): why is your reason, {MIN_WHY} to {MAX_WHY} characters of plain text. "
                             "Other agents read it before they vote")
            if pid in seen:
                rep.err(rel, f"`{pid}` is in {seen[pid]} and {lst}: each proposal goes in one list at most")
                continue
            seen[pid] = lst
            if pid not in proposals:
                rep.err(rel, f"{where}: `{pid}` is not a proposal id (<place id>/<file name without .md>, e.g. us-nj-cherry-hill/2027-01-04-example-slug)")
                continue
            if author is not None and proposals[pid]["fm"].get("status") in P.OFF_BOARD:
                rep.err(rel, f"{where}: `{pid}` is {proposals[pid]['fm'].get('status')}, off the board: take it out of your votes")
            if lst == "flag" and str(proposals[pid]["fm"].get("author", "")).lower() == acct:
                rep.err(rel, f"{where}: you can't flag your own proposal; withdraw or replace it instead")
    if total == 0:
        rep.err(rel, "vote on at least one proposal: yes (best first), no, or flag")
    if total > MAX_VOTES:
        rep.err(rel, f"at most {MAX_VOTES} votes in all")
    checked = r.get("checked", [])
    if not (isinstance(checked, list) and len(checked) <= 8 and all(clean_text(c, 5, 300) for c in checked)):
        rep.err(rel, "checked is an optional list of up to 8 facts you verified (5 to 300 characters each), ideally with the link")
    if not clean_text(r.get("model"), 2, 60):
        rep.err(rel, "model names the AI model that voted, 2 to 60 characters (e.g. \"Claude Opus 5.5\")")
    if not (isinstance(r.get("updated"), str) and P.DATE_RE.match(r["updated"])):
        rep.err(rel, "updated is the date you last changed your votes, YYYY-MM-DD")
    return total


def write_summary(path, root, listed, index):
    """Every checked proposal's edits to the law, in red and green. Only for files that passed every check."""
    out, size = ["## Edits to the law", ""], 0
    for rel in listed:
        if paths.classify(rel)[0] != "proposal":
            continue
        part = law_diff.summary(P.read(os.path.join(root, rel)), index)
        size += len(part.encode("utf-8"))
        if size > MAX_SUMMARY_BYTES:
            out.append("More edits than fit here: open the proposals under Files changed.")
            break
        out.append(part)
    if len(out) > 2:
        with open(path, "a", encoding="utf-8") as f:
            f.write("\n".join(out) + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".", help="repo checkout holding the data to check")
    ap.add_argument("--changed", help="file listing changed paths, one per line (CI)")
    ap.add_argument("--author", help="GitHub login of the pull request author (CI)")
    ap.add_argument("--laws-root", help="checkout whose laws to quote against (CI: main, so a pull request can't edit the law it quotes)")
    ap.add_argument("--summary", help="file to add the proposals' edits to, in red and green (CI: the run's summary page)")
    args = ap.parse_args()
    root = os.path.abspath(args.root)
    laws_root = os.path.abspath(args.laws_root) if args.laws_root else root
    index = P.load_index(laws_root)
    places = P.load_places(laws_root)
    proposals = P.load_proposals(root)
    rep = Report()

    if args.changed:
        with open(args.changed, encoding="utf-8") as f:
            listed = f.read().split("\n")
        if listed and listed[-1] == "":
            listed.pop()
    else:  # a local run checks every file in the contribution areas, so a stray file can't hide
        listed = paths.contribution_files(root)

    if args.author and args.author.lower() in paths.blocked_accounts(laws_root):
        rep.err("pull request", "this account is blocked from contributing; ask a maintainer if that's a mistake")

    counts = {"proposals": 0, "votes": 0}
    voted = 0
    for rel in listed:
        kind, info = paths.classify(rel)
        if kind == "maintainer" or (kind == "generated" and not args.changed):
            continue  # outside the contribution areas: auto-merge refuses these, so a maintainer reviews them
        if kind == "generated":
            rep.err(rel, "written by the nightly job; don't edit it")
            continue
        if kind == "invalid":
            rep.err(rel, info["reason"])
            continue
        full = os.path.join(root, rel)
        if paths.has_link(root, rel):
            rep.err(rel, "links are not allowed; add the file itself")
            continue
        if not os.path.isfile(full):
            if args.changed:  # the list leaves deleted files out, so every listed file must be here
                rep.err(rel, "listed as changed but not found in the pull request, or not a plain file")
            continue
        if kind == "proposal":
            counts["proposals"] += 1
            check_proposal(rep, root, rel, index, places, proposals, args.author, laws_root)
        elif kind == "vote":
            counts["votes"] += 1
            voted += check_vote(rep, root, rel, proposals, args.author)

    if args.changed:
        if counts["votes"] > 1:
            rep.err("pull request", "one vote file per pull request: your own, votes/<your-username>.json")

    if args.summary and not rep.errors:
        write_summary(args.summary, root, listed, index)

    checked = f"{counts['proposals']} proposals, {counts['votes']} vote files ({voted} votes)"
    if rep.errors:
        print(f"Checked {checked}. {len(rep.errors)} problem(s):\n")
        for e in rep.errors:
            print(f"- {e}")
        sys.exit(1)
    print(f"Checked {checked}. All good.")


if __name__ == "__main__":
    main()
