#!/usr/bin/env python3
"""Tests for the weekly law refresh (.github/workflows/refresh-laws.yml): python3 tools/test_refresh.py"""
import os
import re
import subprocess
import tempfile

import paths
import sources

# The D.C. Council publishes on the newest publication/<date> branch; its default branch and its dated
# snapshots (publication/<date>.<date>) are not where today's law is.
LISTING = """\
aaa\trefs/heads/main
bbb\trefs/heads/publication/2021-10-18
ccc\trefs/heads/publication/2021-10-18.2026-05-19
ddd\trefs/heads/publication/2026-05-23
eee\trefs/heads/publication/2026-05-23.2026-12-20
"""
assert sources.newest_branch(LISTING, "publication/<date>") == ("publication/2026-05-23", "ddd")
assert sources.newest_branch(LISTING, "main") == ("main", "aaa")
try:
    sources.newest_branch(LISTING, "release/<date>")
    raise AssertionError("a missing branch must be an error, not 'same'")
except ValueError:
    pass

with open(os.path.join(paths.ROOT, ".github", "workflows", "refresh-laws.yml"), encoding="utf-8") as f:
    workflow = f.read()

# The job's copy of the repo must hold every folder it rebuilds. The big ones it doesn't stay out, or the disk fills up.
patterns = re.search(r"^( +)sparse-checkout: \|\n((?:\1  .*\n)+)", workflow, re.M).group(2).split()
KEPT = ["united-states/laws/usc/42/ch126/12101.md", "united-states/laws/cfr/24/part-100/100.500.md",
        "united-states/states/new-jersey/laws/statutes/40/40-55d-62.md",
        "united-states/states/district-of-columbia/laws/code/1/ch2/1-204.04.md", "united-states/states/ohio/laws/statutes/README.md"]
LEFT_OUT = ["united-states/states/ohio/laws/statutes/29/2903.md",
            "united-states/states/kansas/counties/allen-county/laws/county-code-locus/01-general.md"]
with tempfile.NamedTemporaryFile("w", encoding="utf-8") as f:
    f.write("\n".join(patterns) + "\n")
    f.flush()
    r = subprocess.run(["git", "-C", paths.ROOT, "sparse-checkout", "check-rules", "--no-cone", "--rules-file", f.name],
                       input="\n".join(KEPT + LEFT_OUT) + "\n", capture_output=True, text=True, check=True)
assert r.stdout.split() == KEPT, r.stdout

# The workflow's own line that counts changed law files: records alone must give 0, without failing the step.
count = re.search(r"^ *(words=.*)$", workflow, re.M).group(1).replace("../changed.txt", "/dev/stdin")
RECORDS = " M sources/details.md\n M data/registry/codes.tsv\n M data/registry/sources.json\n"
for listing, want in ((RECORDS, "0"), (RECORDS + " M united-states/laws/cfr/2/200/200.1.md\n?? data/x.md\n", "2")):
    r = subprocess.run(["bash", "-euo", "pipefail", "-c", count + '\necho "$words"'], input=listing,
                       capture_output=True, text=True)
    assert (r.returncode, r.stdout.strip()) == (0, want), r

# A contents page whose list didn't change stays as it is when only the edition's name or date moved.
with open(os.path.join(paths.ROOT, "data", "ingest", "us_national.py"), encoding="utf-8") as f:   # it needs lxml, so take the one rule
    rule = {"re": re}
    exec(re.search(r"^def date_free.*?(?=^def )", f.read(), re.M | re.S).group(0), rule)
PAGE = "25 sections in force. Edition: {}. Source: [OLRC](https://uscode.house.gov/download/releasepoints/us/pl/{}/xml_usc18.zip).\n"
OLD = PAGE.format("Public Law 119-162 (December 12, 2026), except Public Law 119-155", "119/162not155")
for edition in ("Public Law 119-162 (December 17, 2026), except Public Law 119-155", "Public Law 119-170 (January 30, 2027)",
                "Public Law 119-170 (January 30, 2027), except for Public Laws 119-155, 119-160 and 119-161"):
    new = PAGE.format(edition, "119/170")
    assert rule["date_free"](new) == rule["date_free"](OLD), edition
    assert rule["date_free"](new.replace("25 sections", "26 sections")) != rule["date_free"](OLD)

print("The refresh rules hold.")
