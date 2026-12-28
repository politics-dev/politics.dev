#!/usr/bin/env python3
"""Print a manifest (counts, sources, hashes) for everything under data/. Usage: python3 -I manifest.py data"""
import glob, hashlib, json, os, sys

root = sys.argv[1]
files = []
for path in sorted(glob.glob(os.path.join(root, "sections", "*.jsonl")) + glob.glob(os.path.join(root, "sources", "*.jsonl"))):
    rows = [json.loads(l) for l in open(path, encoding="utf-8") if l.strip()]
    srcs = {}
    for r in rows:
        s = r["source"]
        srcs.setdefault(s["url"], {"url": s["url"], "publisher": s["publisher"], "sha256": s["sha256"], "fetched_at": s["fetched_at"], "method": s["method"]})
    status = {}
    for r in rows:
        if "status" in r:
            status[r["status"]] = status.get(r["status"], 0) + 1
    files.append({
        "file": os.path.relpath(path, root),
        "sha256": hashlib.sha256(open(path, "rb").read()).hexdigest(),
        "rows": len(rows),
        "words": sum(r.get("word_count", 0) for r in rows),
        "jurisdictions": sorted({r["jurisdiction"]["display"] for r in rows}),
        "status": status,
        "sources": list(srcs.values()) if len(srcs) <= 3 else f"{len(srcs)} source documents (see each row)",
    })
print(json.dumps({"generated_by": "data/ingest/build.sh", "files": files}, indent=2, ensure_ascii=False))
