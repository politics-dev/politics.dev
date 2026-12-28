#!/usr/bin/env python3
"""Tests for tools/codebook.py (chapter files, section ids and the text inside them), for the homepages
tools/build_places.py makes from a laid-out code, and for tools/find.py and tools/law.py.

  python3 tools/test_codebook.py

Works on a small made-up code in a temporary folder, so it needs no LOCUS folder checked out.
"""
import contextlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import build_places  # noqa: E402
import codebook  # noqa: E402
import find  # noqa: E402
import law  # noqa: E402
import paths  # noqa: E402
import pdlib as P  # noqa: E402

CODE = "us-ks-humboldt/code"
FOLDER = "united-states/states/kansas/counties/allen-county/towns/humboldt/laws/city-code-locus"
GUIDE = os.path.join(os.path.dirname(FOLDER), "guide.json")

# (n, heading, body): two numberings, sections with no number, a stray number, awkward text
SECTIONS = [
    (2, "ORDINANCE NO. 1536", "An ordinance adopting the code."),
    (5, "§ 1-101 CODE DESIGNATED.", "This is the code.\n\n---"),
    (6, "§ 1-102 DEFINITIONS.", "  Indented first line.\n\n(a) “City” means the city | of Humboldt."),
    (7, "Table A", "| a | b |\n|---|---|\n| 1 | 2 |"),
    (9, "§ 2-101 FOWL. AT LARGE.", "No person shall let fowl run at large. Fine: $25."),
    (10, "§ 21-02 K.S.A. 21-1 ADOPTED.", "Adopted by reference."),
    (11, "§ 2-102 HEDGES; [HEIGHT].", "```\nno closing fence, over four feet"),
    (12, "§ 2-103 SNOW.", "Remove snow within 12 hours."),
    (20, "§ 1-101 ZONING TITLE.", "These are the zoning regulations."),
    (21, "§ 1-102 (no text)", ""),
]


def write_parts(root, sections, folder=FOLDER, code=CODE):
    """The layout data/ingest/locus_local.py writes."""
    d = os.path.join(root, folder)
    os.makedirs(d, exist_ok=True)
    out = ["---", f"code: {code}", 'source: "LOCUS test"', "---", "", "# Humboldt, KS: code of ordinances, part 1 of 1", ""]
    toc = ["section\tpart\twords\tfunction\ttopic\theading"]
    for n, head, body in sections:
        out += [f"<!-- section {code}/{n} -->", f"## {n}. {head}", "", body, ""]
        toc.append(f"{code}/{n}\tpart-001.md\t{len(body.split())}\tRules\t\t{head}")
    files = {"part-001.md": "\n".join(out).rstrip() + "\n", "toc.tsv": "\n".join(toc) + "\n", "LICENSE.md": "CC BY-NC 4.0\n",
             "README.md": "---\nplace: us-ks-humboldt\nparts: 1\n---\n\n# Humboldt, KS\n\n- **Text:** 10 sections, 99 words, in 1 part file(s)\n"}
    for name, text in files.items():
        with open(os.path.join(d, name), "w", encoding="utf-8", newline="") as f:
            f.write(text)


def snapshot(root):
    out = {}
    for d, _, files in os.walk(os.path.join(root, "united-states")):
        for name in files:
            with open(os.path.join(d, name), "rb") as f:
                out[os.path.relpath(os.path.join(d, name), root).replace(os.sep, "/")] = f.read()
    return out


def run(tool, *argv):
    """A tool's exit code, output and errors."""
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = tool.main(list(argv))
    return code, out.getvalue(), err.getvalue()


