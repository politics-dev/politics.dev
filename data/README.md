# Data

What the tools read, and the scripts that rebuild every law from its source. To read the laws, start at
[united-states/](../united-states/README.md). For who gathered them, see [sources/](../sources/README.md).

| Here | What it is |
| --- | --- |
| [`registry/places.tsv`](registry/places.tsv) | Every place: its id, name, parent and folder |
| [`registry/codes.tsv`](registry/codes.tsv) | Every code of law: its id, place, folder, source and terms |
| [`registry/sources.json`](registry/sources.json) | Every source: its publisher, edition, date and refresh command, shown in [sources/details.md](../sources/details.md) |
| `registry/index.json` | The featured sections, one row each |
| [`locus/`](locus/README.md) | The city and county codes from UC Berkeley's LOCUS corpus: the list, the counties they cover, their license |
| `topics.json`, `questions.json` | The topics and common questions behind the quick answers on town pages |
| `sparse-checkout.txt` | The big folders that the clone in [AGENTS.md](../AGENTS.md) leaves out |
| `sections/`, `sources/`, `manifest.json` | Cherry Hill's zoning ordinance and its amendments, and New Jersey's Municipal Land Use Law, one JSON object per unit. `tools/laws_to_files.py` writes their law files from these |
| `ingest/` | The scripts that download each source and write its law files |

## Rebuild a law

Run these from the top of the repo. Each one compares what it wrote with the source.

| Law | Command |
| --- | --- |
| Constitution, U.S. Code, federal regulations, court rules | `bash data/ingest/build_national.sh` |
| New Jersey's statutes and constitution | `bash data/ingest/build_state.sh` |
| D.C. Code | `bash data/ingest/build_dc.sh` |
| The other states' statutes | `python3 data/ingest/corpora.py --help` ([one source per state](ingest/corpora.json)) |
| City and county codes | `bash data/ingest/build_local.sh` |
| Cherry Hill's zoning ordinance | `bash data/ingest/build.sh` |

`.github/workflows/refresh-laws.yml` runs `python3 tools/sources.py check` every Monday. When a federal, New Jersey or D.C. source
has changed, it rebuilds that law and opens a pull request for a maintainer to review. A section whose words didn't change keeps its
old date, so the pull request shows only real changes.

## Good to know

- Cherry Hill's zoning ordinance is the township's own compilation from November 2022, plus the 10 ordinances it has adopted since.
  Eight of those are scans, or partly scans, read by computer, so check the PDF before you quote them.
- The rest of Cherry Hill's code isn't here: LOCUS doesn't have it, and we don't copy from code publishers' sites ourselves.
- The law itself isn't under copyright (*Georgia v. Public.Resource.Org*, 590 U.S. 255 (2020)). The collections it came from have their own terms.
