#!/usr/bin/env python3
"""Tests for the shared state loader (data/ingest/state_code.py) and the tools that read what it writes.
A made-up two-title code for Wyoming, in a scratch copy of the tools. Nothing is downloaded. Standard library only."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LAWS = "united-states/states/wyoming/laws"

META = {"state": "wy", "codes": {
    "statutes": {"name": "Wyoming Statutes", "cite": "W.S. {num}", "unit": "Title", "source": {
        "publisher": "the test", "home": "https://example.gov/", "download": "https://example.gov/all.zip", "format": "text", "updates": "never"}},
    "constitution": {"name": "Wyoming Constitution", "cite": "Wyo. Const. {num}", "source": {
        "publisher": "the test", "home": "https://example.gov/c", "download": "https://example.gov/c", "format": "text", "updates": "never"}}}}

LOADER = '''
from state_code import Section
LAW = {
  "1": [("1-1-101", "Short title", ["This is the test act.", "# not a heading"], "Laws 1999, ch. 1", ("1", "General")),
        ("1-1-102", "Fences", ["A fence may be 6 feet high.", "| Zone | Feet |\\n| --- | --- |\\n| R-1 | 6 |"], "", ("1", "General")),
        ("1-1-102", "Fences (version two)", ["A fence may be 8 feet high."], "", ("1", "General")),
        ("1-2-101", "Dogs", ["Dogs must be on a leash. " * 9000], "", ("2", "Animals")),
        ("1-2-102", "Cats", ["Cats may roam. " * 9000], "", ("2", "Animals"))],
  "2A": [("2A-1", "Lost words", ["The parser kept this."], "", ("", ""))],
  "3": [("3-1", "Broken", ["Text with \\ufffd in it."], "", ("", ""))]}
def titles(kind, web):
    return [("c", "Constitution")] if kind == "constitution" else [("1", "Title 1. General"), ("2A", "Title 2A. Lost"), ("3", "Title 3. Broken")]
def edition(kind, web):
    return "Current through 2026"
def sections(kind, key, web):
    if kind == "constitution":
        for n in ("1", "2"):
            yield Section(f"art. 1, § {n}", "Rights", [f"Right {n}."], f"art. 1, § {n} Rights Right {n}.", chapter=("Article 1", "Rights"))
        return
    for num, head, paras, hist, chap in LAW[key]:
        lost = " and dropped this." if key == "2A" else ""
        cells = " ".join(p.replace("| --- | --- |", "") for p in paras)
        yield Section(num, head, paras, f"\\u00a7 {num}. {head}.\\n{cells}{lost} {hist} Print", hist, chap, drop=["Print"])
'''


def run(root, *cmd):
    return subprocess.run([sys.executable, *cmd], cwd=root, capture_output=True, text=True)


class StateLoader(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.root = root = cls.tmp.name
        shutil.copytree(os.path.join(REPO, "tools"), os.path.join(root, "tools"), ignore=shutil.ignore_patterns("__pycache__"))
        os.makedirs(os.path.join(root, "data", "ingest", "states"))
        shutil.copy(os.path.join(REPO, "data", "ingest", "state_code.py"), os.path.join(root, "data", "ingest"))
        shutil.copytree(os.path.join(REPO, "data", "registry"), os.path.join(root, "data", "registry"))
        shutil.copytree(os.path.join(REPO, "data", "locus"), os.path.join(root, "data", "locus"))
        states = os.path.join(root, "data", "ingest", "states")
        with open(os.path.join(states, "wy.json"), "w", encoding="utf-8") as f:
            json.dump(META, f)
        with open(os.path.join(states, "wy.py"), "w", encoding="utf-8") as f:
            f.write(LOADER)
        with open(os.path.join(root, "data", "registry", "codes.tsv"), "a", encoding="utf-8") as f:
            for kind in ("constitution", "statutes"):
                f.write(f"us-wy/{kind}\tus-wy\tWyoming {kind}\t{LAWS}/{kind}\twy-{kind}\tpublic-domain\t\n")
        cls.build = run(root, "-I", "data/ingest/state_code.py", "build", "wy")

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def law(self, sid):
        return run(self.root, "tools/law.py", sid).stdout

    def path(self, rel):
        return os.path.join(self.root, LAWS, rel)

    def test_a_title_that_fails_is_not_written_and_the_rest_are(self):
        self.assertEqual(self.build.returncode, 1, self.build.stderr)
        self.assertIn("the text differs from the source", self.build.stdout)
        self.assertIn("broken characters", self.build.stdout)
        self.assertTrue(os.path.exists(self.path("statutes/1/toc.tsv")))
        for t in ("2A", "3"):
            self.assertFalse(os.path.exists(self.path(f"statutes/{t}")))
        with open(self.path("statutes/README.md"), encoding="utf-8") as f:
            page = f.read()
        self.assertIn("titles_loaded: 1\ntitles_listed: 3", page)
        self.assertIn("**Not complete yet:** 1 of 3 titles are here.", page)

    def test_a_long_chapter_is_cut(self):
        self.assertTrue(os.path.exists(self.path("statutes/1/2-animals-part-1.md")))
        self.assertTrue(os.path.exists(self.path("statutes/1/2-animals-part-2.md")))

    def test_law_py_reads_one_section(self):
        out = self.law("us-wy/statutes/1/1-1-102")
        self.assertIn("1-general.md#1-1-102", out)
        self.assertIn("6 feet", out)
        self.assertNotIn("8 feet", out)
        self.assertIn("8 feet", self.law("us-wy/statutes/1/1-1-102-second"))
        self.assertIn("Right 2.", self.law("us-wy/constitution/art.-1-2"))

    def test_find_py_finds_it(self):
        out = run(self.root, "tools/find.py", "Wyoming", "dogs").stdout
        self.assertIn("us-wy/statutes/1/1-2-101", out)

    def test_find_py_reads_the_full_text_when_asked(self):
        self.assertNotIn("us-wy/statutes/1/1-1-102", run(self.root, "tools/find.py", "Wyoming", "feet").stdout)
        self.assertIn("us-wy/statutes/1/1-1-102", run(self.root, "tools/find.py", "Wyoming", "feet", "--text").stdout)

    def test_a_second_build_changes_nothing_and_skips_what_is_here(self):
        before = {f: os.stat(self.path(f"statutes/1/{f}")).st_mtime_ns for f in os.listdir(self.path("statutes/1"))}
        out = run(self.root, "-I", "data/ingest/state_code.py", "build", "wy").stdout
        self.assertNotIn("Title 1.", out)
        self.assertEqual(before, {f: os.stat(self.path(f"statutes/1/{f}")).st_mtime_ns for f in before})

    def test_check_reads_the_files_back(self):
        out = run(self.root, "-I", "data/ingest/state_code.py", "check", "wy", "--kind", "constitution").stdout
        self.assertIn("No differences.", out)
        page = self.path("constitution/article-1-rights.md")
        with open(page, encoding="utf-8") as f:
            text = f.read()
        try:
            with open(page, "w", encoding="utf-8") as f:
                f.write(text.replace("Right 2.", "Right 22."))
            r = run(self.root, "-I", "data/ingest/state_code.py", "check", "wy", "--kind", "constitution")
            self.assertIn("the written text differs", r.stdout)
            self.assertEqual(r.returncode, 1)
        finally:
            with open(page, "w", encoding="utf-8") as f:
                f.write(text)


if __name__ == "__main__":
    unittest.main(verbosity=1)
