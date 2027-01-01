---
title: "Point street permits at the right security rule"
place: us-in-newburgh-town
kind: cleanup
topic: transport
author: zswetz
date: 2027-01-01
status: Proposed
---

## The pitch

To dig up a street in Newburgh, you tell the town how you'll "meet the security requirement of § 45.50." There is no chapter 45. The security rule is § 94.50, two sections later. One number.

## The problem

§ 94.48 covers applications to cut into a street. It asks how the applicant will meet "the security requirement of § 45.50."

§ 94.50 is titled "Security." This repo's copy of the code has no chapter 45. The official online code has the same wrong number (source 1).

## Changes

### Change 1: Section 94.50

Section: us-in-newburgh-town/code/551
Action: replace

Edit:
```diff
- to meet the security requirement of § 45.50.
+ to meet the security requirement of § 94.50.
```

Before:
~~~
to meet the security requirement of § 45.50.
~~~

After:
~~~
to meet the security requirement of § 94.50.
~~~

Why: § 94.50 is the security rule for street work (us-in-newburgh-town/code/553).

## Key claims

- § 94.48 cites "§ 45.50" (united-states/states/indiana/counties/warrick-county/towns/newburgh-town/laws/city-code-locus/94-street-cuts-and-sidewalks.md).
- § 94.50 is titled "Security" (united-states/states/indiana/counties/warrick-county/towns/newburgh-town/laws/city-code-locus/94-street-cuts-and-sidewalks.md).
- The official online code reads the same (source 1).

## Who gains and who pays

**Gains:** contractors, homeowners with a broken pipe, and the town.

**Pays:** the local government, for a short ordinance. The cost is unverified and close to nothing if it rides along with another change.

**Loses:** nobody that we can see.

## Strongest argument against

The right section is two lines down, so a contractor will find it.

## Sources

1. https://codelibrary.amlegal.com/codes/newburgh/latest/overview (official online code, § 94.48, found by searching "45.50", read January 1, 2027)
