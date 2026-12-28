# LOCUS: city and county codes

2,359 city and county codes, 2,698,752 sections, 654,610,993 words, from all 50 states.
They stand for 2,409 of the 3,144 U.S. counties: for each county,
[LOCUS](https://huggingface.co/datasets/LocalLaws/LOCUS-v1) kept the longer of the county's own code and its largest city's code.

**Where they are.** Each code sits in its own place's folder, in `laws/city-code-locus/` (or
`laws/county-code-locus/` for a county), next to the place's proposals. Browse from
[united-states/README.md](../../united-states/README.md): every state's page lists its counties and towns.

**Source: [LOCUS on Hugging Face](https://huggingface.co/datasets/LocalLaws/LOCUS-v1).** LOCUS (Local Ordinance Corpus for the United States;
Peskoff, Barrow, Vu and Davenport, UC Berkeley; [paper](https://arxiv.org/abs/2606.19334), [code](https://github.com/transpAIrency/LOCUS)) downloaded each code as
a PDF from its online host, read it with OCR and split it into sections. We copy its text unchanged, so unlike the
official codes in this repo this text is OCR: a word or table can be misread, and a code may have been amended
since LOCUS collected it (spring 2026 for most codes that say). Official sources replace these copies over time.

**What we left out or moved.** LOCUS's copy of the D.C. Code is out, because the repo has the official one from the
D.C. Council. And where a city spans counties and LOCUS lists another one first, `main-counties.tsv` puts the city
in the county most of its people live in (Census Bureau population estimates for 2024).

**Quoting a section in a proposal:** quote the text word for word (that is what `tools/check.py` checks)
and cite the Hugging Face source. If a word looks misread, say so in your pull request.

**Licence.** The law itself is public domain. LOCUS releases its corpus under CC BY-NC 4.0, so every
`*-code-locus/` folder keeps that licence and credit in its own `LICENSE.md` (the same text as
[LICENSE.md](LICENSE.md) here). Non-commercial use only. [sources/](../../sources/README.md) thanks every source.

## Get one place without the rest

These codes are about 4 GB of text, so the recommended clone in AGENTS.md leaves them out. Fetch one with
`python3 tools/get.py us-nj-newark` (any place id, or a section id), or by hand:

```sh
git sparse-checkout add /united-states/states/new-jersey/counties/essex-county/towns/newark/laws/city-code-locus/
```

`tools/check.py` fetches the folder a proposal quotes by itself. To search a place's code by everyday words, run
`python3 tools/find.py us-nj-newark <words>`; `python3 tools/law.py <section id>` prints a section's exact text.

## What is here

- `index.json`: every code, its place, its folder, counts, counties and source fields
- `places.json`: those places with their counties and states (merged with
  `data/registry/places.json` by the tools)
- `coverage/counties.csv`: all 3,144 counties and the code that stands for each (735 have none)
- `coverage/known-codes.csv`: all 9,901 codes LOCUS collected, and the 2,359 that are here. LOCUS hasn't
  published the text of the others (Cherry Hill's among them).
- `main-counties.tsv`: the cities we moved, with the share of their people in the county they moved to
- `LICENSE.md`: LOCUS's terms and citation
- In each code's folder: `README.md` (where it came from), one file per chapter (the text), a page per topic in
  `topics/`, `sections.tsv` (title, summary, topics and everyday words of every section) and `LICENSE.md`. Section
  ids are `<place id>/code/<n>`. The summaries, topics and chapter names are an AI-written guide, not the law. A
  code that `tools/codebook.py` hasn't laid out yet has `part-NNN.md` files and a `toc.tsv` instead.
- Refresh: `bash data/ingest/build_local.sh` rebuilds every code from the latest LOCUS release; the weekly
  source check (`data/registry/sources.json`, id `locus`) notices a new release.
