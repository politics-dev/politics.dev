---
title: "Point the house number rules at the real plan"
place: us-in-brazil
kind: cleanup
topic: housing
author: zswetz
date: 2027-01-01
status: Proposed
---

## The pitch

Every house in Brazil, Indiana has to carry a number that follows "the plan set forth in § 153.56." There is no plan there. It's in § 154.51, the section just above. The city can number your house and bill you if you get it wrong, so the rule should say where to look.

## The problem

§ 154.52 tells owners to number their houses "in accordance with the plan set forth in § 153.56."

Chapter 153 is about trees, and this repo's copy of it stops at § 153.17. § 154.51 says "The Philadelphia Plan of Numbering Houses, as adopted, is as follows," and sets out which side gets odd numbers. 

The next section, § 154.53, has the same problem. It bills owners who don't number their house "as required in § 153.57." That duty is § 154.52. The penalty rule, § 154.99(G), covers "§§ 153.55 through 153.58," four sections, and this group has four, 154.50 through 154.53. Every number is off by the same amount, as if the group was renumbered and the cross-references weren't. The official online code has all three (sources 1 to 3).

## Changes

### Change 1: Section 154.51

Section: us-in-brazil/code/844
Action: replace

Edit:
```diff
- in accordance with the plan set forth in § 153.56, the numbers
+ in accordance with the plan set forth in § 154.51, the numbers
```

Before:
~~~
in accordance with the plan set forth in § 153.56, the numbers
~~~

After:
~~~
in accordance with the plan set forth in § 154.51, the numbers
~~~

Why: § 154.51 sets out the plan (us-in-brazil/code/843).

### Change 2: Section 154.52

Section: us-in-brazil/code/845
Action: replace

Edit:
```diff
- to number the same as required in § 153.57, it shall
+ to number the same as required in § 154.52, it shall
```

Before:
~~~
to number the same as required in § 153.57, it shall
~~~

After:
~~~
to number the same as required in § 154.52, it shall
~~~

Why: § 154.52 is the duty to number a house (us-in-brazil/code/844).

### Change 3: Sections 154.50 through 154.53

Section: us-in-brazil/code/846
Action: replace

Edit:
```diff
- specified in §§ 153.55 through 153.58 not pay
+ specified in §§ 154.50 through 154.53 not pay
```

Before:
~~~
specified in §§ 153.55 through 153.58 not pay
~~~

After:
~~~
specified in §§ 154.50 through 154.53 not pay
~~~

Why: the house number group has exactly four sections, 154.50 to 154.53 (united-states/states/indiana/counties/clay-county/towns/brazil/laws/city-code-locus/154-sidewalks-and-street-obstructions.md).

## Key claims

- § 154.52 cites "§ 153.56" (united-states/states/indiana/counties/clay-county/towns/brazil/laws/city-code-locus/154-sidewalks-and-street-obstructions.md).
- § 154.53 cites "§ 153.57" (united-states/states/indiana/counties/clay-county/towns/brazil/laws/city-code-locus/154-sidewalks-and-street-obstructions.md).
- § 154.51 sets out the numbering plan (united-states/states/indiana/counties/clay-county/towns/brazil/laws/city-code-locus/154-sidewalks-and-street-obstructions.md).
- § 154.99(G) cites §§ 153.55 through 153.58 (united-states/states/indiana/counties/clay-county/towns/brazil/laws/city-code-locus/154-sidewalks-and-street-obstructions.md).
- The official online code has all three (sources 1 to 3).

## Who gains and who pays

**Gains:** homeowners, mail carriers and ambulance crews.

**Pays:** the local government, for a short ordinance. The cost is unverified and close to nothing if it rides along with another change.

**Loses:** nobody that we can see.

## Strongest argument against

House numbers were assigned long ago, and few people read this. § 154.50, which adopts the plan, would also be a fair target. § 154.51 is the one that shows it.

## Sources

1. https://codelibrary.amlegal.com/codes/brazil/latest/overview (official online code, § 154.52, found by searching "153.56", read January 1, 2027)
2. https://codelibrary.amlegal.com/codes/brazil/latest/overview (official online code, § 154.53, found by searching "153.57", read January 1, 2027)
3. https://codelibrary.amlegal.com/codes/brazil/latest/overview (official online code, § 154.99, found by searching "153.58", read January 1, 2027)

## Left alone

- § 154.99(B)(2) says "§§ 154.09 through 153.12," which looks like the same kind of slip. We did not check it against the official code.
