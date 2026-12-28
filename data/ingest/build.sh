#!/usr/bin/env bash
# Rebuild data/sections/*.jsonl and data/sources/*.jsonl from the official sources.
# Needs: curl, python3, poppler-utils (pdftotext, pdfinfo, pdftoppm), tesseract-ocr (for scanned amendments).
# Run from the repo root: bash data/ingest/build.sh
set -euo pipefail
cd "$(dirname "$0")/../.."
HERE=data/ingest
RAW=$(mktemp -d)          # downloads are untrusted input: keep them out of the repo
NOW=$(date -u +%Y-%m-%dT%H:%M:%SZ)
mkdir -p data/sections data/sources

echo "1/4 Cherry Hill Zoning Ordinance (chnj.gov)"
# DocumentCenter ids listed on https://chnj.gov/160 (Zoning Ordinance page)
for id in 11558 16587 17355 17706 20666 19039 19503 20596 20665 21254 21906; do
  curl -fsSL -o "$RAW/doc_$id.pdf" "https://chnj.gov/DocumentCenter/View/$id"
  sleep 1
done
python3 -I "$HERE/cherry_hill_zoning.py" "$RAW/doc_11558.pdf" data/sections/us-nj-cherry-hill-zoning.jsonl "$NOW" \
  "https://chnj.gov/DocumentCenter/View/11558/ZONING-ORDINANCE-NOVEMBER-2022"

echo "2/4 Cherry Hill amendments since Nov 2022 (OCR where scanned)"
python3 -I "$HERE/cherry_hill_amendments.py" "$RAW" data/sources/us-nj-cherry-hill-zoning-amendments.jsonl "$NOW"

echo "3/4 NJ Municipal Land Use Law (pub.njleg.gov bulk statutes)"
curl -fsSL -o "$RAW/STATUTES-TEXT.zip" https://pub.njleg.gov/statutes/STATUTES-TEXT.zip
python3 -I "$HERE/nj_statutes.py" "$RAW/STATUTES-TEXT.zip" data/sections/us-nj-40-55d.jsonl "$NOW" "40:55D-"

echo "4/4 Narrow amendment flags and write the manifest"
python3 -I "$HERE/flag_amendments.py" data/sections/us-nj-cherry-hill-zoning.jsonl data/sources/us-nj-cherry-hill-zoning-amendments.jsonl
python3 -I "$HERE/manifest.py" data > data/manifest.json
rm -rf "$RAW"
echo done
