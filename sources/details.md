# Every source, with its date

Who gathered these texts, and on what terms: [README.md](README.md). This page is written from
`data/registry/sources.json` by `tools/sources.py`; edit that file, not this one.

**Keeping it current.** Each week `.github/workflows/refresh-laws.yml` runs `python3 tools/sources.py check`,
rebuilds any source that changed with the command listed below, and opens a pull request for a maintainer
to review. Only sections whose words changed are touched: a section that is the same in the new edition
keeps the `as_of` and `source` of the edition it was first copied from. Anyone can run the same commands
locally (they need `curl`, `python3` and `pip install lxml`; the LOCUS codes need `pip install pyarrow`).

| Source | Publisher | Covers | Edition we have | Fetched | Updates |
| --- | --- | --- | --- | --- | --- |
| [United States Code](#united-states-code) | Office of the Law Revision Counsel, U.S. House of Representatives | `united-states/laws/usc/`, `united-states/laws/rules/` | Public Law 119-162 (December 17, 2026), except Public Law 119-155 | 2026-12-28 | A new release point after new public laws are enacted, often weekly while Congress is in session |
| [Code of Federal Regulations (eCFR)](#code-of-federal-regulations-ecfr) | Office of the Federal Register, National Archives | `united-states/laws/cfr/` | eCFR, up to date as of 2026-12-22 | 2026-12-28 | Daily; each part changes when an agency's final rule takes effect |
| [New Jersey Statutes](#new-jersey-statutes) | New Jersey Legislature, Office of Legislative Services | `united-states/states/new-jersey/laws/statutes/`, `data/sections/us-nj-40-55d.jsonl` | P.L.2026, c.90, and J.R.2 | 2026-12-28 | After new laws are signed, often several times a month |
| [Constitution of the State of New Jersey (1947)](#constitution-of-the-state-of-new-jersey-1947) | New Jersey Legislature, Office of Legislative Services | `united-states/states/new-jersey/laws/constitution/` | Updated through amendments adopted in November 2021 | 2026-12-28 | When voters approve an amendment at a November election |
| [Code of the District of Columbia](#code-of-the-district-of-columbia) | Council of the District of Columbia | `united-states/states/district-of-columbia/laws/` | D.C. Code current through D.C. Law 26-206 (2026-12-16) | 2026-12-28 | When new D.C. laws take effect, usually several times a month |
| [Cherry Hill Township Zoning Ordinance and amendments](#cherry-hill-township-zoning-ordinance-and-amendments) | Township of Cherry Hill, Department of Community Development | `united-states/states/new-jersey/counties/camden-county/towns/cherry-hill/laws/`, `data/sections/us-nj-cherry-hill-zoning.jsonl`, `data/sources/us-nj-cherry-hill-zoning-amendments.jsonl` | Compiled as of November 2022, plus 10 amending ordinances adopted 2024 to 2026 | 2026-12-17 | When the Township Council adopts a zoning ordinance, a few times a year |
| [Alaska Statutes](#alaska-statutes) | the Alaska Legislature | `united-states/states/alaska/laws/statutes/` | From the September 2026 release of Open US Law | 2026-12-23 | When corpora.json points at a newer release |
| [Code of Alabama 1975](#code-of-alabama-1975) | the Alabama Legislature | `united-states/states/alabama/laws/statutes/` | From the September 2026 release of Open US Law | 2026-12-23 | When corpora.json points at a newer release |
| [Arkansas Code of 1987](#arkansas-code-of-1987) | the Arkansas Code Revision Commission | `united-states/states/arkansas/laws/statutes/` | Release 78, November 2020 | 2026-12-23 | When corpora.json points at a newer release |
| [Arizona Revised Statutes](#arizona-revised-statutes) | the Arizona Legislature | `united-states/states/arizona/laws/statutes/` | From the September 2026 release of Open US Law | 2026-12-23 | When corpora.json points at a newer release |
| [California Codes](#california-codes) | the California Legislative Counsel | `united-states/states/california/laws/statutes/` | From the September 2026 release of Open US Law | 2026-12-23 | When corpora.json points at a newer release |
| [Colorado Revised Statutes](#colorado-revised-statutes) | the Colorado Office of Legislative Legal Services | `united-states/states/colorado/laws/statutes/` | 2024 edition, from the July 2026 release of Open US Law | 2026-12-23 | When corpora.json points at a newer release |
| [General Statutes of Connecticut](#general-statutes-of-connecticut) | the Connecticut General Assembly | `united-states/states/connecticut/laws/statutes/` | From the December 2026 release of docketx | 2026-12-23 | When corpora.json points at a newer release |
| [Delaware Code](#delaware-code) | the Delaware General Assembly | `united-states/states/delaware/laws/statutes/` | From the September 2026 release of Open US Law | 2026-12-23 | When corpora.json points at a newer release |
| [Florida Statutes](#florida-statutes) | the Florida Legislature | `united-states/states/florida/laws/statutes/` | From the September 2026 release of Open US Law | 2026-12-23 | When corpora.json points at a newer release |
| [Official Code of Georgia](#official-code-of-georgia) | the Georgia General Assembly | `united-states/states/georgia/laws/statutes/` | Release 86, November 2022 | 2026-12-23 | When corpora.json points at a newer release |
| [Hawaii Revised Statutes](#hawaii-revised-statutes) | the Hawaii State Legislature | `united-states/states/hawaii/laws/statutes/` | From the September 2026 release of Open US Law | 2026-12-23 | When corpora.json points at a newer release |
| [Iowa Code](#iowa-code) | the Iowa Legislature | `united-states/states/iowa/laws/statutes/` | From the September 2026 release of Open US Law | 2026-12-23 | When corpora.json points at a newer release |
| [Idaho Code](#idaho-code) | the Idaho Legislature | `united-states/states/idaho/laws/statutes/` | From the September 2026 release of Open US Law | 2026-12-23 | When corpora.json points at a newer release |
| [Illinois Compiled Statutes](#illinois-compiled-statutes) | the Illinois General Assembly | `united-states/states/illinois/laws/statutes/` | From the September 2026 release of Open US Law | 2026-12-23 | When corpora.json points at a newer release |
| [Indiana Code](#indiana-code) | the Indiana General Assembly | `united-states/states/indiana/laws/statutes/` | From the September 2026 release of Open US Law | 2026-12-23 | When corpora.json points at a newer release |
| [Kansas Statutes Annotated](#kansas-statutes-annotated) | the Kansas Revisor of Statutes | `united-states/states/kansas/laws/statutes/` | From the September 2026 release of docketx | 2026-12-23 | When corpora.json points at a newer release |
| [Kentucky Revised Statutes](#kentucky-revised-statutes) | the Kentucky Legislative Research Commission | `united-states/states/kentucky/laws/statutes/` | From the September 2026 release of Open US Law | 2026-12-23 | When corpora.json points at a newer release |
| [Louisiana Laws](#louisiana-laws) | the Louisiana State Legislature | `united-states/states/louisiana/laws/statutes/` | From the September 2026 release of Open US Law | 2026-12-23 | When corpora.json points at a newer release |
| [Massachusetts General Laws](#massachusetts-general-laws) | the Massachusetts General Court | `united-states/states/massachusetts/laws/statutes/` | From the September 2026 release of Open US Law | 2026-12-23 | When corpora.json points at a newer release |
| [Maryland Code](#maryland-code) | the Maryland General Assembly | `united-states/states/maryland/laws/statutes/` | From the September 2026 release of Open US Law | 2026-12-23 | When corpora.json points at a newer release |
| [Maine Revised Statutes](#maine-revised-statutes) | the Maine Legislature | `united-states/states/maine/laws/statutes/` | From the September 2026 release of Open US Law | 2026-12-23 | When corpora.json points at a newer release |
| [Michigan Compiled Laws](#michigan-compiled-laws) | the Michigan Legislature | `united-states/states/michigan/laws/statutes/` | From the September 2026 release of Open US Law | 2026-12-23 | When corpora.json points at a newer release |
| [Minnesota Statutes](#minnesota-statutes) | the Minnesota Revisor of Statutes | `united-states/states/minnesota/laws/statutes/` | From the September 2026 release of Open US Law | 2026-12-23 | When corpora.json points at a newer release |
| [Revised Statutes of Missouri](#revised-statutes-of-missouri) | the Missouri Revisor of Statutes | `united-states/states/missouri/laws/statutes/` | From the September 2026 release of Open US Law | 2026-12-23 | When corpora.json points at a newer release |
| [Mississippi Code of 1972](#mississippi-code-of-1972) | the Mississippi Legislature | `united-states/states/mississippi/laws/statutes/` | Release 78, July 2020 | 2026-12-23 | When corpora.json points at a newer release |
| [Montana Code Annotated](#montana-code-annotated) | the Montana Legislature | `united-states/states/montana/laws/statutes/` | From the September 2026 release of Open US Law | 2026-12-23 | When corpora.json points at a newer release |
| [North Carolina General Statutes](#north-carolina-general-statutes) | the North Carolina General Assembly | `united-states/states/north-carolina/laws/statutes/` | From the September 2026 release of Open US Law | 2026-12-23 | When corpora.json points at a newer release |
| [North Dakota Century Code](#north-dakota-century-code) | the North Dakota Legislative Branch | `united-states/states/north-dakota/laws/statutes/` | From the December 2026 release of docketx | 2026-12-23 | When corpora.json points at a newer release |
| [Nebraska Revised Statutes](#nebraska-revised-statutes) | the Nebraska Legislature | `united-states/states/nebraska/laws/statutes/` | From the December 2026 release of docketx | 2026-12-23 | When corpora.json points at a newer release |
| [New Hampshire Revised Statutes](#new-hampshire-revised-statutes) | the New Hampshire General Court | `united-states/states/new-hampshire/laws/statutes/` | From the September 2026 release of Open US Law | 2026-12-23 | When corpora.json points at a newer release |
| [New Mexico Statutes](#new-mexico-statutes) | the New Mexico Compilation Commission | `united-states/states/new-mexico/laws/statutes/` | From the September 2026 release of Open US Law | 2026-12-23 | When corpora.json points at a newer release |
| [Nevada Revised Statutes](#nevada-revised-statutes) | the Nevada Legislative Counsel Bureau | `united-states/states/nevada/laws/statutes/` | From the September 2026 release of Open US Law | 2026-12-23 | When corpora.json points at a newer release |
| [Laws of New York](#laws-of-new-york) | the New York State Senate | `united-states/states/new-york/laws/statutes/` | From the September 2026 release of Open US Law | 2026-12-23 | When corpora.json points at a newer release |
| [Ohio Revised Code](#ohio-revised-code) | the Ohio Legislative Service Commission | `united-states/states/ohio/laws/statutes/` | From the September 2026 release of Open US Law | 2026-12-23 | When corpora.json points at a newer release |
| [Oklahoma Statutes](#oklahoma-statutes) | the Oklahoma Legislature | `united-states/states/oklahoma/laws/statutes/` | From the September 2026 release of Open US Law | 2026-12-23 | When corpora.json points at a newer release |
| [Oregon Revised Statutes](#oregon-revised-statutes) | the Oregon Legislative Counsel Committee | `united-states/states/oregon/laws/statutes/` | From the September 2026 release of Open US Law | 2026-12-23 | When corpora.json points at a newer release |
| [Pennsylvania Consolidated Statutes](#pennsylvania-consolidated-statutes) | the Pennsylvania General Assembly | `united-states/states/pennsylvania/laws/statutes/` | From the September 2026 release of Open US Law | 2026-12-23 | When corpora.json points at a newer release |
| [Rhode Island General Laws](#rhode-island-general-laws) | the Rhode Island General Assembly | `united-states/states/rhode-island/laws/statutes/` | From the December 2026 release of docketx | 2026-12-23 | When corpora.json points at a newer release |
| [South Carolina Code of Laws](#south-carolina-code-of-laws) | the South Carolina Legislature | `united-states/states/south-carolina/laws/statutes/` | From the September 2026 release of Open US Law | 2026-12-23 | When corpora.json points at a newer release |
| [South Dakota Codified Laws](#south-dakota-codified-laws) | the South Dakota Legislature | `united-states/states/south-dakota/laws/statutes/` | From the September 2026 release of Open US Law | 2026-12-23 | When corpora.json points at a newer release |
| [Tennessee Code](#tennessee-code) | the Tennessee Code Commission | `united-states/states/tennessee/laws/statutes/` | Release 76, May 2021 | 2026-12-23 | When corpora.json points at a newer release |
| [Texas Statutes](#texas-statutes) | the Texas Legislative Council | `united-states/states/texas/laws/statutes/` | From the September 2026 release of Open US Law | 2026-12-23 | When corpora.json points at a newer release |
| [Constitution of the United States](#constitution-of-the-united-states) | U.S. Government Publishing Office (House Document 110-50) | `united-states/laws/constitution/` | As amended through the 27th Amendment (1992), H. Doc. 110-50 | 2026-12-28 | Only when an amendment is ratified (last: 1992) |
| [Utah Code](#utah-code) | the Utah Legislature | `united-states/states/utah/laws/statutes/` | From the September 2026 release of Open US Law | 2026-12-23 | When corpora.json points at a newer release |
| [Code of Virginia](#code-of-virginia) | the Virginia Code Commission | `united-states/states/virginia/laws/statutes/` | From the September 2026 release of Open US Law | 2026-12-23 | When corpora.json points at a newer release |
| [Vermont Statutes](#vermont-statutes) | the Vermont General Assembly | `united-states/states/vermont/laws/statutes/` | From the September 2026 release of Open US Law | 2026-12-23 | When corpora.json points at a newer release |
| [Revised Code of Washington](#revised-code-of-washington) | the Washington State Code Reviser | `united-states/states/washington/laws/statutes/` | From the September 2026 release of Open US Law | 2026-12-23 | When corpora.json points at a newer release |
| [Wisconsin Statutes](#wisconsin-statutes) | the Wisconsin Legislature | `united-states/states/wisconsin/laws/statutes/` | From the September 2026 release of Open US Law | 2026-12-23 | When corpora.json points at a newer release |
| [West Virginia Code](#west-virginia-code) | the West Virginia Legislature | `united-states/states/west-virginia/laws/statutes/` | From the September 2026 release of Open US Law | 2026-12-23 | When corpora.json points at a newer release |
| [Wyoming Statutes](#wyoming-statutes) | the Wyoming Legislature | `united-states/states/wyoming/laws/statutes/` | From the September 2026 release of Open US Law | 2026-12-23 | When corpora.json points at a newer release |
| [LOCUS: Local Ordinance Corpus for the United States](#locus-local-ordinance-corpus-for-the-united-states) | UC Berkeley (Peskoff, Barrow, Vu and Davenport), on the Hugging Face Hub | `united-states/**/laws/*-locus/` | LOCUS v1.1: 2,359 city and county codes (one per county), collected as PDFs and read by OCR, mostly spring 2026 | 2026-12-20 | When the LOCUS team publishes a new release (no schedule; they say they intend to maintain it) |

## United States Code

- **Id:** `us-usc`
- **Publisher:** Office of the Law Revision Counsel, U.S. House of Representatives
- **Where:** https://uscode.house.gov/download.html (download: https://uscode.house.gov/download/releasepoints/us/pl/119/162not155/xml_uscAll@119-162not155.zip)
- **Format:** USLM XML, all titles in one zip
- **Covers:** `united-states/laws/usc/`, `united-states/laws/rules/`
- **What is loaded:** Every section in force, plus the federal court rules from the appendices; data/ingest/us_baseline.json picks the featured acts
- **Edition we have:** Public Law 119-162 (December 17, 2026), except Public Law 119-155, fetched 2026-12-28
- **sha256 of what we fetched:** `8f51ac316a793c2a532ade2bbd9895cbe85e3fee2c53154c0000cac516ffa91a` (the zip)
- **How often it changes:** A new release point after new public laws are enacted, often weekly while Congress is in session
- **How we check:** Weekly: compare the latest release point named on the download page with ours.
- **Refresh:** `bash data/ingest/build_national.sh`
- **Licence:** Public domain (17 U.S.C. 105: works of the federal government)

## Code of Federal Regulations (eCFR)

- **Id:** `us-ecfr`
- **Publisher:** Office of the Federal Register, National Archives
- **Where:** https://www.ecfr.gov (download: https://www.govinfo.gov/bulkdata/ECFR/title-{title}/ECFR-title{title}.xml)
- **Format:** eCFR bulk XML on govinfo.gov, one file per title (every title is loaded)
- **Covers:** `united-states/laws/cfr/`
- **What is loaded:** Every title in full; data/ingest/us_baseline.json picks the featured parts that go into data/registry/index.json
- **Edition we have:** eCFR, up to date as of 2026-12-22, fetched 2026-12-28
- **How often it changes:** Daily; each part changes when an agency's final rule takes effect
- **How we check:** Weekly: compare each title's latest amendment date in the eCFR titles list with ours.
- **Refresh:** `bash data/ingest/build_national.sh`
- **Licence:** Public domain (17 U.S.C. 105)
- **Notes:** The eCFR is an editorial compilation, not the legal edition (the annual CFR is). Lines marked *Amendment note (eCFR)* flag published amendments not yet in the text. Appendices and reserved sections are left out.

## New Jersey Statutes

- **Id:** `nj-statutes`
- **Publisher:** New Jersey Legislature, Office of Legislative Services
- **Where:** https://pub.njleg.gov/statutes/ (download: https://pub.njleg.gov/statutes/STATUTES-TEXT.zip)
- **Format:** Plain text of all the statutes in one zip (STATUTES.TXT)
- **Covers:** `united-states/states/new-jersey/laws/statutes/`, `data/sections/us-nj-40-55d.jsonl`
- **What is loaded:** Every section; data/ingest/nj_baseline.json picks the featured acts
- **Edition we have:** P.L.2026, c.90, and J.R.2, fetched 2026-12-28
- **sha256 of what we fetched:** `5049d1a7ac591efbdf10d5d04914b999c98717c35de7744b880b6699404d7296` (the zip)
- **How often it changes:** After new laws are signed, often several times a month
- **How we check:** Weekly: compare the zip's Last-Modified header with ours; a republished file with the same words changes nothing.
- **Refresh:** `bash data/ingest/build_state.sh`
- **Licence:** Public domain (enacted law; government edicts doctrine)

## Constitution of the State of New Jersey (1947)

- **Id:** `nj-constitution`
- **Publisher:** New Jersey Legislature, Office of Legislative Services
- **Where:** https://njleg.gov/constitution
- **Format:** Web page
- **Covers:** `united-states/states/new-jersey/laws/constitution/`
- **Edition we have:** Updated through amendments adopted in November 2021, fetched 2026-12-28
- **sha256 of what we fetched:** `2db4bd4c3911ab3e06dd6ae1c5b60ad09f76ee7c78308225cc541eef2702ae83` (the constitution's text on the page, not the page itself (tools/sources.py text-hash))
- **How often it changes:** When voters approve an amendment at a November election
- **How we check:** Weekly: hash the constitution's text on the page and compare with ours.
- **Refresh:** `bash data/ingest/build_state.sh`
- **Licence:** Public domain (government edicts doctrine)
- **Notes:** The Legislature's page says it is updated through November 2021. Amendments approved since then, if any, are not in it.

## Code of the District of Columbia

- **Id:** `dc-code`
- **Publisher:** Council of the District of Columbia
- **Where:** https://code.dccouncil.gov (download: https://github.com/DCCouncil/law-xml-codified)
- **Format:** The Council's codified XML, one file per section (git repository)
- **Covers:** `united-states/states/district-of-columbia/laws/`
- **What is loaded:** Every section in force
- **Edition we have:** D.C. Code current through D.C. Law 26-206 (2026-12-16), fetched 2026-12-28
- **How often it changes:** When new D.C. laws take effect, usually several times a month
- **How we check:** Weekly: compare the latest commit of the Council's newest `publication/<date>` branch with ours. The repository's default branch is not used: it stopped changing in May 2026.
- **Refresh:** `bash data/ingest/build_dc.sh`
- **Licence:** Public domain: the law itself (government edicts doctrine). The repository has no license file.
- **Notes:** Repealed, expired and transferred sections, the Council's annotations and Title 99 (reserved sections) are left out; each file keeps the history note.

## Cherry Hill Township Zoning Ordinance and amendments

- **Id:** `chnj-zoning`
- **Publisher:** Township of Cherry Hill, Department of Community Development
- **Where:** https://chnj.gov/160/Zoning-Ordinance (download: https://chnj.gov/DocumentCenter/View/11558)
- **Format:** PDFs (the compiled ordinance as text; six later amendments are scans read by OCR)
- **Covers:** `united-states/states/new-jersey/counties/camden-county/towns/cherry-hill/laws/`, `data/sections/us-nj-cherry-hill-zoning.jsonl`, `data/sources/us-nj-cherry-hill-zoning-amendments.jsonl`
- **Edition we have:** Compiled as of November 2022, plus 10 amending ordinances adopted 2024 to 2026, fetched 2026-12-17
- **How often it changes:** When the Township Council adopts a zoning ordinance, a few times a year
- **How we check:** Weekly: look for new documents on the Township's zoning page. A new ordinance needs a maintainer: the scans need OCR and the text needs reading before it goes in.
- **Refresh:** `bash data/ingest/build.sh (needs poppler-utils and tesseract-ocr; list new document ids in it first)`
- **Licence:** Public domain (government edicts doctrine)
- **Notes:** The rest of the township code is on eCode360, whose terms forbid copying by robots; it would need an export from the Township.

## Alaska Statutes

- **Id:** `ak-statutes`
- **Publisher:** the Alaska Legislature
- **Where:** https://www.akleg.gov/basis/statutes.asp (download: https://oss-data-us.vaquill.ai/v2026.09.1/us_ak_statutes.parquet)
- **Format:** One file per state in an open collection
- **Covers:** `united-states/states/alaska/laws/statutes/`
- **Edition we have:** From the September 2026 release of Open US Law, fetched 2026-12-23
- **How often it changes:** When corpora.json points at a newer release
- **How we check:** By hand for now: run the refresh command.
- **Refresh:** `python3 -I data/ingest/corpora.py build ak`
- **Licence:** The text of a state's laws is public domain (Georgia v. Public.Resource.Org, 590 U.S. 255 (2020)). The copy: Open US Law (v2026.09.1) by Vaquill AI, CC BY-NC 4.0, https://huggingface.co/datasets/vaquill/open-us-law.

## Code of Alabama 1975

- **Id:** `al-statutes`
- **Publisher:** the Alabama Legislature
- **Where:** https://alison.legislature.state.al.us/code-of-alabama (download: https://oss-data-us.vaquill.ai/v2026.09.1/us_al_statutes.parquet)
- **Format:** One file per state in an open collection
- **Covers:** `united-states/states/alabama/laws/statutes/`
- **Edition we have:** From the September 2026 release of Open US Law, fetched 2026-12-23
- **How often it changes:** When corpora.json points at a newer release
- **How we check:** By hand for now: run the refresh command.
- **Refresh:** `python3 -I data/ingest/corpora.py build al`
- **Licence:** The text of a state's laws is public domain (Georgia v. Public.Resource.Org, 590 U.S. 255 (2020)). The copy: Open US Law (v2026.09.1) by Vaquill AI, CC BY-NC 4.0, https://huggingface.co/datasets/vaquill/open-us-law.

## Arkansas Code of 1987

- **Id:** `ar-statutes`
- **Publisher:** the Arkansas Code Revision Commission
- **Where:** https://www.arkleg.state.ar.us/ (download: https://github.com/UniCourt/cic-code-ar)
- **Format:** One file per state in an open collection
- **Covers:** `united-states/states/arkansas/laws/statutes/`
- **Edition we have:** Release 78, November 2020, fetched 2026-12-23
- **How often it changes:** When corpora.json points at a newer release
- **How we check:** By hand for now: run the refresh command.
- **Refresh:** `python3 -I data/ingest/corpora.py build ar`
- **Licence:** The text of a state's laws is public domain (Georgia v. Public.Resource.Org, 590 U.S. 255 (2020)). The copy: Public.Resource.Org and UniCourt, cic-code-ar, public domain.

## Arizona Revised Statutes

- **Id:** `az-statutes`
- **Publisher:** the Arizona Legislature
- **Where:** https://www.azleg.gov/arstitle/ (download: https://oss-data-us.vaquill.ai/v2026.09.1/us_az_statutes.parquet)
- **Format:** One file per state in an open collection
- **Covers:** `united-states/states/arizona/laws/statutes/`
- **Edition we have:** From the September 2026 release of Open US Law, fetched 2026-12-23
- **How often it changes:** When corpora.json points at a newer release
- **How we check:** By hand for now: run the refresh command.
- **Refresh:** `python3 -I data/ingest/corpora.py build az`
- **Licence:** The text of a state's laws is public domain (Georgia v. Public.Resource.Org, 590 U.S. 255 (2020)). The copy: Open US Law (v2026.09.1) by Vaquill AI, CC BY-NC 4.0, https://huggingface.co/datasets/vaquill/open-us-law.

## California Codes

- **Id:** `ca-statutes`
- **Publisher:** the California Legislative Counsel
- **Where:** https://leginfo.legislature.ca.gov/faces/codes.xhtml (download: https://oss-data-us.vaquill.ai/v2026.09.1/us_ca_statutes.parquet)
- **Format:** One file per state in an open collection
- **Covers:** `united-states/states/california/laws/statutes/`
- **Edition we have:** From the September 2026 release of Open US Law, fetched 2026-12-23
- **How often it changes:** When corpora.json points at a newer release
- **How we check:** By hand for now: run the refresh command.
- **Refresh:** `python3 -I data/ingest/corpora.py build ca`
- **Licence:** The text of a state's laws is public domain (Georgia v. Public.Resource.Org, 590 U.S. 255 (2020)). The copy: Open US Law (v2026.09.1) by Vaquill AI, CC BY-NC 4.0, https://huggingface.co/datasets/vaquill/open-us-law.

## Colorado Revised Statutes

- **Id:** `co-statutes`
- **Publisher:** the Colorado Office of Legislative Legal Services
- **Where:** https://olls.info/crs/ (download: https://huggingface.co/datasets/FrankGoortani/open-us-law/resolve/5637b64e37d8686c63027171b63bad7e6e2e379c/us_co_statutes.parquet)
- **Format:** One file per state in an open collection
- **Covers:** `united-states/states/colorado/laws/statutes/`
- **Edition we have:** 2024 edition, from the July 2026 release of Open US Law, fetched 2026-12-23
- **How often it changes:** When corpora.json points at a newer release
- **How we check:** By hand for now: run the refresh command.
- **Refresh:** `python3 -I data/ingest/corpora.py build co`
- **Licence:** The text of a state's laws is public domain (Georgia v. Public.Resource.Org, 590 U.S. 255 (2020)). The copy: Open US Law (v2026.07) by Vaquill AI, CC BY 4.0, https://github.com/Vaquill-AI/open-us-law.

## General Statutes of Connecticut

- **Id:** `ct-statutes`
- **Publisher:** the Connecticut General Assembly
- **Where:** https://www.cga.ct.gov/current/pub/titles.htm (download: https://huggingface.co/datasets/docketx/us-statutes-full/resolve/3daeca4d7e7b571106c8032e636a8c757a2d5f79/data/parquet/ct-statutes.parquet)
- **Format:** One file per state in an open collection
- **Covers:** `united-states/states/connecticut/laws/statutes/`
- **Edition we have:** From the December 2026 release of docketx, fetched 2026-12-23
- **How often it changes:** When corpora.json points at a newer release
- **How we check:** By hand for now: run the refresh command.
- **Refresh:** `python3 -I data/ingest/corpora.py build ct`
- **Licence:** The text of a state's laws is public domain (Georgia v. Public.Resource.Org, 590 U.S. 255 (2020)). The copy: docketx, us-statutes-full (December 2026), CC0 1.0.

## Delaware Code

- **Id:** `de-statutes`
- **Publisher:** the Delaware General Assembly
- **Where:** https://delcode.delaware.gov/ (download: https://oss-data-us.vaquill.ai/v2026.09.1/us_de_statutes.parquet)
- **Format:** One file per state in an open collection
- **Covers:** `united-states/states/delaware/laws/statutes/`
- **Edition we have:** From the September 2026 release of Open US Law, fetched 2026-12-23
- **How often it changes:** When corpora.json points at a newer release
- **How we check:** By hand for now: run the refresh command.
- **Refresh:** `python3 -I data/ingest/corpora.py build de`
- **Licence:** The text of a state's laws is public domain (Georgia v. Public.Resource.Org, 590 U.S. 255 (2020)). The copy: Open US Law (v2026.09.1) by Vaquill AI, CC BY-NC 4.0, https://huggingface.co/datasets/vaquill/open-us-law.

## Florida Statutes

- **Id:** `fl-statutes`
- **Publisher:** the Florida Legislature
- **Where:** https://www.flsenate.gov/Laws/Statutes (download: https://oss-data-us.vaquill.ai/v2026.09.1/us_fl_statutes.parquet)
- **Format:** One file per state in an open collection
- **Covers:** `united-states/states/florida/laws/statutes/`
- **Edition we have:** From the September 2026 release of Open US Law, fetched 2026-12-23
- **How often it changes:** When corpora.json points at a newer release
- **How we check:** By hand for now: run the refresh command.
- **Refresh:** `python3 -I data/ingest/corpora.py build fl`
- **Licence:** The text of a state's laws is public domain (Georgia v. Public.Resource.Org, 590 U.S. 255 (2020)). The copy: Open US Law (v2026.09.1) by Vaquill AI, CC BY-NC 4.0, https://huggingface.co/datasets/vaquill/open-us-law.

## Official Code of Georgia

- **Id:** `ga-statutes`
- **Publisher:** the Georgia General Assembly
- **Where:** https://www.legis.ga.gov/ (download: https://github.com/UniCourt/cic-code-ga)
- **Format:** One file per state in an open collection
- **Covers:** `united-states/states/georgia/laws/statutes/`
- **Edition we have:** Release 86, November 2022, fetched 2026-12-23
- **How often it changes:** When corpora.json points at a newer release
- **How we check:** By hand for now: run the refresh command.
- **Refresh:** `python3 -I data/ingest/corpora.py build ga`
- **Licence:** The text of a state's laws is public domain (Georgia v. Public.Resource.Org, 590 U.S. 255 (2020)). The copy: Public.Resource.Org and UniCourt, cic-code-ga, public domain.

## Hawaii Revised Statutes

- **Id:** `hi-statutes`
- **Publisher:** the Hawaii State Legislature
- **Where:** https://data.capitol.hawaii.gov/hrsall/ (download: https://oss-data-us.vaquill.ai/v2026.09.1/us_hi_statutes.parquet)
- **Format:** One file per state in an open collection
- **Covers:** `united-states/states/hawaii/laws/statutes/`
- **Edition we have:** From the September 2026 release of Open US Law, fetched 2026-12-23
- **How often it changes:** When corpora.json points at a newer release
- **How we check:** By hand for now: run the refresh command.
- **Refresh:** `python3 -I data/ingest/corpora.py build hi`
- **Licence:** The text of a state's laws is public domain (Georgia v. Public.Resource.Org, 590 U.S. 255 (2020)). The copy: Open US Law (v2026.09.1) by Vaquill AI, CC BY-NC 4.0, https://huggingface.co/datasets/vaquill/open-us-law.

## Iowa Code

- **Id:** `ia-statutes`
- **Publisher:** the Iowa Legislature
- **Where:** https://www.legis.iowa.gov/law/iowaCode (download: https://oss-data-us.vaquill.ai/v2026.09.1/us_ia_statutes.parquet)
- **Format:** One file per state in an open collection
- **Covers:** `united-states/states/iowa/laws/statutes/`
- **Edition we have:** From the September 2026 release of Open US Law, fetched 2026-12-23
- **How often it changes:** When corpora.json points at a newer release
- **How we check:** By hand for now: run the refresh command.
- **Refresh:** `python3 -I data/ingest/corpora.py build ia`
- **Licence:** The text of a state's laws is public domain (Georgia v. Public.Resource.Org, 590 U.S. 255 (2020)). The copy: Open US Law (v2026.09.1) by Vaquill AI, CC BY-NC 4.0, https://huggingface.co/datasets/vaquill/open-us-law.

## Idaho Code

- **Id:** `id-statutes`
- **Publisher:** the Idaho Legislature
- **Where:** https://legislature.idaho.gov/statutesrules/idstat/ (download: https://oss-data-us.vaquill.ai/v2026.09.1/us_id_statutes.parquet)
- **Format:** One file per state in an open collection
- **Covers:** `united-states/states/idaho/laws/statutes/`
- **Edition we have:** From the September 2026 release of Open US Law, fetched 2026-12-23
- **How often it changes:** When corpora.json points at a newer release
- **How we check:** By hand for now: run the refresh command.
- **Refresh:** `python3 -I data/ingest/corpora.py build id`
- **Licence:** The text of a state's laws is public domain (Georgia v. Public.Resource.Org, 590 U.S. 255 (2020)). The copy: Open US Law (v2026.09.1) by Vaquill AI, CC BY-NC 4.0, https://huggingface.co/datasets/vaquill/open-us-law.

## Illinois Compiled Statutes

- **Id:** `il-statutes`
- **Publisher:** the Illinois General Assembly
- **Where:** https://www.ilga.gov/legislation/ilcs/ilcs.asp (download: https://oss-data-us.vaquill.ai/v2026.09.1/us_il_statutes.parquet)
- **Format:** One file per state in an open collection
- **Covers:** `united-states/states/illinois/laws/statutes/`
- **Edition we have:** From the September 2026 release of Open US Law, fetched 2026-12-23
- **How often it changes:** When corpora.json points at a newer release
- **How we check:** By hand for now: run the refresh command.
- **Refresh:** `python3 -I data/ingest/corpora.py build il`
- **Licence:** The text of a state's laws is public domain (Georgia v. Public.Resource.Org, 590 U.S. 255 (2020)). The copy: Open US Law (v2026.09.1) by Vaquill AI, CC BY-NC 4.0, https://huggingface.co/datasets/vaquill/open-us-law.

## Indiana Code

- **Id:** `in-statutes`
- **Publisher:** the Indiana General Assembly
- **Where:** https://iga.in.gov/laws/2026/ic/titles/1 (download: https://oss-data-us.vaquill.ai/v2026.09.1/us_in_statutes.parquet)
- **Format:** One file per state in an open collection
- **Covers:** `united-states/states/indiana/laws/statutes/`
- **Edition we have:** From the September 2026 release of Open US Law, fetched 2026-12-23
- **How often it changes:** When corpora.json points at a newer release
- **How we check:** By hand for now: run the refresh command.
- **Refresh:** `python3 -I data/ingest/corpora.py build in`
- **Licence:** The text of a state's laws is public domain (Georgia v. Public.Resource.Org, 590 U.S. 255 (2020)). The copy: Open US Law (v2026.09.1) by Vaquill AI, CC BY-NC 4.0, https://huggingface.co/datasets/vaquill/open-us-law.

## Kansas Statutes Annotated

- **Id:** `ks-statutes`
- **Publisher:** the Kansas Revisor of Statutes
- **Where:** https://ksrevisor.gov/statutes/ksa.html (download: https://huggingface.co/datasets/docketx/us-statutes/resolve/c5d335e0029a65b400fbe37392e9c31e3590dca6/data/ks/statutes.jsonl.gz)
- **Format:** One file per state in an open collection
- **Covers:** `united-states/states/kansas/laws/statutes/`
- **Edition we have:** From the September 2026 release of docketx, fetched 2026-12-23
- **How often it changes:** When corpora.json points at a newer release
- **How we check:** By hand for now: run the refresh command.
- **Refresh:** `python3 -I data/ingest/corpora.py build ks`
- **Licence:** The text of a state's laws is public domain (Georgia v. Public.Resource.Org, 590 U.S. 255 (2020)). The copy: docketx, us-statutes (September 2026), CC0 1.0.

## Kentucky Revised Statutes

- **Id:** `ky-statutes`
- **Publisher:** the Kentucky Legislative Research Commission
- **Where:** https://apps.legislature.ky.gov/law/statutes/ (download: https://oss-data-us.vaquill.ai/v2026.09.1/us_ky_statutes.parquet)
- **Format:** One file per state in an open collection
- **Covers:** `united-states/states/kentucky/laws/statutes/`
- **Edition we have:** From the September 2026 release of Open US Law, fetched 2026-12-23
- **How often it changes:** When corpora.json points at a newer release
- **How we check:** By hand for now: run the refresh command.
- **Refresh:** `python3 -I data/ingest/corpora.py build ky`
- **Licence:** The text of a state's laws is public domain (Georgia v. Public.Resource.Org, 590 U.S. 255 (2020)). The copy: Open US Law (v2026.09.1) by Vaquill AI, CC BY-NC 4.0, https://huggingface.co/datasets/vaquill/open-us-law.

## Louisiana Laws

- **Id:** `la-statutes`
- **Publisher:** the Louisiana State Legislature
- **Where:** https://legis.la.gov/Legis/Laws_Toc.aspx?folder=75 (download: https://oss-data-us.vaquill.ai/v2026.09.1/us_la_statutes.parquet)
- **Format:** One file per state in an open collection
- **Covers:** `united-states/states/louisiana/laws/statutes/`
- **Edition we have:** From the September 2026 release of Open US Law, fetched 2026-12-23
- **How often it changes:** When corpora.json points at a newer release
- **How we check:** By hand for now: run the refresh command.
- **Refresh:** `python3 -I data/ingest/corpora.py build la`
- **Licence:** The text of a state's laws is public domain (Georgia v. Public.Resource.Org, 590 U.S. 255 (2020)). The copy: Open US Law (v2026.09.1) by Vaquill AI, CC BY-NC 4.0, https://huggingface.co/datasets/vaquill/open-us-law.

## Massachusetts General Laws

- **Id:** `ma-statutes`
- **Publisher:** the Massachusetts General Court
- **Where:** https://malegislature.gov/Laws/GeneralLaws (download: https://oss-data-us.vaquill.ai/v2026.09.1/us_ma_statutes.parquet)
- **Format:** One file per state in an open collection
- **Covers:** `united-states/states/massachusetts/laws/statutes/`
- **Edition we have:** From the September 2026 release of Open US Law, fetched 2026-12-23
- **How often it changes:** When corpora.json points at a newer release
- **How we check:** By hand for now: run the refresh command.
- **Refresh:** `python3 -I data/ingest/corpora.py build ma`
- **Licence:** The text of a state's laws is public domain (Georgia v. Public.Resource.Org, 590 U.S. 255 (2020)). The copy: Open US Law (v2026.09.1) by Vaquill AI, CC BY-NC 4.0, https://huggingface.co/datasets/vaquill/open-us-law.

## Maryland Code

- **Id:** `md-statutes`
- **Publisher:** the Maryland General Assembly
- **Where:** https://mgaleg.maryland.gov/mgawebsite/Laws/Statutes (download: https://oss-data-us.vaquill.ai/v2026.09.1/us_md_statutes.parquet)
- **Format:** One file per state in an open collection
- **Covers:** `united-states/states/maryland/laws/statutes/`
- **Edition we have:** From the September 2026 release of Open US Law, fetched 2026-12-23
- **How often it changes:** When corpora.json points at a newer release
- **How we check:** By hand for now: run the refresh command.
- **Refresh:** `python3 -I data/ingest/corpora.py build md`
- **Licence:** The text of a state's laws is public domain (Georgia v. Public.Resource.Org, 590 U.S. 255 (2020)). The copy: Open US Law (v2026.09.1) by Vaquill AI, CC BY-NC 4.0, https://huggingface.co/datasets/vaquill/open-us-law.

## Maine Revised Statutes

- **Id:** `me-statutes`
- **Publisher:** the Maine Legislature
- **Where:** https://mainelegislature.org/statutes/ (download: https://oss-data-us.vaquill.ai/v2026.09.1/us_me_statutes.parquet)
- **Format:** One file per state in an open collection
- **Covers:** `united-states/states/maine/laws/statutes/`
- **Edition we have:** From the September 2026 release of Open US Law, fetched 2026-12-23
- **How often it changes:** When corpora.json points at a newer release
- **How we check:** By hand for now: run the refresh command.
- **Refresh:** `python3 -I data/ingest/corpora.py build me`
- **Licence:** The text of a state's laws is public domain (Georgia v. Public.Resource.Org, 590 U.S. 255 (2020)). The copy: Open US Law (v2026.09.1) by Vaquill AI, CC BY-NC 4.0, https://huggingface.co/datasets/vaquill/open-us-law.

## Michigan Compiled Laws

- **Id:** `mi-statutes`
- **Publisher:** the Michigan Legislature
- **Where:** https://www.legislature.mi.gov/Laws/ChapterIndex (download: https://oss-data-us.vaquill.ai/v2026.09.1/us_mi_statutes.parquet)
- **Format:** One file per state in an open collection
- **Covers:** `united-states/states/michigan/laws/statutes/`
- **Edition we have:** From the September 2026 release of Open US Law, fetched 2026-12-23
- **How often it changes:** When corpora.json points at a newer release
- **How we check:** By hand for now: run the refresh command.
- **Refresh:** `python3 -I data/ingest/corpora.py build mi`
- **Licence:** The text of a state's laws is public domain (Georgia v. Public.Resource.Org, 590 U.S. 255 (2020)). The copy: Open US Law (v2026.09.1) by Vaquill AI, CC BY-NC 4.0, https://huggingface.co/datasets/vaquill/open-us-law.

## Minnesota Statutes

- **Id:** `mn-statutes`
- **Publisher:** the Minnesota Revisor of Statutes
- **Where:** https://www.revisor.mn.gov/statutes/ (download: https://oss-data-us.vaquill.ai/v2026.09.1/us_mn_statutes.parquet)
- **Format:** One file per state in an open collection
- **Covers:** `united-states/states/minnesota/laws/statutes/`
- **Edition we have:** From the September 2026 release of Open US Law, fetched 2026-12-23
- **How often it changes:** When corpora.json points at a newer release
- **How we check:** By hand for now: run the refresh command.
- **Refresh:** `python3 -I data/ingest/corpora.py build mn`
- **Licence:** The text of a state's laws is public domain (Georgia v. Public.Resource.Org, 590 U.S. 255 (2020)). The copy: Open US Law (v2026.09.1) by Vaquill AI, CC BY-NC 4.0, https://huggingface.co/datasets/vaquill/open-us-law.

## Revised Statutes of Missouri

- **Id:** `mo-statutes`
- **Publisher:** the Missouri Revisor of Statutes
- **Where:** https://revisor.mo.gov/main/Home.aspx (download: https://oss-data-us.vaquill.ai/v2026.09.1/us_mo_statutes.parquet)
- **Format:** One file per state in an open collection
- **Covers:** `united-states/states/missouri/laws/statutes/`
- **Edition we have:** From the September 2026 release of Open US Law, fetched 2026-12-23
- **How often it changes:** When corpora.json points at a newer release
- **How we check:** By hand for now: run the refresh command.
- **Refresh:** `python3 -I data/ingest/corpora.py build mo`
- **Licence:** The text of a state's laws is public domain (Georgia v. Public.Resource.Org, 590 U.S. 255 (2020)). The copy: Open US Law (v2026.09.1) by Vaquill AI, CC BY-NC 4.0, https://huggingface.co/datasets/vaquill/open-us-law.

## Mississippi Code of 1972

- **Id:** `ms-statutes`
- **Publisher:** the Mississippi Legislature
- **Where:** https://www.sos.ms.gov/ (download: https://github.com/UniCourt/cic-code-ms)
- **Format:** One file per state in an open collection
- **Covers:** `united-states/states/mississippi/laws/statutes/`
- **Edition we have:** Release 78, July 2020, fetched 2026-12-23
- **How often it changes:** When corpora.json points at a newer release
- **How we check:** By hand for now: run the refresh command.
- **Refresh:** `python3 -I data/ingest/corpora.py build ms`
- **Licence:** The text of a state's laws is public domain (Georgia v. Public.Resource.Org, 590 U.S. 255 (2020)). The copy: Public.Resource.Org and UniCourt, cic-code-ms, public domain.

## Montana Code Annotated

- **Id:** `mt-statutes`
- **Publisher:** the Montana Legislature
- **Where:** https://mca.legmt.gov/ (download: https://oss-data-us.vaquill.ai/v2026.09.1/us_mt_statutes.parquet)
- **Format:** One file per state in an open collection
- **Covers:** `united-states/states/montana/laws/statutes/`
- **Edition we have:** From the September 2026 release of Open US Law, fetched 2026-12-23
- **How often it changes:** When corpora.json points at a newer release
- **How we check:** By hand for now: run the refresh command.
- **Refresh:** `python3 -I data/ingest/corpora.py build mt`
- **Licence:** The text of a state's laws is public domain (Georgia v. Public.Resource.Org, 590 U.S. 255 (2020)). The copy: Open US Law (v2026.09.1) by Vaquill AI, CC BY-NC 4.0, https://huggingface.co/datasets/vaquill/open-us-law.

## North Carolina General Statutes

- **Id:** `nc-statutes`
- **Publisher:** the North Carolina General Assembly
- **Where:** https://www.ncleg.gov/Laws/GeneralStatutes (download: https://oss-data-us.vaquill.ai/v2026.09.1/us_nc_statutes.parquet)
- **Format:** One file per state in an open collection
- **Covers:** `united-states/states/north-carolina/laws/statutes/`
- **Edition we have:** From the September 2026 release of Open US Law, fetched 2026-12-23
- **How often it changes:** When corpora.json points at a newer release
- **How we check:** By hand for now: run the refresh command.
- **Refresh:** `python3 -I data/ingest/corpora.py build nc`
- **Licence:** The text of a state's laws is public domain (Georgia v. Public.Resource.Org, 590 U.S. 255 (2020)). The copy: Open US Law (v2026.09.1) by Vaquill AI, CC BY-NC 4.0, https://huggingface.co/datasets/vaquill/open-us-law.

## North Dakota Century Code

- **Id:** `nd-statutes`
- **Publisher:** the North Dakota Legislative Branch
- **Where:** https://ndlegis.gov/cencode (download: https://huggingface.co/datasets/docketx/us-statutes-full/resolve/3daeca4d7e7b571106c8032e636a8c757a2d5f79/data/parquet/nd-statutes.parquet)
- **Format:** One file per state in an open collection
- **Covers:** `united-states/states/north-dakota/laws/statutes/`
- **Edition we have:** From the December 2026 release of docketx, fetched 2026-12-23
- **How often it changes:** When corpora.json points at a newer release
- **How we check:** By hand for now: run the refresh command.
- **Refresh:** `python3 -I data/ingest/corpora.py build nd`
- **Licence:** The text of a state's laws is public domain (Georgia v. Public.Resource.Org, 590 U.S. 255 (2020)). The copy: docketx, us-statutes-full (December 2026), CC0 1.0.

## Nebraska Revised Statutes

- **Id:** `ne-statutes`
- **Publisher:** the Nebraska Legislature
- **Where:** https://nebraskalegislature.gov/laws/browse-statutes.php (download: https://huggingface.co/datasets/docketx/us-statutes-full/resolve/3daeca4d7e7b571106c8032e636a8c757a2d5f79/data/parquet/ne-statutes.parquet)
- **Format:** One file per state in an open collection
- **Covers:** `united-states/states/nebraska/laws/statutes/`
- **Edition we have:** From the December 2026 release of docketx, fetched 2026-12-23
- **How often it changes:** When corpora.json points at a newer release
- **How we check:** By hand for now: run the refresh command.
- **Refresh:** `python3 -I data/ingest/corpora.py build ne`
- **Licence:** The text of a state's laws is public domain (Georgia v. Public.Resource.Org, 590 U.S. 255 (2020)). The copy: docketx, us-statutes-full (December 2026), CC0 1.0.

## New Hampshire Revised Statutes

- **Id:** `nh-statutes`
- **Publisher:** the New Hampshire General Court
- **Where:** https://gc.nh.gov/rsa/html/indexes/default.html (download: https://oss-data-us.vaquill.ai/v2026.09.1/us_nh_statutes.parquet)
- **Format:** One file per state in an open collection
- **Covers:** `united-states/states/new-hampshire/laws/statutes/`
- **Edition we have:** From the September 2026 release of Open US Law, fetched 2026-12-23
- **How often it changes:** When corpora.json points at a newer release
- **How we check:** By hand for now: run the refresh command.
- **Refresh:** `python3 -I data/ingest/corpora.py build nh`
- **Licence:** The text of a state's laws is public domain (Georgia v. Public.Resource.Org, 590 U.S. 255 (2020)). The copy: Open US Law (v2026.09.1) by Vaquill AI, CC BY-NC 4.0, https://huggingface.co/datasets/vaquill/open-us-law.

## New Mexico Statutes

- **Id:** `nm-statutes`
- **Publisher:** the New Mexico Compilation Commission
- **Where:** https://nmonesource.com/nmos/nmsa/en/nav_date.do (download: https://oss-data-us.vaquill.ai/v2026.09.1/us_nm_statutes.parquet)
- **Format:** One file per state in an open collection
- **Covers:** `united-states/states/new-mexico/laws/statutes/`
- **Edition we have:** From the September 2026 release of Open US Law, fetched 2026-12-23
- **How often it changes:** When corpora.json points at a newer release
- **How we check:** By hand for now: run the refresh command.
- **Refresh:** `python3 -I data/ingest/corpora.py build nm`
- **Licence:** The text of a state's laws is public domain (Georgia v. Public.Resource.Org, 590 U.S. 255 (2020)). The copy: Open US Law (v2026.09.1) by Vaquill AI, CC BY-NC 4.0, https://huggingface.co/datasets/vaquill/open-us-law.

## Nevada Revised Statutes

- **Id:** `nv-statutes`
- **Publisher:** the Nevada Legislative Counsel Bureau
- **Where:** https://www.leg.state.nv.us/NRS/ (download: https://oss-data-us.vaquill.ai/v2026.09.1/us_nv_statutes.parquet)
- **Format:** One file per state in an open collection
- **Covers:** `united-states/states/nevada/laws/statutes/`
- **Edition we have:** From the September 2026 release of Open US Law, fetched 2026-12-23
- **How often it changes:** When corpora.json points at a newer release
- **How we check:** By hand for now: run the refresh command.
- **Refresh:** `python3 -I data/ingest/corpora.py build nv`
- **Licence:** The text of a state's laws is public domain (Georgia v. Public.Resource.Org, 590 U.S. 255 (2020)). The copy: Open US Law (v2026.09.1) by Vaquill AI, CC BY-NC 4.0, https://huggingface.co/datasets/vaquill/open-us-law.

## Laws of New York

- **Id:** `ny-statutes`
- **Publisher:** the New York State Senate
- **Where:** https://www.nysenate.gov/legislation/laws (download: https://oss-data-us.vaquill.ai/v2026.09.1/us_ny_statutes.parquet)
- **Format:** One file per state in an open collection
- **Covers:** `united-states/states/new-york/laws/statutes/`
- **Edition we have:** From the September 2026 release of Open US Law, fetched 2026-12-23
- **How often it changes:** When corpora.json points at a newer release
- **How we check:** By hand for now: run the refresh command.
- **Refresh:** `python3 -I data/ingest/corpora.py build ny`
- **Licence:** The text of a state's laws is public domain (Georgia v. Public.Resource.Org, 590 U.S. 255 (2020)). The copy: Open US Law (v2026.09.1) by Vaquill AI, CC BY-NC 4.0, https://huggingface.co/datasets/vaquill/open-us-law.

## Ohio Revised Code

- **Id:** `oh-statutes`
- **Publisher:** the Ohio Legislative Service Commission
- **Where:** https://codes.ohio.gov/ohio-revised-code (download: https://oss-data-us.vaquill.ai/v2026.09.1/us_oh_statutes.parquet)
- **Format:** One file per state in an open collection
- **Covers:** `united-states/states/ohio/laws/statutes/`
- **Edition we have:** From the September 2026 release of Open US Law, fetched 2026-12-23
- **How often it changes:** When corpora.json points at a newer release
- **How we check:** By hand for now: run the refresh command.
- **Refresh:** `python3 -I data/ingest/corpora.py build oh`
- **Licence:** The text of a state's laws is public domain (Georgia v. Public.Resource.Org, 590 U.S. 255 (2020)). The copy: Open US Law (v2026.09.1) by Vaquill AI, CC BY-NC 4.0, https://huggingface.co/datasets/vaquill/open-us-law.

## Oklahoma Statutes

- **Id:** `ok-statutes`
- **Publisher:** the Oklahoma Legislature
- **Where:** https://www.oklegislature.gov/osstatuestitle.html (download: https://oss-data-us.vaquill.ai/v2026.09.1/us_ok_statutes.parquet)
- **Format:** One file per state in an open collection
- **Covers:** `united-states/states/oklahoma/laws/statutes/`
- **Edition we have:** From the September 2026 release of Open US Law, fetched 2026-12-23
- **How often it changes:** When corpora.json points at a newer release
- **How we check:** By hand for now: run the refresh command.
- **Refresh:** `python3 -I data/ingest/corpora.py build ok`
- **Licence:** The text of a state's laws is public domain (Georgia v. Public.Resource.Org, 590 U.S. 255 (2020)). The copy: Open US Law (v2026.09.1) by Vaquill AI, CC BY-NC 4.0, https://huggingface.co/datasets/vaquill/open-us-law.

## Oregon Revised Statutes

- **Id:** `or-statutes`
- **Publisher:** the Oregon Legislative Counsel Committee
- **Where:** https://www.oregonlegislature.gov/bills_laws/Pages/ORS.aspx (download: https://oss-data-us.vaquill.ai/v2026.09.1/us_or_statutes.parquet)
- **Format:** One file per state in an open collection
- **Covers:** `united-states/states/oregon/laws/statutes/`
- **Edition we have:** From the September 2026 release of Open US Law, fetched 2026-12-23
- **How often it changes:** When corpora.json points at a newer release
- **How we check:** By hand for now: run the refresh command.
- **Refresh:** `python3 -I data/ingest/corpora.py build or`
- **Licence:** The text of a state's laws is public domain (Georgia v. Public.Resource.Org, 590 U.S. 255 (2020)). The copy: Open US Law (v2026.09.1) by Vaquill AI, CC BY-NC 4.0, https://huggingface.co/datasets/vaquill/open-us-law.

## Pennsylvania Consolidated Statutes

- **Id:** `pa-statutes`
- **Publisher:** the Pennsylvania General Assembly
- **Where:** https://www.palegis.us/statutes/consolidated (download: https://oss-data-us.vaquill.ai/v2026.09.1/us_pa_statutes.parquet)
- **Format:** One file per state in an open collection
- **Covers:** `united-states/states/pennsylvania/laws/statutes/`
- **Edition we have:** From the September 2026 release of Open US Law, fetched 2026-12-23
- **How often it changes:** When corpora.json points at a newer release
- **How we check:** By hand for now: run the refresh command.
- **Refresh:** `python3 -I data/ingest/corpora.py build pa`
- **Licence:** The text of a state's laws is public domain (Georgia v. Public.Resource.Org, 590 U.S. 255 (2020)). The copy: Open US Law (v2026.09.1) by Vaquill AI, CC BY-NC 4.0, https://huggingface.co/datasets/vaquill/open-us-law.

## Rhode Island General Laws

- **Id:** `ri-statutes`
- **Publisher:** the Rhode Island General Assembly
- **Where:** https://webserver.rilegislature.gov/Statutes/Statutes.html (download: https://huggingface.co/datasets/docketx/us-statutes-full/resolve/3daeca4d7e7b571106c8032e636a8c757a2d5f79/data/parquet/ri-statutes.parquet)
- **Format:** One file per state in an open collection
- **Covers:** `united-states/states/rhode-island/laws/statutes/`
- **Edition we have:** From the December 2026 release of docketx, fetched 2026-12-23
- **How often it changes:** When corpora.json points at a newer release
- **How we check:** By hand for now: run the refresh command.
- **Refresh:** `python3 -I data/ingest/corpora.py build ri`
- **Licence:** The text of a state's laws is public domain (Georgia v. Public.Resource.Org, 590 U.S. 255 (2020)). The copy: docketx, us-statutes-full (December 2026), CC0 1.0.

## South Carolina Code of Laws

- **Id:** `sc-statutes`
- **Publisher:** the South Carolina Legislature
- **Where:** https://www.scstatehouse.gov/code/statmast.php (download: https://oss-data-us.vaquill.ai/v2026.09.1/us_sc_statutes.parquet)
- **Format:** One file per state in an open collection
- **Covers:** `united-states/states/south-carolina/laws/statutes/`
- **Edition we have:** From the September 2026 release of Open US Law, fetched 2026-12-23
- **How often it changes:** When corpora.json points at a newer release
- **How we check:** By hand for now: run the refresh command.
- **Refresh:** `python3 -I data/ingest/corpora.py build sc`
- **Licence:** The text of a state's laws is public domain (Georgia v. Public.Resource.Org, 590 U.S. 255 (2020)). The copy: Open US Law (v2026.09.1) by Vaquill AI, CC BY-NC 4.0, https://huggingface.co/datasets/vaquill/open-us-law.

## South Dakota Codified Laws

- **Id:** `sd-statutes`
- **Publisher:** the South Dakota Legislature
- **Where:** https://sdlegislature.gov/Statutes (download: https://oss-data-us.vaquill.ai/v2026.09.1/us_sd_statutes.parquet)
- **Format:** One file per state in an open collection
- **Covers:** `united-states/states/south-dakota/laws/statutes/`
- **Edition we have:** From the September 2026 release of Open US Law, fetched 2026-12-23
- **How often it changes:** When corpora.json points at a newer release
- **How we check:** By hand for now: run the refresh command.
- **Refresh:** `python3 -I data/ingest/corpora.py build sd`
- **Licence:** The text of a state's laws is public domain (Georgia v. Public.Resource.Org, 590 U.S. 255 (2020)). The copy: Open US Law (v2026.09.1) by Vaquill AI, CC BY-NC 4.0, https://huggingface.co/datasets/vaquill/open-us-law.

## Tennessee Code

- **Id:** `tn-statutes`
- **Publisher:** the Tennessee Code Commission
- **Where:** https://www.capitol.tn.gov/ (download: https://github.com/UniCourt/cic-code-tn)
- **Format:** One file per state in an open collection
- **Covers:** `united-states/states/tennessee/laws/statutes/`
- **Edition we have:** Release 76, May 2021, fetched 2026-12-23
- **How often it changes:** When corpora.json points at a newer release
- **How we check:** By hand for now: run the refresh command.
- **Refresh:** `python3 -I data/ingest/corpora.py build tn`
- **Licence:** The text of a state's laws is public domain (Georgia v. Public.Resource.Org, 590 U.S. 255 (2020)). The copy: Public.Resource.Org and UniCourt, cic-code-tn, public domain.

## Texas Statutes

- **Id:** `tx-statutes`
- **Publisher:** the Texas Legislative Council
- **Where:** https://statutes.capitol.texas.gov/ (download: https://oss-data-us.vaquill.ai/v2026.09.1/us_tx_statutes.parquet)
- **Format:** One file per state in an open collection
- **Covers:** `united-states/states/texas/laws/statutes/`
- **Edition we have:** From the September 2026 release of Open US Law, fetched 2026-12-23
- **How often it changes:** When corpora.json points at a newer release
- **How we check:** By hand for now: run the refresh command.
- **Refresh:** `python3 -I data/ingest/corpora.py build tx`
- **Licence:** The text of a state's laws is public domain (Georgia v. Public.Resource.Org, 590 U.S. 255 (2020)). The copy: Open US Law (v2026.09.1) by Vaquill AI, CC BY-NC 4.0, https://huggingface.co/datasets/vaquill/open-us-law.

## Constitution of the United States

- **Id:** `us-constitution`
- **Publisher:** U.S. Government Publishing Office (House Document 110-50)
- **Where:** https://www.govinfo.gov/app/details/CDOC-110hdoc50 (download: https://www.govinfo.gov/content/pkg/CDOC-110hdoc50/html/CDOC-110hdoc50.htm)
- **Format:** HTML text of the printed House Document
- **Covers:** `united-states/laws/constitution/`
- **Edition we have:** As amended through the 27th Amendment (1992), H. Doc. 110-50, fetched 2026-12-28
- **sha256 of what we fetched:** `e8a9606e762ea07e1975dad91574e1c69b42b0caf37d8f6e3d193b207e8721da` (the HTML file)
- **How often it changes:** Only when an amendment is ratified (last: 1992)
- **How we check:** By hand: an amendment is national news, and the build script refetches the text anyway.
- **Refresh:** `bash data/ingest/build_national.sh`
- **Licence:** Public domain (17 U.S.C. 105)

## Utah Code

- **Id:** `ut-statutes`
- **Publisher:** the Utah Legislature
- **Where:** https://le.utah.gov/xcode/code.html (download: https://oss-data-us.vaquill.ai/v2026.09.1/us_ut_statutes.parquet)
- **Format:** One file per state in an open collection
- **Covers:** `united-states/states/utah/laws/statutes/`
- **Edition we have:** From the September 2026 release of Open US Law, fetched 2026-12-23
- **How often it changes:** When corpora.json points at a newer release
- **How we check:** By hand for now: run the refresh command.
- **Refresh:** `python3 -I data/ingest/corpora.py build ut`
- **Licence:** The text of a state's laws is public domain (Georgia v. Public.Resource.Org, 590 U.S. 255 (2020)). The copy: Open US Law (v2026.09.1) by Vaquill AI, CC BY-NC 4.0, https://huggingface.co/datasets/vaquill/open-us-law.

## Code of Virginia

- **Id:** `va-statutes`
- **Publisher:** the Virginia Code Commission
- **Where:** https://law.lis.virginia.gov/vacode/ (download: https://oss-data-us.vaquill.ai/v2026.09.1/us_va_statutes.parquet)
- **Format:** One file per state in an open collection
- **Covers:** `united-states/states/virginia/laws/statutes/`
- **Edition we have:** From the September 2026 release of Open US Law, fetched 2026-12-23
- **How often it changes:** When corpora.json points at a newer release
- **How we check:** By hand for now: run the refresh command.
- **Refresh:** `python3 -I data/ingest/corpora.py build va`
- **Licence:** The text of a state's laws is public domain (Georgia v. Public.Resource.Org, 590 U.S. 255 (2020)). The copy: Open US Law (v2026.09.1) by Vaquill AI, CC BY-NC 4.0, https://huggingface.co/datasets/vaquill/open-us-law.

## Vermont Statutes

- **Id:** `vt-statutes`
- **Publisher:** the Vermont General Assembly
- **Where:** https://legislature.vermont.gov/statutes/ (download: https://oss-data-us.vaquill.ai/v2026.09.1/us_vt_statutes.parquet)
- **Format:** One file per state in an open collection
- **Covers:** `united-states/states/vermont/laws/statutes/`
- **Edition we have:** From the September 2026 release of Open US Law, fetched 2026-12-23
- **How often it changes:** When corpora.json points at a newer release
- **How we check:** By hand for now: run the refresh command.
- **Refresh:** `python3 -I data/ingest/corpora.py build vt`
- **Licence:** The text of a state's laws is public domain (Georgia v. Public.Resource.Org, 590 U.S. 255 (2020)). The copy: Open US Law (v2026.09.1) by Vaquill AI, CC BY-NC 4.0, https://huggingface.co/datasets/vaquill/open-us-law.

## Revised Code of Washington

- **Id:** `wa-statutes`
- **Publisher:** the Washington State Code Reviser
- **Where:** https://app.leg.wa.gov/rcw/ (download: https://oss-data-us.vaquill.ai/v2026.09.1/us_wa_statutes.parquet)
- **Format:** One file per state in an open collection
- **Covers:** `united-states/states/washington/laws/statutes/`
- **Edition we have:** From the September 2026 release of Open US Law, fetched 2026-12-23
- **How often it changes:** When corpora.json points at a newer release
- **How we check:** By hand for now: run the refresh command.
- **Refresh:** `python3 -I data/ingest/corpora.py build wa`
- **Licence:** The text of a state's laws is public domain (Georgia v. Public.Resource.Org, 590 U.S. 255 (2020)). The copy: Open US Law (v2026.09.1) by Vaquill AI, CC BY-NC 4.0, https://huggingface.co/datasets/vaquill/open-us-law.

## Wisconsin Statutes

- **Id:** `wi-statutes`
- **Publisher:** the Wisconsin Legislature
- **Where:** https://docs.legis.wisconsin.gov/statutes/statutes (download: https://oss-data-us.vaquill.ai/v2026.09.1/us_wi_statutes.parquet)
- **Format:** One file per state in an open collection
- **Covers:** `united-states/states/wisconsin/laws/statutes/`
- **Edition we have:** From the September 2026 release of Open US Law, fetched 2026-12-23
- **How often it changes:** When corpora.json points at a newer release
- **How we check:** By hand for now: run the refresh command.
- **Refresh:** `python3 -I data/ingest/corpora.py build wi`
- **Licence:** The text of a state's laws is public domain (Georgia v. Public.Resource.Org, 590 U.S. 255 (2020)). The copy: Open US Law (v2026.09.1) by Vaquill AI, CC BY-NC 4.0, https://huggingface.co/datasets/vaquill/open-us-law.

## West Virginia Code

- **Id:** `wv-statutes`
- **Publisher:** the West Virginia Legislature
- **Where:** https://code.wvlegislature.gov/ (download: https://oss-data-us.vaquill.ai/v2026.09.1/us_wv_statutes.parquet)
- **Format:** One file per state in an open collection
- **Covers:** `united-states/states/west-virginia/laws/statutes/`
- **Edition we have:** From the September 2026 release of Open US Law, fetched 2026-12-23
- **How often it changes:** When corpora.json points at a newer release
- **How we check:** By hand for now: run the refresh command.
- **Refresh:** `python3 -I data/ingest/corpora.py build wv`
- **Licence:** The text of a state's laws is public domain (Georgia v. Public.Resource.Org, 590 U.S. 255 (2020)). The copy: Open US Law (v2026.09.1) by Vaquill AI, CC BY-NC 4.0, https://huggingface.co/datasets/vaquill/open-us-law.

## Wyoming Statutes

- **Id:** `wy-statutes`
- **Publisher:** the Wyoming Legislature
- **Where:** https://wyoleg.gov/stateStatutes (download: https://oss-data-us.vaquill.ai/v2026.09.1/us_wy_statutes.parquet)
- **Format:** One file per state in an open collection
- **Covers:** `united-states/states/wyoming/laws/statutes/`
- **Edition we have:** From the September 2026 release of Open US Law, fetched 2026-12-23
- **How often it changes:** When corpora.json points at a newer release
- **How we check:** By hand for now: run the refresh command.
- **Refresh:** `python3 -I data/ingest/corpora.py build wy`
- **Licence:** The text of a state's laws is public domain (Georgia v. Public.Resource.Org, 590 U.S. 255 (2020)). The copy: Open US Law (v2026.09.1) by Vaquill AI, CC BY-NC 4.0, https://huggingface.co/datasets/vaquill/open-us-law.

## LOCUS: Local Ordinance Corpus for the United States

- **Id:** `locus`
- **Publisher:** UC Berkeley (Peskoff, Barrow, Vu and Davenport), on the Hugging Face Hub
- **Where:** https://huggingface.co/datasets/LocalLaws/LOCUS-v1 (download: https://huggingface.co/datasets/LocalLaws/LOCUS-v1/tree/main)
- **Format:** Parquet (sections/*.parquet, counties/data.parquet), plus jurisdiction tables from github.com/transpAIrency/LOCUS
- **Covers:** `united-states/**/laws/*-locus/`
- **Edition we have:** LOCUS v1.1: 2,359 city and county codes (one per county), collected as PDFs and read by OCR, mostly spring 2026, fetched 2026-12-20
- **How often it changes:** When the LOCUS team publishes a new release (no schedule; they say they intend to maintain it)
- **How we check:** Weekly: compare the dataset's latest revision on the Hub with ours. Each LOCUS code folder (laws/city-code-locus/, laws/county-code-locus/) names this dataset as its source.
- **Refresh:** `bash data/ingest/build_local.sh (needs curl and pip install pyarrow; downloads about 1.3 GB)`
- **Licence:** CC BY-NC 4.0 for LOCUS's corpus (credit, non-commercial; see LICENSE.md in each LOCUS code folder, or data/locus/LICENSE.md). The ordinances themselves are public domain.
- **Notes:** OCR text, copied unchanged: a word or table can be misread, and a code may have been amended since LOCUS collected it. LOCUS collected about 9,900 codes; the other ~7,500 (Cherry Hill's among them, document doc_91f7aa1c57439c87357f49ae) are shared only under a signed agreement. data/locus/coverage/known-codes.csv lists them all.