class Base(unittest.TestCase):
    def setUp(self):
        self.root = tempfile.mkdtemp()
        shutil.copytree(os.path.join(REPO, "data", "registry"), os.path.join(self.root, "data", "registry"))
        shutil.copy(os.path.join(REPO, "data", "everyday-words.json"), os.path.join(self.root, "data"))
        os.makedirs(os.path.join(self.root, "data", "locus"))
        shutil.copy(os.path.join(REPO, "data", "locus", "places.json"), os.path.join(self.root, "data", "locus"))
        for name in ("topics.json", "questions.json"):
            shutil.copy(os.path.join(REPO, "data", name), os.path.join(self.root, "data"))
        write_parts(self.root, SECTIONS)

    def tearDown(self):
        shutil.rmtree(self.root)

    def git(self, *args, cwd=None):
        return subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.com", *args], cwd=cwd or self.root, check=True,
                              capture_output=True, text=True).stdout

    def lay_out(self, **kw):
        repo = codebook.Repo(self.root)
        code = repo.codes[CODE]
        return codebook.apply(self.root, code["folder"], codebook.lay_out(repo, code, **kw))

    def path(self, *names):
        return os.path.join(self.root, FOLDER, *names)

    def label(self, labels):
        rows = codebook.read_table(self.path("sections.tsv"))
        for r in rows:
            r.update(labels.get(int(r["id"].rsplit("/", 1)[1]), {}))
        with open(self.path("sections.tsv"), "w", encoding="utf-8", newline="") as f:
            f.write(codebook.write_sections(rows))

    def guide(self, change):
        """Edit the hand-written parts of the guide."""
        guide = json.loads(P.read(os.path.join(self.root, GUIDE)))
        change(guide[CODE])
        with open(os.path.join(self.root, GUIDE), "w", encoding="utf-8") as f:
            json.dump(guide, f)


