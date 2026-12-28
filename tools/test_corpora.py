#!/usr/bin/env python3
"""Tests for loading states from open collections (data/ingest/corpora.py): what counts as a section's words, and where
a section goes. Made-up rows; nothing is downloaded. Standard library only."""
import gzip
import json
import os
import sys
import tempfile
import unittest

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, "data", "ingest"))
import corpora as C  # noqa: E402


def row(**kw):
    return {"num": "1-2", "heading": "", "text": "", "history": "", **kw}


class Text(unittest.TestCase):
    def test_number_and_heading_come_off_the_front(self):
        got = C.body_of("ks", row(num="12-3", heading="Fences; height", text="12-3. Fences; height. A fence may be 6 feet high."))
        self.assertEqual(got, ("Fences; height", ["A fence may be 6 feet high."], ""))

    def test_a_heading_that_runs_on_stays_in_the_text(self):
        for heading, text in (("Repealed", "Repealed by Acts 2002, c. 491."), ("Dim lights, etc", "Dim lights, etc., and signals. No one may."),
                              ("Loss of sight", "Loss of sight\nof both eyes. The benefit is paid."), ('"Layoff', '"Layoff," in this act, means less work.')):
            self.assertEqual("".join(C.body_of("va", row(heading=heading, text="1-2. " + text))[1]).replace(" ", ""), text.replace(" ", "").replace("\n", ""))

    def test_history_moves_under_the_text_with_no_words_lost(self):
        _, paras, history = C.body_of("sd", row(text="A dog must be leashed. Source: SL 1999, ch 1.", history="SL 1999, ch 1."))
        self.assertEqual((paras, history), (["A dog must be leashed."], "SL 1999, ch 1."))

    def test_lines_broken_by_a_page_join_and_lists_do_not(self):
        text = "The board shall meet once a year at the seat of the county\ngovernment.\n(a) It may adjourn.\n(b) It may not."
        self.assertEqual(C.lines_to_paragraphs(text), ["The board shall meet once a year at the seat of the county government.", "(a) It may adjourn.", "(b) It may not."])

    def test_entities_and_wrong_encodings(self):
        self.assertEqual(C.plain_text("xx", "10 \ufffdg/dl under \u00a7\ufffd4"), "10 \u00b5g/dl under \u00a7 4")
        self.assertEqual(C.plain_text("xx", "&amp;sect; 5 the owner\u00e2\u20ac\u2122s dog"), "\u00a7 5 the owner\u2019s dog")

    def test_website_text_goes(self):
        self.assertEqual(C.plain_text("oh", "No person shall. Last updated May 1, 2024 at 9:15 AM").strip(), "No person shall.")


class Places(unittest.TestCase):
    def place(self, st, cit, x, heading="Fees", text="A fee is due.", spec=None):
        r = {"cit": cit, "heading": heading, "text": text, "history": "", "x": x, "crumbs": list(x.items()), "title_name": "", "chapter_name": ""}
        r = C.place_row(st, spec or {}, r)
        return r["num"], r["title"][0], r["chapter"][0]

    def test_a_section_goes_where_its_state_files_it(self):
        self.assertEqual(self.place("ma", "Mass. Gen. Laws ch. 65A, sec. 1", {"part": "I", "title": "IX", "chapter": "65A"}), ("1", "65A", ""))
        self.assertEqual(self.place("il", "235 ILCS 5/5-3", {"chapter": "235", "act": "5"}), ("5/5-3", "235", "235 ILCS 5"))
        two = {"title": "^([^-]+)-", "chapter": "two-digits"}
        self.assertEqual(self.place("ks", "K.S.A. 17-12a305", {"chapter": "12a"}, spec={"title": two["title"]}), ("17-12a305", "17", "12a"))
        self.assertEqual(self.place("ne", "Neb. Rev. Stat. \u00a7 81-1108.01", {"title": "81"}, spec=two), ("81-1108.01", "81", "81-11"))

    def test_docketx_rows(self):
        with tempfile.TemporaryDirectory() as d:
            with gzip.open(os.path.join(d, "statutes.jsonl.gz"), "wt", encoding="utf-8") as f:
                f.write(json.dumps({"citation": "K.S.A. 20-102", "title": "K.S.A. 20-102. Terms", "text": "20-102. Terms. The court shall meet.",
                                    "source": "https://example.gov/020_000_0000_chapter/020_001_0000_article/020_001_0002_k/"}) + "\n")
            r = next(C.rows_docketx(f.name, "ks"))
        self.assertEqual((r["heading"], r["x"]["chapter"]), ("Terms", "1"))
        self.assertEqual(C.body_of("ks", dict(r, num="20-102"))[1], ["The court shall meet."])

    def test_a_section_that_was_cut_off_is_noticed(self):
        for text in ("The fees are as follows:", "A person who violates section", "as provided under"):
            self.assertTrue(C.STOPS.search(text), text)
        for text in ("No person may do so.", "(b) dogs; and", "to be paid by the owner"):
            self.assertFalse(C.STOPS.search(text), text)


class Config(unittest.TestCase):
    def test_every_state_names_a_collection_that_can_be_credited(self):
        with open(os.path.join(REPO, "data", "ingest", "corpora.json"), encoding="utf-8") as f:
            cfg = json.load(f)
        self.assertEqual(len(cfg["states"]), 49)                    # New Jersey has a loader of its own
        for st, s in cfg["states"].items():
            self.assertIn(s["from"], cfg["datasets"], st)
            self.assertIn("{num}", s["cite"])
        for ds in cfg["datasets"].values():
            self.assertTrue(ds["credit"] and ds["license_url"].startswith("https://") and ds["home"].startswith("https://"))


class Files(unittest.TestCase):
    def test_no_two_chapters_share_a_file(self):
        """Chapter 15 cut in two and Chapter 15.1 once both became 15-1.md, and the second overwrote the first."""
        meta = {"cite": "A.R.S. § {num}", "source": {"home": "https://example.gov"}}
        entries = []
        for chapter, n, size in (("15", 1601, 200_000), ("15", 1602, 200_000), ("15.1", 1671, 20)):
            s = C.S.Section(f"32-{n}", "Board", ["word " * size], "", chapter=(chapter, ""))
            entries.append((f"us-az/statutes/32/{s.num}", s.num, s))
        files = [f for f, _, _ in C.S.pack(entries, meta, "32")]
        self.assertEqual(files, ["15-part-1.md", "15-part-2.md", "15-1.md"])


if __name__ == "__main__":
    unittest.main()
