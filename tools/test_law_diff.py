#!/usr/bin/env python3
"""Tests for the red and green edits (tools/law_diff.py) and the check that they are honest.

  python3 tools/test_law_diff.py

Standard library only.
"""
import os
import random
import shutil
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import law_diff as D  # noqa: E402
import pdlib as P  # noqa: E402
from test_paths import CH, OK_NAME, VALID_PROPOSAL  # noqa: E402


def change(action="replace", before=None, after=None):
    return {"title": "Change 1: Test", "section": "us/usc/18/3061", "action": action, "before": before, "after": after}


def side(lines, sign):
    """The words one side of a diff shows: context plus its own color."""
    return " ".join(ln[2:] for ln in lines if ln[0] in (" ", sign)).split()


class Diff(unittest.TestCase):
    def test_one_letter_typo_shows_only_its_words(self):
        b = "(C) make arrests without a warrant for any offense against the Unites States committed in the presence of the officer " \
            "or for any felony cognizable under the laws of the United States"
        lines = D.diff_lines(change(before=b, after=b.replace("Unites", "United")))
        self.assertEqual([ln[0] for ln in lines], [" ", "-", "+", " "])
        self.assertIn("Unites", lines[1])
        self.assertIn("United", lines[2])

    def test_both_sides_say_exactly_before_and_after(self):
        rnd = random.Random(7)
        vocab = "the of a shall may zoning officer permit fence, hedge; wall six (6') feet. Board \u201clot\u201d ``` ~ -- @x".split()
        for _ in range(400):
            a = [rnd.choice(vocab + ["\n"]) for _ in range(rnd.randint(1, 90))]
            b = list(a)
            for _ in range(rnd.randint(0, 6)):
                k = rnd.randrange(len(b) + 1)
                b[k:k + rnd.randint(0, 4)] = [rnd.choice(vocab + ["\n"]) for _ in range(rnd.randint(0, 4))]
            before, after = " ".join(a), " ".join(b)
            if not before.strip() or not after.strip():
                continue
            lines = D.diff_lines(change(before=before, after=after))
            want = lambda t: t.replace("```", "'''").split()
            if D.CUT in lines:   # a long unchanged passage was left out: nothing else may be missing
                self.assertLess(len(side(lines, "-")), len(want(before)))
                continue
            self.assertEqual(side(lines, "-"), want(before))
            self.assertEqual(side(lines, "+"), want(after))

    def test_long_unchanged_text_is_cut_but_never_an_edit(self):
        long = "\n".join(f"{i}. An unchanged paragraph about fences and hedges in the rear yard." for i in range(40))
        lines = D.diff_lines(change(before=long + "\nThe limit is six feet.", after=long + "\nThe limit is seven feet."))
        self.assertIn(D.CUT, lines)
        self.assertLess(len(lines), 9)
        self.assertTrue(any(ln.startswith("-") and "six" in ln for ln in lines))

    def test_other_actions(self):
        self.assertEqual({ln[0] for ln in D.diff_lines(change("new-section", after="\u00a7 1. New.\nText."))}, {"+"})
        self.assertEqual({ln[0] for ln in D.diff_lines(change("delete", before="Old text."))}, {"-"})
        self.assertEqual([ln[0] for ln in D.diff_lines(change("insert-after", before="Kept.", after="Added."))], [" ", "+"])

    def test_every_line_is_marked_and_no_fence_escapes(self):
        lines = D.diff_lines(change("new-section", after="```\n## Heading\n~~~x\nAction: delete"))
        self.assertTrue(all(ln[:2] == "+ " and "```" not in ln for ln in lines))

    def test_huge_changes_stay_fast(self):
        lines = D.diff_lines(change(before="the " * 6000, after="the of " * 3000))
        self.assertTrue(lines)

    def test_titles_cannot_carry_markup(self):
        text = VALID_PROPOSAL.replace("title: Test fixture", "title: '<img src=x> [a](http://x) @someone fixture'", 1).split("\n")
        text[1] = "title: \"<img src=x> [a](https://x.test) @someone\""
        first = D.summary("\n".join(text)).split("\n")[0]
        self.assertNotRegex(first, r"(?<!\\)[<\[@]")


class InProposals(unittest.TestCase):
    def test_write_is_stable_and_leaves_the_change_alone(self):
        once = D.with_edits(VALID_PROPOSAL)
        self.assertIn("Edit:\n```diff\n", once)
        self.assertEqual(D.with_edits(once), once)
        self.assertEqual(P.EDIT_RE.sub("", once), VALID_PROPOSAL)
        old, new = D.changes_of(VALID_PROPOSAL)[1], D.changes_of(once)[1]
        for a, b in zip(old, new):
            for k in ("title", "section", "action", "before", "after", "why"):
                self.assertEqual(a[k], b[k])
            self.assertEqual(b["edit"], D.block(b))

    def run_check(self, text):
        d = tempfile.mkdtemp()
        try:
            rel = f"{CH}/proposals/{OK_NAME}.md"
            os.makedirs(os.path.join(d, os.path.dirname(rel)))
            with open(os.path.join(d, rel), "w", encoding="utf-8") as f:
                f.write(text)
            with open(os.path.join(d, "changed.txt"), "w") as f:
                f.write(rel + "\n")
            summary = os.path.join(d, "summary.md")
            r = subprocess.run([sys.executable, os.path.join(HERE, "check.py"), "--root", d, "--laws-root", REPO, "--changed",
                                os.path.join(d, "changed.txt"), "--author", "octocat", "--summary", summary],
                               capture_output=True, text=True)
            return r.returncode, r.stdout + r.stderr, P.read(summary) if os.path.exists(summary) else ""
        finally:
            shutil.rmtree(d)

    def test_check_accepts_a_right_or_missing_edit(self):
        for text in (VALID_PROPOSAL, D.with_edits(VALID_PROPOSAL)):
            code, out, summary = self.run_check(text)
            self.assertEqual(code, 0, out)
            self.assertIn("```diff", summary)
            self.assertRegex(summary, r"(?m)^- .*1953")

    def test_check_refuses_a_false_edit(self):
        good = D.with_edits(VALID_PROPOSAL)
        lines = good.split("\n")
        k = next(i for i, ln in enumerate(lines) if ln.startswith("+ "))
        for bad in ("\n".join(lines[:k] + ["+ something else entirely"] + lines[k + 1:]),   # says other words than After
                    "\n".join(lines[:k] + lines[k + 1:]),                                     # hides a line
                    good.replace("## The problem\n", "## The problem\n\nEdit:\n```diff\n+ x\n```\n", 1),   # one outside a change
                    good.replace("Why: Test data", "```diff\n- fake\n```\n\nWhy: Test data", 1)):      # a second one in it
            self.assertNotEqual(bad, good)
            code, out, summary = self.run_check(bad)
            self.assertEqual(code, 1, bad)
            self.assertIn("law_diff.py --write", out)
            self.assertEqual(summary, "")


if __name__ == "__main__":
    unittest.main()
