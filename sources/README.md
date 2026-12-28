# Sources and thanks

Every law here was gathered by someone else first. Thank you to all of them: this repo is mostly their work.

**What you may do.** Use, share and build on everything in this repo for non-commercial purposes, with credit
([CC BY-NC 4.0](../LICENSE)). Each source's own terms carry over to the text that came from it, so where they ask
for something, do that too. Where a source allows more than we do, you can go to it and take the text on its terms.

The words of a law belong to everyone (Georgia v. Public.Resource.Org, 590 U.S. 255 (2020)). These terms are about the
collections, the scans and what was added to them.

| Thank you to | What came from them | Their terms |
| --- | --- | --- |
| [LOCUS](https://huggingface.co/datasets/LocalLaws/LOCUS-v1), by Peskoff, Barrow, Vu and Davenport at UC Berkeley ([paper](https://arxiv.org/abs/2606.19334)) | 2,359 city and county codes | [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) |
| [Open US Law v2026.09.1 by Vaquill AI](https://github.com/Vaquill-AI/open-us-law) | The statutes of 39 states: all but the ones named in this table | [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) |
| [Open US Law v2026.07 by Vaquill AI](https://github.com/Vaquill-AI/open-us-law) | The statutes of Colorado | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| [docketx us-statutes-full](https://huggingface.co/datasets/docketx/us-statutes-full) | The statutes of Connecticut, Nebraska, North Dakota and Rhode Island | [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) |
| [docketx us-statutes](https://huggingface.co/datasets/docketx/us-statutes) | The statutes of Kansas | [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) |
| [Public.Resource.Org and UniCourt](https://github.com/UniCourt) | The statutes of Arkansas, Georgia, Mississippi and Tennessee | [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) |
| The [Office of the Law Revision Counsel](https://uscode.house.gov), the [Office of the Federal Register](https://www.ecfr.gov) and the [Government Publishing Office](https://www.govinfo.gov) | The U.S. Code, the federal court rules, every federal regulation and the Constitution | Public domain |
| The [New Jersey Legislature](https://njleg.gov), the [Council of the District of Columbia](https://code.dccouncil.gov) and the [Township of Cherry Hill](https://chnj.gov) | New Jersey's statutes and constitution, the D.C. Code and Cherry Hill's zoning ordinance | Public domain |

The collections copied the states' laws from each state's official site, and most sections link to their page there. Thank you as well
to the legislatures and code revisers who publish them.

## Credit lines to copy

- Open US Law (v2026.09.1) by Vaquill AI, CC BY-NC 4.0, https://huggingface.co/datasets/vaquill/open-us-law
- Open US Law (v2026.07) by Vaquill AI, CC BY 4.0, https://github.com/Vaquill-AI/open-us-law
- docketx, us-statutes-full (December 2026), CC0 1.0
- docketx, us-statutes (September 2026), CC0 1.0
- Public.Resource.Org and UniCourt, cic-code repositories, public domain
- LOCUS v1.1 (Peskoff, Barrow, Vu and Davenport, UC Berkeley), CC BY-NC 4.0, https://huggingface.co/datasets/LocalLaws/LOCUS-v1
- politics.dev, CC BY-NC 4.0, https://github.com/politics-dev/politics.dev

We changed the layout of these texts (folders, section ids, tables of contents), took out website menus, repaired broken letters and
wrote the summaries. The words of each section are as the source had them; where a copy stops early, a line under it says so.

## What some states ask

- **Colorado:** The state wants a statement from anyone who publishes from its own statute database (C.R.S. § 2-5-118). This copy came through Open US Law instead. A publisher should read that section first.
- **Idaho:** Idaho claims copyright in its code and asks anyone who copies it for commercial advantage for a licence (Idaho Code § 74-123). This repo is non-commercial; a commercial user should read that section first.
- **Kentucky:** Kentucky asks for an agreement before anyone uses its statutes database for a commercial purpose (KRS 61.874). This repo is non-commercial; a commercial user should read that section first.
- **Maine:** The State of Maine claims a copyright in its codified statutes. Its own site is the place to check the current text.

## What we made

The tools, the summaries, and every proposal and vote: [CC BY-NC 4.0](../LICENSE). Opening a pull request means you
agree to publish yours under it.

[details.md](details.md) lists every source with its date, what it covers and how it is refreshed. `data/registry/codes.tsv` gives the
source and terms of each code. Did we miss someone, or get a credit wrong? Open an issue.

<sub>Written by `python3 tools/sources.py render`; edit `data/ingest/corpora.json` or that script, not this page.</sub>