class Codebook(Base):
    def test_text_and_ids_survive(self):
        want = {f"{CODE}/{n}": (h, b) for n, h, b in SECTIONS}
        self.assertEqual(P.section_blocks(P.read(self.path("part-001.md"))), want)
        self.lay_out()
        got = {}
        for name in os.listdir(self.path()):
            if name.endswith(".md") and name not in ("README.md", "LICENSE.md"):
                got.update(P.section_blocks(P.read(self.path(name))))
        self.assertEqual(got, want)
        self.assertFalse(os.path.exists(self.path("part-001.md")) or os.path.exists(self.path("toc.tsv")))
        self.assertTrue(os.path.exists(self.path("LICENSE.md")))

    def test_chapters(self):
        self.lay_out()
        files = {int(r["id"].rsplit("/", 1)[1]): r["file"] for r in codebook.read_table(self.path("sections.tsv"))}
        self.assertEqual(files, {2: "00-front-matter.md", 5: "01.md", 6: "01.md", 7: "01.md", 9: "02.md", 10: "02.md", 11: "02.md",
                                 12: "02.md", 20: "b01.md", 21: "b01.md"})

    def test_numbers_that_are_not_chapters(self):
        def keys(*heads):
            return [k for k, _ in codebook.chapter_groups([{"heading": h} for h in heads])[1]]
        many = [f"{c}.04.0{i} X" for c in (1, 2, 3) for i in range(1, 9)]
        self.assertEqual(keys("2.01.010 Adoption", *many), ["front", "1", "2", "3"])
        self.assertEqual(keys("1994.04.010 Ordinance", *many), ["front", "1", "2", "3"])
        self.assertEqual(keys("1994-1995 Task Force", *["Phase II"] * 9, *many), ["front", "1", "2", "3"])
        self.assertEqual(keys(*many[:20], "334.01.010 X", "210.01.010 X", *many[20:]), ["1", "2", "3"])
        self.assertEqual(keys(*many, *many), ["1", "2", "3", "b1", "b2", "b3"])

    def test_a_code_that_starts_over_many_times(self):
        heads = [f"{c}-10{i} X" for _ in range(30) for c in (1, 2, 3) for i in range(1, 9)]
        keys = [k for k, _ in codebook.chapter_groups([{"heading": h} for h in heads])[1]]
        self.assertEqual((len(keys), len(set(keys))), (90, 90))
        self.assertEqual([keys[0], keys[3], keys[75], keys[78]], ["1", "b1", "z1", "za1"])
        self.assertEqual(codebook.base_file("za1", 2), "za01")
        self.assertEqual(codebook.label({"key": "za1"}, "Chapter"), "Chapter 1 (numbering 27)")

    def test_titles_stand_in_for_a_chapter_nobody_described(self):
        self.assertEqual(codebook.some_titles(["Definitions", "Article 4", "Hedge fences. [Added 2006]", "Penalty.", "Sidewalk repair"]),
                         "Hedge fences; Sidewalk repair")
        self.assertEqual(codebook.some_titles(["Purpose", "(no heading)"]), "")

    def test_running_again_changes_nothing(self):
        self.lay_out()
        self.label({9: {"summary": "Chickens can't run loose; $25 fine.", "topics": "pets-and-animals", "also": "chickens;hens"}})
        self.lay_out()
        before = snapshot(self.root)
        self.assertEqual(self.lay_out(), (0, 0))
        self.assertEqual(snapshot(self.root), before)

    def test_a_long_chapter_is_split(self):
        rows = [(i, f"§ 3-{100 + i} RULE {i}.", "x" * 5000) for i in range(1, 80)]
        write_parts(self.root, rows)
        self.lay_out()
        files = sorted(n for n in os.listdir(self.path()) if n[0].isdigit())
        self.assertEqual(files, ["03-1.md", "03-2.md", "03-3.md"])
        self.assertLessEqual(max(os.path.getsize(self.path(n)) for n in files), codebook.MAX_FILE)

    def test_names_and_topics(self):
        self.lay_out()
        self.label({9: {"summary": "Chickens can't run loose; $25 fine.", "topics": "pets-and-animals;enforcement", "also": "chickens"}})
        guide = json.loads(P.read(os.path.join(self.root, GUIDE)))
        for c in guide[CODE]["chapters"]:
            c["name"] = {"2": "Animals & yards", "b1": "Zoning"}.get(c["key"], "")
        with open(os.path.join(self.root, GUIDE), "w", encoding="utf-8") as f:
            json.dump(guide, f)
        self.lay_out()
        self.assertTrue(os.path.exists(self.path("02-animals-yards.md")) and not os.path.exists(self.path("02.md")))
        self.assertTrue(os.path.exists(self.path("b01-zoning.md")))
        page = P.read(self.path("topics", "pets-and-animals.md"))
        self.assertIn("[§ 2-101 Fowl. At large](../02-animals-yards.md#9)", page.replace("at large", "At large"))
        self.assertIn("none in this repo", page)
        # only one section has a summary, so the page says what's missing
        self.assertIn(f"{len(SECTIONS) - 1} of the {len(SECTIONS)} sections here have no summary", P.read(self.path("README.md")))
        # a renamed chapter keeps its file, so links to it still work; a section that changes topic moves page
        guide = json.loads(P.read(os.path.join(self.root, GUIDE)))
        self.assertEqual(guide[CODE]["topics"], {"pets-and-animals": 1, "enforcement": 1})
        next(c for c in guide[CODE]["chapters"] if c["key"] == "2")["name"] = "Animals"
        with open(os.path.join(self.root, GUIDE), "w", encoding="utf-8") as f:
            json.dump(guide, f)
        self.label({9: {"topics": "nuisances"}})
        self.lay_out()
        self.assertIn("# Chapter 2. Animals\n", P.read(self.path("02-animals-yards.md")))
        self.assertEqual(os.listdir(self.path("topics")), ["nuisances.md"])

    def test_unknown_topic_is_refused(self):
        self.lay_out()
        self.label({9: {"summary": "x", "topics": "chickens"}})
        with self.assertRaises(ValueError):
            self.lay_out()

    def test_refresh_keeps_labels_of_unchanged_text(self):
        self.lay_out()
        self.label({9: {"summary": "Chickens can't run loose.", "topics": "pets-and-animals"},
                    12: {"summary": "Shovel within 12 hours.", "topics": "streets-and-sidewalks"}})
        saved = {codebook.label_key(r["heading"], r["body"]): {k: r[k] for k in codebook.LABELS}
                 for r in codebook.read_code(self.path()) if r["summary"]}
        shutil.rmtree(self.path())
        new = [(n + 1, h, b.replace("12 hours", "24 hours")) for n, h, b in SECTIONS]
        write_parts(self.root, new)
        self.lay_out(labels=saved)
        got = {r["id"]: r["summary"] for r in codebook.read_table(self.path("sections.tsv")) if r["summary"]}
        self.assertEqual(got, {f"{CODE}/10": "Chickens can't run loose."})

    def test_open_fence_does_not_hide_the_next_section(self):
        self.lay_out()
        text = P.read(self.path("02.md"))
        self.assertIn(f"no closing fence, over four feet\n{P.END_MARK}\n```\n\n<!-- section {CODE}/12 -->", text)

    def quote(self, before, n=9):
        """check.py's verdict on a proposal that quotes section n."""
        pr = os.path.join(self.root, "pr")
        d = os.path.join(pr, os.path.dirname(os.path.dirname(FOLDER)), "proposals")
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "2026-12-21-fowl-rule.md"), "w", encoding="utf-8") as f:
            f.write(f"""---
title: Allow a few hens
place: us-ks-humboldt
kind: amend
author: octocat
date: 2026-12-21
status: Proposed
---

## The pitch

Let people keep a few hens.

## The problem

Fowl may not run loose, and the section doesn't say what is allowed.

## Changes

### Change 1: Hens

Section: {CODE}/{n}
Action: replace

Before:
~~~
{before}
~~~

After:
~~~
No person shall let fowl run at large. Up to six hens may be kept in a coop.
~~~

Why: clearer (source 1).

## Key claims

- The section bans fowl at large (source 1).

## Who gains and who pays

Residents gain; neighbors may hear the hens.

## Strongest argument against

Noise and smell.

## Sources

1. https://huggingface.co/datasets/LocalLaws/LOCUS-v1
""")
        return subprocess.run([sys.executable, "-I", os.path.join(HERE, "check.py"), "--root", pr, "--laws-root", self.root],
                              capture_output=True, text=True)

    def test_check_quotes_a_chapter_file(self):
        for laid_out in (False, True):
            if laid_out:
                self.lay_out()
            with self.subTest(laid_out=laid_out):
                r = self.quote("No person shall let fowl run at large.")
                self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
                r = self.quote("§ 2-101 FOWL. AT LARGE. No person shall let fowl run at large.")
                self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
                r = self.quote("Remove snow within 12 hours.")          # another section of the same file
                self.assertIn("word for word", r.stdout + r.stderr)
                r = self.quote("No person shall let fowl run.", n=8)      # no such section
                self.assertIn("section list", r.stdout + r.stderr)


