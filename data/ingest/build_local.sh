#!/usr/bin/env bash
# Rebuild the 2,359 city and county codes from LOCUS (each in its place's laws/*-code-locus/), the Local Ordinance
# Corpus for the United States (UC Berkeley), at the dataset's latest revision on the Hugging Face Hub.
#
#   Text:          huggingface.co/datasets/LocalLaws/LOCUS-v1 (sections/*.parquet, about 1.3 GB)
#   Jurisdictions: github.com/transpAIrency/LOCUS (fips_mapping/, harmonization/)
#
# Needs curl, python3 and pyarrow (pip install pyarrow). Run from the repo root:
#   bash data/ingest/build_local.sh
# Offline reruns: LOCUS_DIR=/path/with/sections+counties+README.md LOCUS_REPO=/path/to/LOCUS checkout
# Writes about 4 GB into the place folders under united-states/, and data/locus/. Every section is
# compared with the release after writing.
set -euo pipefail
cd "$(dirname "$0")/../.."
HERE=data/ingest
RAW=$(mktemp -d)          # downloads are untrusted input: keep them out of the repo
trap 'rm -rf "$RAW"' EXIT
python3 -I -c "import pyarrow" 2>/dev/null || { echo "needs pyarrow: pip install pyarrow"; exit 1; }
NOW=$(date -u +%Y-%m-%dT%H:%M:%SZ)
HUB=https://huggingface.co
DS=LocalLaws/LOCUS-v1

echo "1/3 Download LOCUS"
if [ -n "${LOCUS_DIR:-}" ]; then
  DATA=$LOCUS_DIR
  REV=$(cat "$DATA/revision.txt" 2>/dev/null || echo unknown)
else
  DATA=$RAW/locus
  mkdir -p "$DATA/sections" "$DATA/counties"
  curl -fsSL -o "$RAW/info.json" "$HUB/api/datasets/$DS"
  REV=$(python3 -I -c 'import json,sys; print(json.load(open(sys.argv[1]))["sha"])' "$RAW/info.json")
  echo "$REV" > "$DATA/revision.txt"
  curl -fsSL -o "$RAW/tree.json" "$HUB/api/datasets/$DS/tree/$REV/sections"
  for f in $(python3 -I -c 'import json,sys; [print(x["path"]) for x in json.load(open(sys.argv[1])) if x["path"].endswith(".parquet")]' "$RAW/tree.json"); do
    curl -fsSL --retry 5 -o "$DATA/$f" "$HUB/datasets/$DS/resolve/$REV/$f"
  done
  curl -fsSL --retry 5 -o "$DATA/counties/data.parquet" "$HUB/datasets/$DS/resolve/$REV/counties/data.parquet"
  curl -fsSL -o "$DATA/README.md" "$HUB/datasets/$DS/resolve/$REV/README.md"
fi
if [ -n "${LOCUS_REPO:-}" ]; then REPO=$LOCUS_REPO; else
  REPO=$RAW/locus-repo
  mkdir -p "$REPO/fips_mapping" "$REPO/harmonization"
  for f in fips_mapping/document_jurisdictions.csv fips_mapping/jurisdiction_reference.csv harmonization/county_harmonization.csv; do
    curl -fsSL -o "$REPO/$f" "https://raw.githubusercontent.com/transpAIrency/LOCUS/main/$f"
  done
fi

echo "2/3 Write every code into its place folder and compare every section with the release"
python3 -I "$HERE/locus_local.py" --parquet "$DATA" --locus-repo "$REPO" --root . --verify

echo "3/3 Refresh the registry, place homepages, and sources/"
python3 "$HERE/build_registry.py"
python3 tools/laws_to_files.py
python3 tools/build_places.py
python3 tools/sources.py record locus version="$REV" fetched_at="$NOW"
echo "done: LOCUS revision ${REV:0:7}"
