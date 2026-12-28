#!/usr/bin/env bash
# Rebuild the District of Columbia layer (united-states/states/district-of-columbia/laws/) from the D.C. Council's official XML of the D.C. Code
# (github.com/DCCouncil/law-xml-codified, the data behind code.dccouncil.gov), then refresh data/registry/index.json,
# places.json, README.md and sources/.
#
# Needs git, python3 and lxml (pip install lxml). Run from the repo root: bash data/ingest/build_dc.sh
# Offline reruns: DC_REPO=/path/to/a/checkout/of/law-xml-codified
# A section whose words did not change keeps its old as_of, so a rerun only touches what changed.
set -euo pipefail
cd "$(dirname "$0")/../.."
HERE=data/ingest
RAW=$(mktemp -d)          # downloads are untrusted input: keep them out of the repo
trap 'rm -rf "$RAW"' EXIT
python3 -I -c "import lxml" 2>/dev/null || { echo "needs lxml: pip install lxml"; exit 1; }
NOW=$(date -u +%Y-%m-%dT%H:%M:%SZ)

echo "1/3 Fetch the Council's XML"
if [ -n "${DC_REPO:-}" ]; then cp -r "$DC_REPO" "$RAW/dc"; else
  BRANCH=$(python3 tools/sources.py branch dc-code)   # the newest publication/<date>, not the default branch
  echo "    branch $BRANCH"
  git clone --quiet --depth 1 --branch "$BRANCH" https://github.com/DCCouncil/law-xml-codified.git "$RAW/dc"; fi
SHA=$(git -C "$RAW/dc" rev-parse HEAD)
RECENCY=$(python3 -I -c 'import re,sys; t=open(sys.argv[1],encoding="utf-8").read(); r=re.search(r"<recency through=\"([^\"]+)\"", t); l=re.search(r"<law doc=\"([^\"]+)\"", t); print(f"{l.group(1)} ({r.group(1)})")' "$RAW/dc/us/dc/council/code/index.xml")
echo "    commit $SHA, current through $RECENCY"

echo "2/3 Write united-states/states/district-of-columbia/laws/"
python3 -I "$HERE/dc_code.py" --repo "$RAW/dc" --commit "$SHA" --out united-states/states/district-of-columbia/laws
python3 -I "$HERE/verify_laws.py" dc united-states/states/district-of-columbia/laws "$RAW/dc"    # every character against the Council's XML

echo "3/3 Refresh data/registry/index.json and places.json, the place homepages and sources/"
python3 tools/laws_to_files.py
python3 tools/build_places.py
python3 tools/sources.py record dc-code "version=$SHA" "edition=D.C. Code current through $RECENCY" "fetched_at=$NOW"
python3 data/ingest/build_registry.py   # codes.tsv repeats each source's edition
echo done
