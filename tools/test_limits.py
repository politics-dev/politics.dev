#!/usr/bin/env python3
"""Tests for the flood brake on automatic merging (tools/limits.py) and how merge.yml uses it.

  python3 tools/test_limits.py
"""
import datetime
import json
import os
import subprocess
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import limits  # noqa: E402

NOW = datetime.datetime(2027, 1, 2, 12, 0, tzinfo=datetime.timezone.utc)


def pr(login, hours_ago, merged=True):
    at = (NOW - datetime.timedelta(hours=hours_ago)).strftime("%Y-%m-%dT%H:%M:%SZ")
    return {"user": {"login": login}, "merged_at": at if merged else None}


class Limits(unittest.TestCase):
    def waits(self, closed, author="octocat", proposals=1, **kw):
        return bool(limits.verdict(closed, author, proposals, NOW, **kw))

    def test_an_ordinary_day_merges(self):
        self.assertFalse(self.waits([]))
        self.assertFalse(self.waits([pr("octocat", 1)] * 9 + [pr(f"u{i}", 2) for i in range(90)]))

    def test_big_pull_request(self):
        self.assertFalse(self.waits([], proposals=50))
        self.assertTrue(self.waits([], proposals=51))

    def test_one_account(self):
        self.assertTrue(self.waits([pr("OctoCat", 1)] * 10))
        self.assertFalse(self.waits([pr("OctoCat", 1)] * 10, author="someone-else"))

    def test_many_accounts(self):
        self.assertTrue(self.waits([pr(f"bot{i}", 3) for i in range(100)]))

    def test_old_and_unmerged_do_not_count(self):
        self.assertFalse(self.waits([pr("octocat", 25)] * 200 + [pr("octocat", 1, merged=False)] * 200))

    def test_a_list_cut_short_waits(self):
        self.assertTrue(self.waits([], partial=True))

    def test_deleted_account(self):
        self.assertFalse(self.waits([{"user": None, "merged_at": "2027-01-02T11:00:00Z"}]))

    def test_cli(self):
        def run(rows, *more):
            return subprocess.run([sys.executable, "-I", os.path.join(HERE, "limits.py"), "--author", "octocat", "--proposals",
                                   "1", "--now", "2027-01-02T12:00:00Z", *more], capture_output=True, text=True,
                                  input="".join(json.dumps(r) + "\n" for r in rows))
        self.assertEqual(run([pr("octocat", 1)]).returncode, 0)
        r = run([pr("octocat", 1)] * 10)
        self.assertEqual(r.returncode, 1, r.stderr)
        self.assertIn("Waits for a maintainer", r.stdout)
        self.assertEqual(run([], "--partial").returncode, 1)

    def test_merge_asks_before_it_merges(self):
        with open(os.path.join(os.path.dirname(HERE), ".github", "workflows", "merge.yml"), encoding="utf-8") as f:
            text = f.read()
        self.assertIn("python3 -I trusted/tools/limits.py", text)
        self.assertLess(text.index("trusted/tools/limits.py"), text.index("/merge\" -f merge_method"))


if __name__ == "__main__":
    unittest.main(verbosity=1)
