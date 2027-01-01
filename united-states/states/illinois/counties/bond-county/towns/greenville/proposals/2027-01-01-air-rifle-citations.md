---
title: "Update two state law numbers in the air rifle rule"
place: us-il-greenville
kind: cleanup
topic: public-safety
author: zswetz
date: 2027-01-01
status: Proposed
---

## The pitch

Greenville's air rifle rule copies state law, but two numbers are off. One points to a state law repealed in 2013. The other points the target range rule at itself. Both have a clear match in today's state code.

## The problem

§ 137.19 copies 720 ILCS 5/24.8-4, "Permissive sales." Its source note still says "(720 ILCS 535/5)," and the code's own note says that act was repealed by P.A. 97-1108.

Part (C) allows sales for "a target range operated in accordance with 720 ILCS 5/24.8-4." The state law says "Section 24.8-3," which covers ranges. The city's version points to the sales rule itself. The official online code has both (source 1).

## Changes

### Change 1: The range rule

Section: us-il-greenville/code/1105
Action: replace

Edit:
```diff
- operated in accordance with 720 ILCS 5/24.8-4 or by members
+ operated in accordance with 720 ILCS 5/24.8-3 or by members
```

Before:
~~~
operated in accordance with 720 ILCS 5/24.8-4 or by members
~~~

After:
~~~
operated in accordance with 720 ILCS 5/24.8-3 or by members
~~~

Why: the state law this copies cites Section 24.8-3 (us-il/statutes/720/5-24.8-4).

### Change 2: The source note

Section: us-il-greenville/code/1105
Action: replace

Edit:
```diff
- (720 ILCS 535/5) (2000 Code
+ (720 ILCS 5/24.8-4) (2000 Code
```

Before:
~~~
(720 ILCS 535/5) (2000 Code
~~~

After:
~~~
(720 ILCS 5/24.8-4) (2000 Code
~~~

Why: that is where the same words are now, and the sections before this one cite the same article (us-il/statutes/720/5-24.8-4).

## Key claims

- § 137.19 cites 5/24.8-4 for ranges and 535/5 as its source (united-states/states/illinois/counties/bond-county/towns/greenville/laws/city-code-locus/137-weapons.md).
- State law on permissive sales cites Section 24.8-3 for ranges (united-states/states/illinois/laws/statutes/720/720-ilcs-5-criminal-code-of-2012-part-10.md).
- The official online code reads the same and notes the repeal (source 1).

## Who gains and who pays

**Gains:** shops that sell air rifles, target ranges and police.

**Pays:** the local government, for a short ordinance. The cost is unverified and close to nothing if it rides along with another change.

**Loses:** nobody that we can see.

## Strongest argument against

The code already has a note about the repeal, so a careful reader can work it out.

## Sources

1. https://codelibrary.amlegal.com/codes/greenvilleil/latest/overview (official online code, § 137.19, read January 1, 2027)

## Left alone

- The editor's note about the repeal. The publisher can drop it once the source note is right.