TOWN = "united-states/states/kansas/counties/allen-county/towns/humboldt"
FOWL = {9: {"title": "Fowl running loose", "summary": "Chickens can't run loose; $25 fine.", "topics": "pets-and-animals",
            "also": "chickens;hens"}}


class Homepages(Base):
    def setUp(self):
        super().setUp()
        shutil.copy(os.path.join(REPO, "README.md"), self.root)

    def pages(self):
        return build_places.build(self.root)

    def links_work(self, page, text):
        for target in re.findall(r"\]\(([^)#]+)[^)]*\)", text):
            path = os.path.normpath(os.path.join(os.path.dirname(page), target)).replace(os.sep, "/")
            if path.startswith(FOLDER):
                self.assertTrue(os.path.exists(os.path.join(self.root, path)), target)

    def test_answers_line_up_across_a_state(self):
        self.lay_out()
        self.label(FOWL)
        keys = [q["key"] for q in json.loads(P.read(os.path.join(REPO, "data", "questions.json")))]
        self.guide(lambda g: g.update(answers=[{"key": k, "q": f"{k}?", "a": f"The {k} rule.", "sections": [9]} for k in keys[:14]],
                                      silent=["curfew"]))
        self.lay_out()
        pages = self.pages()
        town = pages[f"{TOWN}/README.md"]
        self.assertIn("<summary>More answers (2)</summary>", town)
        self.assertIn("which doesn't mean there's no rule: Curfew for minors.", town)
        across = pages["united-states/states/kansas/topics/pets-and-animals.md"]
        self.assertIn("## Can I keep chickens?\n\n| Place | Answer | Law |", across)
        self.assertIn("| Humboldt, KS | The chickens rule. | [§ 2-101](../counties/allen-county/towns/humboldt/laws/city-code-locus/02.md#9) |", across)

    def test_a_town_with_a_guide(self):
        plain = self.pages()[f"{TOWN}/README.md"]
        self.assertIn("## Laws here", plain)
        self.assertNotIn("## Laws by", plain)
        self.lay_out()
        self.label(FOWL)
        self.guide(lambda g: g.update(answers=[{"q": "Can I keep chickens?", "a": "Yes, but not loose.", "sections": [9]}],
                                      missing=["The fee schedule."]))
        self.lay_out()
        page = self.pages()[f"{TOWN}/README.md"]
        self.links_work(f"{TOWN}/README.md", page)
        heads = [l for l in page.split("\n") if l.startswith("## ")]
        self.assertEqual(heads[:5], ["## Quick answers", "## Laws by topic", "## Laws by chapter", "## Not in this copy",
                                     "## Where this law comes from"])
        self.assertIn("- **Can I keep chickens?** Yes, but not loose. (", page)
        self.assertIn("laws/city-code-locus/02.md#9)", page)
        self.assertIn("not the law", page)
        self.assertIn("laws/city-code-locus/topics/pets-and-animals.md) | 1 |", page)

    def test_an_answer_needs_a_real_section(self):
        self.lay_out()
        for sections in ([], [8]):
            with self.subTest(sections=sections):
                self.guide(lambda g: g.update(answers=[{"q": "Can I keep chickens?", "a": "Yes.", "sections": sections}]))
                with self.assertRaises(ValueError):
                    self.lay_out()

    def test_state_and_county_pages(self):
        topic = "united-states/states/kansas/topics/pets-and-animals.md"
        self.assertNotIn(topic, self.pages())
        self.lay_out()
        self.label(FOWL)
        self.lay_out()
        pages = self.pages()
        state = pages["united-states/states/kansas/README.md"]
        row = next(l for l in state.split("\n") if l.startswith("| [Humboldt, KS]"))
        self.assertIn("counties/allen-county/towns/humboldt/README.md", row)
        self.assertIn("[Allen County]", row)
        self.assertLess(state.index("with laws here"), state.index("<details>"))
        self.assertIn("(topics/pets-and-animals.md)", state)
        county = pages["united-states/states/kansas/counties/allen-county/README.md"]
        self.assertIn("## Towns with laws here (1)", county)
        self.assertIn("| [Humboldt, KS](towns/humboldt/README.md) |", county)
        self.assertIn("| [Humboldt, KS](../counties/allen-county/towns/humboldt/laws/city-code-locus/topics/pets-and-animals.md) | 1 |",
                      pages[topic])
        self.links_work(topic, pages[topic])
        self.assertEqual([p for p in pages if "/topics/" in p], [topic])
        # a sparse clone has the guide but not the code folder, and writes the same pages
        shutil.rmtree(self.path())
        again = self.pages()
        self.assertEqual(again[topic], pages[topic])
        self.assertEqual(again[f"{TOWN}/README.md"].partition("## Where")[0], pages[f"{TOWN}/README.md"].partition("## Where")[0])


