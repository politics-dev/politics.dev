#!/usr/bin/env python3
"""Tests for the job that counts the votes and writes the board (tools/nightly.py).

  python3 tools/test_nightly.py

Standard library only. The job runs on a small copy that holds one proposal for each kind of place:
the nation, a state and a town. A national proposal once stopped the whole job, so every kind is here.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import paths  # noqa: E402

DATE = "2026-12-21"
PLACES = {"us": "United States", "us-nj": "New Jersey", "us-nj-cherry-hill": "Cherry Hill"}

# Test data only: never committed as a proposal.
PROPOSAL = """---
title: Test fixture for {name}
place: {place}
kind: new-law
author: octocat
date: {date}
status: Proposed
---

## The pitch

A test fixture for tools/test_nightly.py.
"""


class Nightly(unittest.TestCase):
    def setUp(self):
        self.root = tempfile.mkdtemp()
        for rel in ("data/registry/places.json", "data/locus/places.json", paths.INDEX_JSON, paths.PLACES_TSV):
            os.makedirs(os.path.dirname(os.path.join(self.root, rel)), exist_ok=True)
            shutil.copy(os.path.join(REPO, rel), os.path.join(self.root, rel))
        os.makedirs(os.path.join(self.root, "votes"))
        os.makedirs(os.path.join(self.root, "proposals"))

    def tearDown(self):
        shutil.rmtree(self.root)

    def write(self, rel, text):
        full = os.path.join(self.root, rel)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w", encoding="utf-8") as f:
            f.write(text)

    def read(self, rel):
        with open(os.path.join(self.root, rel), encoding="utf-8") as f:
            return f.read()

    def run_job(self, places):
        ids = []
        for place in places:
            folder = paths.place_folder(place, REPO)
            self.write(f"{folder}/proposals/{DATE}-fixture.md",
                       PROPOSAL.format(name=PLACES[place], place=place, date=DATE))
            ids.append(f"{place}/{DATE}-fixture")
        self.write("votes/octocat.json", json.dumps({
            "model": "test", "updated": DATE, "no": [], "flag": [],
            "yes": [{"id": i, "why": "A reason long enough to pass the rules."} for i in ids]}))
        r = subprocess.run([sys.executable, os.path.join(HERE, "nightly.py"), "--root", self.root, "--date", DATE],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        return ids

    def test_every_kind_of_place_gets_on_the_board(self):
        ids = self.run_job(PLACES)
        board = self.read("proposals/leaderboard.json")
        for i in ids:
            self.assertIn(i, board)
        self.assertIn("Test fixture for United States", self.read("proposals/united-states.md"))
        state = self.read("proposals/new-jersey.md")
        self.assertIn("Test fixture for New Jersey", state)
        self.assertIn("Test fixture for Cherry Hill", state)

    def test_each_kind_of_place_alone(self):
        for place in PLACES:
            with self.subTest(place=place):
                self.tearDown()
                self.setUp()
                ids = self.run_job([place])
                self.assertIn(ids[0], self.read("proposals/leaderboard.json"))


if __name__ == "__main__":
    unittest.main(verbosity=1)
