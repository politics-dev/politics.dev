#!/usr/bin/env bash
# Rebuild the national layer (united-states/laws/) from the federal government's own publications,
# then refresh data/registry/index.json, data/registry/places.json and united-states/README.md.
#
#   US Code:      Office of the Law Revision Counsel, latest release point (uscode.house.gov)
#   Constitution: House Document 110-50, Government Publishing Office (www.govinfo.gov)
#   Regulations:  eCFR, Office of the Federal Register, bulk XML of every title on www.govinfo.gov
#   Court rules:  the appendices to Titles 11, 18 and 28 in the same US Code XML
#
# Everything in force is written (each title gets a toc.tsv); data/ingest/us_baseline.json picks the featured
# acts and regulations that also go into data/registry/index.json with a topic. Needs curl, unzip, python3 and lxml
# (pip install lxml). Run from the repo root: bash data/ingest/build_national.sh
# Offline reruns: USC_ZIP=/path/xml_uscAll@<release>.zip CONSTITUTION=/path/CDOC-110hdoc50.htm
#   ECFR_DIR=/path/with/titles.json/and/ECFR-title<N>.xml
# A section whose words did not change keeps its old as_of and source, so a rerun only touches what changed.
set -euo pipefail
cd "$(dirname "$0")/../.."
HERE=data/ingest
RAW=$(mktemp -d)          # downloads are untrusted input: keep them out of the repo
trap 'rm -rf "$RAW"' EXIT
python3 -I -c "import lxml" 2>/dev/null || { echo "needs lxml: pip install lxml"; exit 1; }

echo "1/5 Find the current US Code release point"
curl -fsSL -o "$RAW/download.html" https://uscode.house.gov/download.html
RELEASE=$(grep -o 'xml_uscAll@[^"]*\.zip' "$RAW/download.html" | head -1 | sed -e 's/^xml_uscAll@//' -e 's/\.zip$//')
NOTE=$(tr '\n' ' ' < "$RAW/download.html" | grep -o 'Public Law [0-9]*-[0-9]* ([A-Z][a-z]* [0-9]*, [0-9]*)[^.<]*' | head -1 | sed -e 's/except for/except/' -e 's/[[:space:]]*$//')
[ -n "$RELEASE" ] && [ -n "$NOTE" ] || { echo "could not read the release point from uscode.house.gov/download.html"; exit 1; }
echo "    release $RELEASE: $NOTE"

echo "2/5 Download the US Code XML and the Constitution"
CONGRESS=${RELEASE%%-*}; REST=${RELEASE#*-}
if [ -n "${USC_ZIP:-}" ]; then cp "$USC_ZIP" "$RAW/usc.zip"; else
  curl -fsSL -o "$RAW/usc.zip" "https://uscode.house.gov/download/releasepoints/us/pl/$CONGRESS/$REST/xml_uscAll@$RELEASE.zip"; fi
unzip -q -o "$RAW/usc.zip" -d "$RAW/xml"
if [ -n "${CONSTITUTION:-}" ]; then cp "$CONSTITUTION" "$RAW/constitution.htm"; else
  curl -fsSL -o "$RAW/constitution.htm" https://www.govinfo.gov/content/pkg/CDOC-110hdoc50/html/CDOC-110hdoc50.htm; fi

echo "3/5 Download every title of the regulations (eCFR bulk XML, govinfo.gov)"
if [ -n "${ECFR_DIR:-}" ]; then cp -r "$ECFR_DIR" "$RAW/ecfr"; else
  mkdir -p "$RAW/ecfr"
  curl -fsSL -o "$RAW/ecfr/titles.json" https://www.ecfr.gov/api/versioner/v1/titles.json
  python3 -I -c 'import json,sys; [print(t["number"]) for t in json.load(open(sys.argv[1]))["titles"] if not t.get("reserved")]' \
    "$RAW/ecfr/titles.json" > "$RAW/ecfr/list.txt"
  while read -r T; do
    curl -fsSL --retry 3 -o "$RAW/ecfr/ECFR-title$T.xml" "https://www.govinfo.gov/bulkdata/ECFR/title-$T/ECFR-title$T.xml"
  done < "$RAW/ecfr/list.txt"
fi
ECFR_DATE=$(python3 -I -c 'import json,sys; print(json.load(open(sys.argv[1]))["meta"]["date"])' "$RAW/ecfr/titles.json")
echo "    eCFR up to date as of $ECFR_DATE"

echo "4/5 Write united-states/laws/"
python3 -I "$HERE/us_national.py" --usc-xml "$RAW/xml" --constitution "$RAW/constitution.htm" \
  --config "$HERE/us_baseline.json" --release "$RELEASE" --release-note "$NOTE" \
  --ecfr-bulk "$RAW/ecfr" --ecfr-date "$ECFR_DATE" --whole --out united-states/laws
python3 -I "$HERE/verify_laws.py" usc united-states/laws "$RAW/xml"     # every character against the official XML
python3 -I "$HERE/verify_laws.py" cfr united-states/laws "$RAW/ecfr"

echo "5/5 Refresh data/registry/index.json and places.json, the place homepages and sources/"
python3 tools/laws_to_files.py
python3 tools/build_places.py
sha() { python3 -I -c 'import hashlib,sys; print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' "$1"; }
NOW=$(date -u +%Y-%m-%dT%H:%M:%SZ)
python3 tools/sources.py record us-usc "version=$RELEASE" "edition=$NOTE" "sha256=$(sha "$RAW/usc.zip")" "fetched_at=$NOW" \
  "download=https://uscode.house.gov/download/releasepoints/us/pl/$CONGRESS/$REST/xml_uscAll@$RELEASE.zip"
python3 tools/sources.py record us-constitution "sha256=$(sha "$RAW/constitution.htm")" "fetched_at=$NOW"
TITLES=$(python3 -I -c 'import json,sys; print(json.dumps({str(t["number"]): t["latest_amended_on"] for t in json.load(open(sys.argv[1]))["titles"] if not t.get("reserved")}, sort_keys=True))' "$RAW/ecfr/titles.json")
python3 tools/sources.py record us-ecfr "version=$ECFR_DATE" "edition=eCFR, up to date as of $ECFR_DATE" "titles=$TITLES" "fetched_at=$NOW"
python3 data/ingest/build_registry.py   # codes.tsv repeats each source's edition
echo done