class Search(Base):
    def find(self, *argv):
        return run(find, "--root", self.root, *argv)

    def test_find_in_both_layouts(self):
        code, out, _ = self.find("Humboldt, KS", "fowl")
        self.assertEqual(code, 0)
        self.assertIn(f"1. {CODE}/9  ", out)
        self.assertIn("part-001.md", out)
        self.lay_out()
        self.label(FOWL)
        self.lay_out()
        for words in (["fowl"], ["chicken"], ["hens"], ["keep", "a", "hen"]):      # "chickens" and "hens" are only in the guide
            with self.subTest(words=words):
                code, out, _ = self.find("us-ks-humboldt", *words)
                self.assertEqual(code, 0)
                self.assertIn(f"1. {CODE}/9  ", out)
                self.assertIn("Chickens can't run loose; $25 fine.", out)
                self.assertIn(f"{FOLDER}/02.md#9", out)
                self.assertIn("not the law", out)

    def test_quick_answers_come_first(self):
        self.lay_out()
        self.guide(lambda g: g.update(answers=[{"q": "Can I keep chickens?", "a": "Yes, but not loose.", "sections": [9]},
                                               {"q": "How tall can a hedge be?", "a": "Four feet.", "sections": [11]}]))
        self.lay_out()
        _, out, _ = self.find("us-ks-humboldt", "chicken")
        self.assertTrue(out.startswith(f"Quick answer: Can I keep chickens? Yes, but not loose. ({CODE}/9)\n"), out)
        self.assertNotIn("hedge", out)
        self.assertNotIn("Quick answer:", self.find("us-ks-humboldt", "snow")[1])

    def test_everyday_words_find_the_laws_words(self):
        write_parts(self.root, [(1, "§ 1-101 SHORT-TERM RENTALS.", "A license is required."), (2, "§ 1-102 RENT.", "Pay it."),
                                (3, "§ 1-103 SMOKING.", "No electronic cigarette may be used indoors.")])
        self.assertIn(f"1. {CODE}/1  ", self.find("us-ks-humboldt", "can I airbnb my house")[1])
        self.assertIn(f"1. {CODE}/3  ", self.find("us-ks-humboldt", "vaping")[1])
        self.assertIn("0 of 3 sections", self.find("us-ks-humboldt", "drone")[1])

    def test_the_word_asked_beats_the_laws_word(self):
        rows = [{"id": "law", "title": "Fowl"}, {"id": "asked", "title": "Chickens"}, {"id": "neither", "title": "Snow"}]
        query = find.with_law_words(["chicken"], self.root)
        self.assertIn(("fowl",), query[0].law)
        self.assertEqual([r["id"] for _, r in find.rank(rows, query)], ["asked", "law"])
        self.assertEqual([r["id"] for _, r in find.rank(rows, ["chicken"])], ["asked"])      # plain words still work

    def test_everyday_words_file(self):
        with open(os.path.join(REPO, "data", "everyday-words.json"), encoding="utf-8") as f:
            for entry in json.load(f)["words"]:
                self.assertEqual(sorted(entry), ["law", "say"])
                for phrase in entry["say"] + entry["law"]:
                    self.assertTrue([w for w in find.tokens(phrase.replace("-", " ")) if w not in find.STOP], phrase)

    def test_a_whole_state(self):
        """--inside searches a state town by town, in either layout. A county with no laws of its own does so by itself."""
        other = "united-states/states/kansas/counties/neosho-county/towns/chanute/laws/city-code-locus"
        write_parts(self.root, [(3, "§ 6-1 FOWL PROHIBITED.", "None."), (4, "§ 6-2 SNOW.", "Clear it.")], other, "us-ks-chanute/code")
        self.lay_out()
        self.label(FOWL)
        self.lay_out()
        for place in ("Kansas", "us-ks", "Allen County, KS"):
            with self.subTest(place=place):
                code, out, _ = self.find(place, "fowl", *(() if "County" in place else ("--inside",)))
                self.assertEqual(code, 0)
                self.assertIn(f"Humboldt, KS  {CODE}/9  ", out)
                self.assertEqual("us-ks-chanute/code/3" in out, place != "Allen County, KS")
        self.assertIn("add --inside to search them", self.find("Kansas", "fowl")[1])
        out = self.find("Kansas", "fowl", "--inside")[1]
        self.assertIn("2 of 2 places inside it match", out)
        self.assertIn("1 of these places have no summaries yet", out)
        self.guide(lambda g: g.update(answers=[{"q": "Can I keep chickens?", "a": "Yes, but not loose.", "sections": [9]}]))
        self.lay_out()
        self.assertIn(f"Humboldt, KS  {CODE}/9\n   Can I keep chickens? Yes, but not loose.", self.find("Kansas", "chickens", "--inside")[1])

    def test_a_sparse_clone_fetches_only_what_it_needs(self):
        git = self.git
        git("init", "-q", "-b", "main")
        git("config", "uploadpack.allowFilter", "true")
        git("config", "uploadpack.allowAnySHA1InWant", "true")
        git("add", "-A")
        git("commit", "-qm", "laws")
        clone = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, clone)
        git("clone", "-q", "--filter=blob:none", "--no-checkout", f"file://{self.root}", clone)
        git("sparse-checkout", "set", "--no-cone", "/*", "!/united-states/**/laws/*-locus/", cwd=clone)
        git("checkout", "-q", "main", cwd=clone)
        self.assertFalse(os.path.exists(os.path.join(clone, FOLDER)))
        code, out, err = run(find, "--root", clone, "Kansas", "fowl", "--inside")
        self.assertIn("fetching 1 section lists", err)
        self.assertIn(f"{CODE}/9", out)
        self.assertFalse(os.path.exists(os.path.join(clone, FOLDER)), "a list alone must not look like a whole code")
        self.assertNotIn("fetching", run(find, "--root", clone, "Kansas", "snow", "--inside")[2])
        self.assertIn(f"1. {CODE}/9  ", run(find, "--root", clone, "us-ks-humboldt", "fowl")[1])
        self.assertTrue(os.path.exists(os.path.join(clone, FOLDER, "README.md")))
        self.assertEqual(git("status", "--porcelain", cwd=clone), "")
        git("sparse-checkout", "reapply", cwd=clone)
        self.assertTrue(os.path.exists(os.path.join(clone, FOLDER, "README.md")))
        self.assertEqual(P.ensure_folders(clone, ["united-states/nowhere"]), ["united-states/nowhere"])

    def test_the_lookup_copy_fetches_a_states_statutes(self):
        """The small copy AGENTS.md offers for looking up a law: `git clone --sparse`, then tools and data/registry."""
        code = "united-states/states/kansas/laws/statutes"
        for title, number, heading, body in (("69", "69-101", "Horses at large", "No stallion may run at large."),
                                             ("70", "70-101", "Taking up timber", "Any person may secure a drifting raft.")):
            folder, sid = os.path.join(self.root, code, title), f"us-ks/statutes/{title}/{number}"
            os.makedirs(folder)
            with open(os.path.join(folder, "1.md"), "w", encoding="utf-8") as f:
                f.write(f'---\ncode: us-ks/statutes/{title}\nplace: us-ks\nas_of: "From a test"\n---\n\n# Article 1\n\n<!-- section {sid} -->\n'
                        f'<a name="{number}"></a>\n\n## K.S.A. {number}. {heading}\n\n<sub>[{sid}](#{number}) \u00b7 '
                        f'[official page](https://example.com/{number})</sub>\n\n{body}\n')
            with open(os.path.join(folder, "toc.tsv"), "w", encoding="utf-8") as f:
                f.write(f"id\tpath\tcitation\ttitle\n{sid}\t1.md#{number}\tK.S.A. {number}\t{heading}\n")
        with open(os.path.join(self.root, code, "README.md"), "w", encoding="utf-8") as f:
            f.write("---\ncode: us-ks/statutes\nplace: us-ks\ntitles_loaded: 2\n---\n\n# Kansas Statutes Annotated\n")
        os.makedirs(os.path.join(self.root, "tools"))
        shutil.copy(os.path.join(REPO, "tools", "find.py"), os.path.join(self.root, "tools"))
        self.git("init", "-q", "-b", "main")
        self.git("config", "uploadpack.allowFilter", "true")
        self.git("config", "uploadpack.allowAnySHA1InWant", "true")
        self.git("add", "-A")
        self.git("commit", "-qm", "laws")

        def fresh():
            clone = tempfile.mkdtemp()
            self.addCleanup(shutil.rmtree, clone)
            self.git("clone", "-q", "--depth", "1", "--filter=blob:none", "--sparse", f"file://{self.root}", clone)
            self.git("sparse-checkout", "add", "tools", "data/registry", cwd=clone)
            return clone
        clone = fresh()
        self.assertIn("us-ks/statutes/70/70-101", run(find, "--root", clone, "Kansas", "timber")[1])
        self.assertTrue(os.path.exists(os.path.join(clone, code, "69", "toc.tsv")))
        self.assertFalse(os.path.exists(os.path.join(clone, code, "70", "1.md")), "titles only: the text stays out")
        self.assertNotIn("us-ks/statutes/70/70-101", run(find, "--root", clone, "Kansas", "raft")[1])
        self.assertIn("us-ks/statutes/70/70-101", run(find, "--root", clone, "Kansas", "raft", "--text")[1])
        self.assertTrue(os.path.exists(os.path.join(clone, code, "70", "1.md")))
        self.assertEqual(self.git("status", "--porcelain", cwd=clone), "")
        out = run(law, "--root", fresh(), "us-ks/statutes/70/70-101")[1]     # an id someone gave you, with no search first
        self.assertIn("Any person may secure a drifting raft.", out)
        self.assertIn("Cite: K.S.A. 70-101. From a test. https://example.com/70-101", out)

    def test_laws_above_carry_no_counts(self):
        """A weekly refresh of federal law must not rewrite every town's homepage."""
        page = build_places.build(REPO)[f"{TOWN}/README.md"]
        above = page.partition("## Laws above this place")[2].partition("\n## ")[0]
        self.assertIn("United States Code", above)
        self.assertNotIn("sections", above)

    def test_no_hit_is_not_no_rule(self):
        self.lay_out()
        code, out, _ = self.find("us-ks-humboldt", "zeppelin")
        self.assertEqual(code, 0)
        self.assertIn("0 of 10 sections", out)
        self.assertIn("No hit doesn't mean there is no rule", out)
        self.assertIn("Allen County, KS: none of its own laws in this repo yet", out)
        self.assertIn("Kansas: Kansas Statutes Annotated (python3 tools/find.py us-ks zeppelin)", out)

    def test_place_names(self):
        code, out, err = self.find("Humboldt", "fowl")
        self.assertEqual((code, out), (2, ""))
        self.assertIn("us-ks-humboldt", err)
        self.assertGreater(err.count("Humboldt, "), 1)
        code, out, err = self.find("Nowhereville, KS", "fowl")
        self.assertEqual((code, out), (2, ""))
        self.assertIn("no place called", err)

    def test_a_state_name_means_the_state_and_needs_no_quotes(self):
        root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        for asked, pid in (("New York", "us-ny"), ("Washington", "us-wa"), ("New York, NY", "us-ny-new-york"), ("D.C.", "us-dc")):
            self.assertEqual([p for p, _ in find.find_places(root, asked)], [pid])
        self.lay_out()
        self.assertEqual(self.find("us-ks-humboldt", "fowl")[1].splitlines()[1:], self.find("Humboldt", "KS", "fowl")[1].splitlines()[1:])

    def test_many_hits(self):
        write_parts(self.root, [(n, f"§ 1-{100 + n} FENCE RULE.", "A fence.") for n in range(1, 31)])
        self.assertIn("15 more: add a word, or --all", self.find("us-ks-humboldt", "fences")[1])
        self.assertIn("\n30. ", self.find("us-ks-humboldt", "fences", "--all")[1])

    def test_law_prints_the_exact_text(self):
        for laid_out in (False, True):
            if laid_out:
                self.lay_out()
            index = P.load_index(self.root)
            for n, head, body in SECTIONS:
                with self.subTest(laid_out=laid_out, n=n):
                    self.assertEqual(law.section(self.root, index, f"{CODE}/{n}")[1:], (head, body))
        code, out, _ = run(law, "--root", self.root, f"{CODE}/9")
        self.assertEqual(code, 0)
        self.assertIn(f"{FOLDER}/02.md#9", out)
        self.assertIn("No person shall let fowl run at large. Fine: $25.", out)
        self.assertNotIn("Remove snow", out)
        self.assertNotIn("<!--", out)
        self.assertNotIn("<a ", out)

    def test_law_unknown_section(self):
        self.lay_out()
        self.assertEqual(run(law, "--root", self.root, f"{CODE}/8")[0], 1)


class Topics(unittest.TestCase):
    def test_list(self):
        with open(os.path.join(REPO, "data", "topics.json"), encoding="utf-8") as f:
            topics = json.load(f)
        slugs = [t["slug"] for t in topics]
        self.assertEqual(len(slugs), len(set(slugs)))
        repo = codebook.Repo(REPO)
        tracked = set(subprocess.run(["git", "-C", REPO, "ls-files", "--", "united-states/laws"],
                                     capture_output=True, text=True).stdout.split("\n"))
        for t in topics:
            self.assertEqual(set(t), {"slug", "name", "covers", "above"})
            for a in t["above"]:
                path, name = repo.law_link(a["id"])
                self.assertIn(path, tracked, a["id"])


if __name__ == "__main__":
    unittest.main()
