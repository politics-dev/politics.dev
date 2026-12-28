#!/usr/bin/env python3
"""Show a proposal's edits to the law in red and green, the way a pull request shows an edit to a file.

  python3 tools/law_diff.py <proposal.md> ...           print the edits, ready to paste into a pull request
  python3 tools/law_diff.py --write <proposal.md> ...   write them into the proposal, one `Edit:` block per change

The edits come only from each change's Before: and After: text, so they can't say anything the change
doesn't. tools/check.py refuses an Edit: block that doesn't match, and the nightly job adds a missing one.
GitHub colours a ```diff block: lines starting with - are red, lines starting with + are green.
"""
import argparse
import difflib
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pdlib as P  # noqa: E402

WIDTH = 92            # GitHub doesn't wrap code blocks, so long paragraphs are wrapped here
MERGE_GAP = 12        # an unchanged run shorter than this many words, between two edits, joins them
AROUND = 5            # unchanged words shown on each side of an edit, on its red and green lines
KEEP = 2              # unchanged lines kept next to an edit when a long unchanged passage is cut
MAX_CELLS = 4_000_000  # above this many word pairs, show the whole passage as replaced
NL = "\n"
CUT = "@@ unchanged text left out @@"
ACTION = {"replace": "replace", "insert-after": "add after", "delete": "delete", "new-section": "new section"}


def tokens(text):
    """Words, with one NL between lines that hold text."""
    out = []
    for line in (text or "").split("\n"):
        ws = line.replace("```", "'''").split()   # a fence inside the law text would end the diff block
        if ws:
            out += ([NL] if out else []) + ws
    return out


def wrap(toks, sign):
    lines, cur, width = [], [], 0
    for t in toks + [NL]:
        if t == NL or (cur and width + 1 + len(t) > WIDTH):
            if cur:
                lines.append(f"{sign} {' '.join(cur)}")
            cur, width = [], 0
        if t != NL:
            width += len(t) + (1 if cur else 0)
            cur.append(t)
    return lines


def regions(a, b):
    """[(same, a words, b words)], alternating, with edits a few words apart joined."""
    if len(a) * len(b) > MAX_CELLS:
        return [(False, a, b)]
    out = []
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        same = tag == "equal"
        if out and not same and not out[-1][0]:
            out[-1] = (False, out[-1][1] + a[i1:i2], out[-1][2] + b[j1:j2])
        else:
            out.append((same, a[i1:i2], b[j1:j2]))
    k = 1
    while k < len(out) - 1:
        if out[k][0] and len(out[k][1]) < MERGE_GAP and NL not in out[k][1]:
            (_, a0, b0), (_, mid, _), (_, a2, b2) = out[k - 1:k + 2]
            out[k - 1:k + 2] = [(False, a0 + mid + a2, b0 + mid + b2)]
        else:
            k += 1
    # Move a few unchanged words onto the red and green lines, so an edit reads in its sentence.
    for k, (same, x, y) in enumerate(out):
        if same:
            continue
        for side in (-1, 1):
            n = k + side
            if not 0 <= n < len(out):
                continue
            words = out[n][1]
            line = words[::-1] if side < 0 else words
            line = line[:line.index(NL)] if NL in line else line   # never past the end of the paragraph
            take = len(line) if len(line) < 2 * AROUND else AROUND   # leave no scrap of two or three words behind
            if not take:
                continue
            if side < 0:
                moved, rest = words[-take:], words[:-take]
                x, y = moved + x, moved + y
            else:
                moved, rest = words[:take], words[take:]
                x, y = x + moved, y + moved
            out[n] = (True, rest, rest)
        out[k] = (False, x, y)
    return [r for r in out if r[1] or r[2]]


def diff_lines(change):
    act, before, after = change["action"], tokens(change["before"]), tokens(change["after"])
    if act == "new-section":
        parts = [(False, [], after)]
    elif act == "delete":
        parts = [(False, before, [])]
    elif act == "insert-after":
        parts = [(True, before, before), (False, [], after)]
    else:
        parts = regions(before, after)
    out = []
    for k, (same, x, y) in enumerate(parts):
        if not same:
            out += wrap(x, "-") + wrap(y, "+")
            continue
        lines = wrap(x, " ")
        head, tail = (KEEP if k else 0), (KEEP if k < len(parts) - 1 else 0)
        if len(lines) > head + tail + 1:
            lines = lines[:head] + [CUT] + lines[len(lines) - tail:]
        out += lines
    return out


def block(change):
    """The body of a change's ```diff block, or None when the change is too broken to show."""
    if change["action"] not in ACTION or not ((change["before"] or "").strip() or (change["after"] or "").strip()):
        return None
    return "\n".join(diff_lines(change)) or None


def changes_of(text):
    _, body = P.split_front_matter(text)
    raw = P.sections_by_heading(body, 2).get("Changes", "")
    return raw, P.parse_changes(raw)[0]


def with_edits(text):
    """The proposal with one up-to-date Edit: block in every change, above its Before: or After:."""
    raw, changes = changes_of(text)
    blocks = re.split(r"(?m)^(?=### )", raw)
    if not changes:
        return text
    out = blocks[:len(blocks) - len(changes)]
    for blk, ch in zip(blocks[len(out):], changes):
        blk, edit = P.EDIT_RE.sub("", blk), block(ch)
        m = re.search(r"(?m)^\s*(?:\*\*)?(?:Before|After)(?:\*\*)?\s*:?\s*(?:\*\*)?[ \t]*$", blk)
        if edit and m:
            at = m.start() + len(m.group(0)) - len(m.group(0).lstrip())
            blk = f"{blk[:at]}Edit:\n```diff\n{edit}\n```\n\n{blk[at:]}"
        out.append(blk)
    return text.replace(raw, "".join(out), 1)


def plain(s):
    """A title as plain text: no links, HTML, mentions or markdown."""
    return re.sub(r"([\\`*_\[\]<>|#~@])", r"\\\1", " ".join(str(s).split()))


def summary(text, index=None, level=3):
    """Every edit in a proposal as markdown, for a pull request or the check's summary."""
    fm, _ = P.split_front_matter(text)
    out = [f"{'#' * level} {plain((fm or {}).get('title', 'Proposal'))}", ""]
    for ch in changes_of(text)[1]:
        edit = block(ch)
        if not edit:
            continue
        entry = index.get(ch["section"]) if index and ch["section"] else None
        where = plain(entry["citation"] if entry and entry.get("citation") else ch["section"] or "")
        out += [f"**{plain(ch['title'])}** ({where}, {ACTION[ch['action']]})", "", "```diff", edit, "```", ""]
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="+", metavar="proposal.md")
    ap.add_argument("--write", action="store_true", help="write an Edit: block into every change")
    args = ap.parse_args()
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    index = None if args.write else P.load_index(root)
    for path in args.files:
        text = P.read(path)
        if args.write:
            new = with_edits(text)
            if new != text:
                with open(path, "w", encoding="utf-8") as f:
                    f.write(new)
            print(f"{path}: {'red and green edits written' if new != text else 'already up to date'}")
        else:
            print(summary(text, index))


if __name__ == "__main__":
    main()
