#!/usr/bin/env python3
"""The flood brake on automatic merging: how much can land on main in a day without a person looking.

merge.yml runs this, from main, on a pull request that tools/paths.py already cleared. Under the limits it
merges by itself. Over one of them nothing is refused or lost: the pull request stays open and waits for a maintainer.

  python3 tools/limits.py --author <login> --proposals <new proposals in it> --now <ISO time> < closed.ndjson

closed.ndjson is GitHub's list of closed pull requests, newest change first, one JSON object a line. --partial says the
list stops before it reaches back a whole day. Exit code: 0 merge, 1 wait. Standard library only.
"""
import argparse
import datetime
import json
import sys

MAX_PROPOSALS = 50       # new proposals in one pull request
MAX_PER_ACCOUNT = 10     # pull requests by one account merged in 24 hours
MAX_PER_DAY = 100        # pull requests by everyone merged in 24 hours
DAY = datetime.timedelta(hours=24)


def when(text):
    return datetime.datetime.fromisoformat(text.replace("Z", "+00:00"))


def verdict(closed, author, proposals, now, partial=False):
    """Why this pull request should wait for a maintainer; an empty list means it can merge by itself."""
    author = (author or "").lower()
    merged = [(pr.get("user") or {}).get("login", "").lower() for pr in closed
              if pr.get("merged_at") and now - when(pr["merged_at"]) < DAY]
    mine = merged.count(author)
    reasons = []
    if proposals > MAX_PROPOSALS:
        reasons.append(f"it adds {proposals} proposals; up to {MAX_PROPOSALS} at a time merge by themselves")
    if mine >= MAX_PER_ACCOUNT:
        reasons.append(f"{author} already had {mine} pull requests merged in 24 hours; the limit is {MAX_PER_ACCOUNT}")
    if len(merged) >= MAX_PER_DAY:
        reasons.append(f"{len(merged)} pull requests were merged in 24 hours; the limit is {MAX_PER_DAY}")
    if partial:
        reasons.append("too many pull requests changed in 24 hours to count them all")
    return reasons


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--author", required=True)
    ap.add_argument("--proposals", type=int, required=True)
    ap.add_argument("--now", required=True)
    ap.add_argument("--partial", action="store_true")
    args = ap.parse_args()
    closed = [json.loads(line) for line in sys.stdin if line.strip()]
    reasons = verdict(closed, args.author, args.proposals, when(args.now), args.partial)
    for r in reasons:
        print(f"Waits for a maintainer: {r}.")
    return 1 if reasons else 0


if __name__ == "__main__":
    sys.exit(main())
