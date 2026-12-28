#!/usr/bin/env bash
# Rebuild the New Jersey state layer (united-states/states/new-jersey/laws/) from the New Jersey Legislature's own publications,
# then refresh data/registry/index.json, united-states/README.md and sources/.
#
#   Statutes:     bulk text of the New Jersey Statutes (pub.njleg.gov/statutes/STATUTES-TEXT.zip)
#   Constitution: njleg.gov/constitution
#
# What is loaded is chosen in data/ingest/nj_baseline.json. The Municipal Land Use Law (40:55D) is kept
# in data/sections/us-nj-40-55d.jsonl, which tools/laws_to_files.py reads; that file is replaced only when the law's
# words changed. Needs curl, python3 and lxml (pip install lxml). Run from the repo root:
#   bash data/ingest/build_state.sh
# Offline reruns: STATUTES_ZIP=/path/STATUTES-TEXT.zip NJ_CONSTITUTION=/path/constitution.html
# A section whose words did not change keeps its old as_of and source, so a rerun only touches what changed.
set -euo pipefail
cd "$(dirname "$0")/../.."
HERE=data/ingest
RAW=$(mktemp -d)          # downloads are untrusted input: keep them out of the repo
trap 'rm -rf "$RAW"' EXIT
python3 -I -c "import lxml" 2>/dev/null || { echo "needs lxml: pip install lxml"; exit 1; }
NOW=$(date -u +%Y-%m-%dT%H:%M:%SZ)

echo "1/4 Download the statutes and the Constitution"
if [ -n "${STATUTES_ZIP:-}" ]; then cp "$STATUTES_ZIP" "$RAW/statutes.zip"; else
  curl -fsSL -D "$RAW/statutes.headers" -o "$RAW/statutes.zip" https://pub.njleg.gov/statutes/STATUTES-TEXT.zip; fi
if [ -n "${NJ_CONSTITUTION:-}" ]; then cp "$NJ_CONSTITUTION" "$RAW/constitution.html"; else
  curl -fsSL -o "$RAW/constitution.html" https://njleg.gov/constitution; fi

echo "2/4 Write united-states/states/new-jersey/laws/"
python3 -I "$HERE/nj_laws.py" --statutes-zip "$RAW/statutes.zip" --constitution "$RAW/constitution.html" \
  --config "$HERE/nj_baseline.json" --out united-states/states/new-jersey/laws
python3 -I "$HERE/verify_laws.py" nj united-states/states/new-jersey/laws "$RAW/statutes.zip"   # every character against the bulk file

echo "3/4 Municipal Land Use Law in data/sections (replaced only if the words changed)"
python3 -I "$HERE/nj_statutes.py" "$RAW/statutes.zip" "$RAW/mlul.jsonl" "$NOW" "40:55D-"
if python3 -I - "$RAW/mlul.jsonl" data/sections/us-nj-40-55d.jsonl <<'EOF'
import json, sys
def words(path):
    rows = [json.loads(l) for l in open(path, encoding="utf-8") if l.strip()]
    return [(r["id"], r["title"], r["text"], r.get("history")) for r in rows]
sys.exit(0 if words(sys.argv[1]) == words(sys.argv[2]) else 1)
EOF
then echo "    unchanged"; else
  cp "$RAW/mlul.jsonl" data/sections/us-nj-40-55d.jsonl
  python3 -I "$HERE/manifest.py" data > data/manifest.json
  echo "    changed: data/sections/us-nj-40-55d.jsonl rewritten"
fi

echo "4/4 Refresh data/registry/index.json, the place homepages and sources/"
python3 tools/laws_to_files.py
python3 tools/build_places.py
sha() { python3 -I -c 'import hashlib,sys; print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' "$1"; }
EDITION=$(python3 -I -c 'import re,sys,zipfile; t=zipfile.ZipFile(sys.argv[1]).read("STATUTES.TXT")[:400].decode("cp1252"); print(" ".join(re.search(r"UPDATED THROUGH\s+(.+?)\)", t).group(1).split()))' "$RAW/statutes.zip")
LASTMOD=$(grep -i '^last-modified:' "$RAW/statutes.headers" 2>/dev/null | cut -d' ' -f2- | tr -d '\r' || true)
CONST_EDITION=$(python3 -I -c 'import re,sys; t=open(sys.argv[1],encoding="utf-8").read(); print(" ".join(re.search(r"\(Updated Through ([^)<]+)\)", t).group(1).split()))' "$RAW/constitution.html")
python3 tools/sources.py record nj-statutes "edition=$EDITION" "version=$EDITION" "sha256=$(sha "$RAW/statutes.zip")" \
  ${LASTMOD:+"last_modified=$LASTMOD"} "fetched_at=$NOW"
python3 tools/sources.py record nj-constitution "edition=Updated through $(echo "$CONST_EDITION" | sed -e 's/Amendments Adopted/amendments adopted/' -e 's/, / /g')" "version=$CONST_EDITION" \
  "sha256=$(python3 tools/sources.py text-hash "$RAW/constitution.html")" "fetched_at=$NOW"
python3 data/ingest/build_registry.py   # codes.tsv repeats each source's edition
echo done
