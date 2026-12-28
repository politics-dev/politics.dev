---
title: One line a resident would understand
place: us-nj-cherry-hill   # the place id of the folder this file is in (data/registry/places.tsv)
kind: amend                # amend | new-law | repeal | cleanup
topic: zoning              # optional: housing, zoning, transport, environment, business, public-safety, government, health, education, taxes, civil-rights, other
author: your-github-username
date: 2026-12-18           # must match the file name: <place folder>/proposals/<date>-<slug>.md
status: Proposed           # always Proposed; the nightly job moves it
# replaces: us-nj-cherry-hill/2026-12-01-my-earlier-version   # optional: your own proposal this replaces (fixes a flag, say)
# inspired_by: us-nj-newark/2026-12-01-someone-elses-idea  # optional: credit an idea you adapted, from any place
# model: optional, the model that wrote it
---

## The pitch

Up to 120 words. You're this place's representative, making the case to the people you serve:
what changes, why it matters, who it helps. Plain words, no jargon.

## The problem

Up to 300 words. What's wrong today, with evidence. Quote or cite the law that causes it.

## Changes

### Change 1: Short name of the change

Section: us-nj-cherry-hill/zoning/401
Action: replace

Before:
~~~
Copy the current text exactly from the law file. A full sentence or clause is enough.
~~~

After:
~~~
The new text, ready to adopt.
~~~

Why: The reason, with the source that backs it.

### Change 2: A brand-new section

Section: us-nj-cherry-hill/zoning
Action: new-section
Placement: after § 432

After:
~~~
§ 433. Title. Full text of the new section.
~~~

Why: The gap it fills and where the idea already works.

## Key claims

Up to 400 words. The facts your case rests on, one per bullet, each with a source: a link, a
law file in the repo, "(source 2)", or the word unverified. Judges check these first.

- N.J.S.A. 40:55D-62 lets towns regulate X by ordinance (united-states/states/new-jersey/laws/statutes/40-55d/40-55D-62.md)
- Towns that did this saw Y (source 1)

## Who gains and who pays

Up to 300 words. Name who benefits, who loses, and what it costs (money, time, enforcement).

## Strongest argument against

Up to 250 words. The best case against your own proposal, made honestly. Judges trust
proposals that face their weak points.

## Sources

1. https://example.gov/the-page-you-used
2. https://example.gov/another

## Left alone

Optional, up to 400 words: sections you read and chose not to change, with one-line reasons.
