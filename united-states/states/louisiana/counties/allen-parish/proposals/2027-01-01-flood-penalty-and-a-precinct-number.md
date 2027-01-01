---
title: "Fix the flood penalty and a precinct number"
place: us-la-allen-parish
kind: cleanup
topic: environment
author: zswetz
date: 2027-01-01
status: Proposed
---

## The pitch

Break Allen Parish's flood rules and you can be fined or jailed for violating "this court order." There is no court order. It's a parish law, passed in 2025. The same code numbers one voting precinct 345-148 instead of 34-148. Both are quick to fix.

## The problem

§ 42-42 sets the penalty for the flood rules. Three times it calls them "this court order." The rules around it say "this chapter." The words look copied from a model written for places that act by court order.

The voting precincts run 34-147, "345-148. Precinct 2-5," then 34-149.

The official online code has both (sources 1 and 2).

## Changes

### Change 1: What you must follow

Section: us-la-allen-parish/code/405
Action: replace

Edit:
```diff
- with the terms of this court order and other applicable regulations.
+ with the terms of this chapter and other applicable regulations.
```

Before:
~~~
with the terms of this court order and other applicable regulations.
~~~

After:
~~~
with the terms of this chapter and other applicable regulations.
~~~

Why: § 42-36 says "the terms of this chapter and other applicable regulations" (us-la-allen-parish/code/398).

### Change 2: What counts as a violation

Section: us-la-allen-parish/code/405
Action: replace

Edit:
```diff
- Violation of the provisions of this court order by failure to comply
+ Violation of the provisions of this chapter by failure to comply
```

Before:
~~~
Violation of the provisions of this court order by failure to comply
~~~

After:
~~~
Violation of the provisions of this chapter by failure to comply
~~~

Why: same reason (us-la-allen-parish/code/398).

### Change 3: Who can be fined

Section: us-la-allen-parish/code/405
Action: replace

Edit:
```diff
- Any person who violates this court order or fails to comply
+ Any person who violates this chapter or fails to comply
```

Before:
~~~
Any person who violates this court order or fails to comply
~~~

After:
~~~
Any person who violates this chapter or fails to comply
~~~

Why: same reason (us-la-allen-parish/code/398).

### Change 4: 34-148

Section: us-la-allen-parish/code/334
Action: replace

Edit:
```diff
- Sec. 345-148. Precinct 2-5.
+ Sec. 34-148. Precinct 2-5.
```

Before:
~~~
Sec. 345-148. Precinct 2-5.
~~~

After:
~~~
Sec. 34-148. Precinct 2-5.
~~~

Why: it sits between 34-147 and 34-149 (us-la-allen-parish/code/334).

## Key claims

- § 42-42 says "this court order" three times (united-states/states/louisiana/counties/allen-parish/laws/county-code-locus/42-flood-damage-prevention.md).
- § 42-36 uses "this chapter" for the same rules (united-states/states/louisiana/counties/allen-parish/laws/county-code-locus/42-flood-damage-prevention.md).
- "Sec. 345-148" sits among the 34-numbered precincts (united-states/states/louisiana/counties/allen-parish/laws/county-code-locus/34-voting-districts-and-precincts.md).
- The official online code, updated December 15, 2025, has both (sources 1 and 2).

## Who gains and who pays

**Gains:** people building in flood zones, the parish and voters in Precinct 2-5.

**Pays:** the local government, for a short ordinance. The cost is unverified and close to nothing if it rides along with another change.

**Loses:** someone who might have argued that no court order was ever broken.

## Strongest argument against

The flood rules keep the parish in the federal flood insurance program, so the wording may need a look from the state or FEMA before it changes.

## Sources

1. https://library.municode.com/la/allen_parish_police_jury/codes/code_of_ordinances (official online code, § 42-42, read January 1, 2027)
2. https://library.municode.com/la/allen_parish_police_jury/codes/code_of_ordinances?nodeId=COOR_CH34EL_ARTIVVOPR_S34-147PR2-4-O (official online code, §§ 34-147 to 34-149, read January 1, 2027)

## Left alone

- § 42-42 allows up to a year in jail. State law caps what a parish can set, and the parish attorney should check that number. We did not.
