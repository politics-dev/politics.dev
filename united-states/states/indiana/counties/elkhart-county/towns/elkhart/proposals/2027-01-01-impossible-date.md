---
title: "Fix a date that never happened"
place: us-in-elkhart
kind: cleanup
topic: government
author: zswetz
date: 2027-01-01
status: Proposed
---

## The pitch

Elkhart's code says one sewer fee rule passed on December 34, 2007. Every other part of the same ordinance says December 3. Fix the date so people can find the vote.

## The problem

The note under § 156.049 says "Ord. 5081, passed 12-34-2007." The sections around it cite the same ordinance as "passed 12-3-2007."

The official online code has the same date (source 1).

## Changes

### Change 1: The date

Section: us-in-elkhart/code/1544
Action: replace

Edit:
```diff
- (Ord. 5081, passed 12-34-2007)
+ (Ord. 5081, passed 12-3-2007)
```

Before:
~~~
(Ord. 5081, passed 12-34-2007)
~~~

After:
~~~
(Ord. 5081, passed 12-3-2007)
~~~

Why: §§ 156.001 to 156.014 all give December 3 for this ordinance (us-in-elkhart/code/1497).

## Key claims

- § 156.049 says "12-34-2007" (united-states/states/indiana/counties/elkhart-county/towns/elkhart/laws/city-code-locus/b156-plumbing-rules.md).
- § 156.002 gives 12-3-2007 for the same ordinance (united-states/states/indiana/counties/elkhart-county/towns/elkhart/laws/city-code-locus/b156-plumbing-rules.md).
- The official online code reads the same (source 1).

## Who gains and who pays

**Gains:** anyone who looks up the ordinance.

**Pays:** the local government, for a note to its code publisher or a short ordinance. The cost is unverified and close to nothing.

**Loses:** nobody that we can see.

## Strongest argument against

It is a note, not the law itself. The publisher can fix it without a vote.

## Sources

1. https://codelibrary.amlegal.com/codes/elkhart/latest/overview (official online code, § 156.049, found by searching for "install a private sewer", read January 1, 2027)
