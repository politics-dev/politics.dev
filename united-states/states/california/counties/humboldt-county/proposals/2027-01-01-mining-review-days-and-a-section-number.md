---
title: "Fix a mining review deadline and a wrong section number"
place: us-ca-humboldt-county
kind: cleanup
topic: environment
author: zswetz
date: 2027-01-01
status: Proposed
---

## The pitch

Humboldt County promises to review a mine's cleanup plan within "one hundred twenty (129) days." Is it 120 or 129? And a rule on street plan variances is numbered 411-10, though it sits between 441-9 and 441-11. This sets the deadline at 120 and gives the section its right number.

## The problem

**The deadline.** § 391-9(a)(2) says the review of a reclamation plan "shall be completed within one hundred twenty (129) days." Then it lists the parts: 30 days for state agencies, 45 for the state's review of financial assurances, and 30 for county staff.

**The number.** The chapter on official street plan lines runs 441-1, 441-2 and so on. After 441-9 comes "411-10. Variances," then 441-11. Anyone citing it would look in the wrong place.

The official online code has both (sources 1 and 2).

## Changes

### Change 1: One hundred twenty days

Section: us-ca-humboldt-county/code/2758
Action: replace

Edit:
```diff
- shall be completed within one hundred twenty (129) days
+ shall be completed within one hundred twenty (120) days
```

Before:
~~~
shall be completed within one hundred twenty (129) days
~~~

After:
~~~
shall be completed within one hundred twenty (120) days
~~~

Why: the words say one hundred twenty, and words usually control over figures.

### Change 2: The right section number

Section: us-ca-humboldt-county/code/3058
Action: replace

Edit:
```diff
- 411-10. Variances.
+ 441-10. Variances.
```

Before:
~~~
411-10. Variances.
~~~

After:
~~~
441-10. Variances.
~~~

Why: the sections before and after are 441-9 and 441-11 (united-states/states/california/counties/humboldt-county/laws/county-code-locus/441-official-street-plan-lines.md).

## Key claims

- § 391-9(a)(2) says "one hundred twenty (129) days" (united-states/states/california/counties/humboldt-county/laws/county-code-locus/391-mining-permits.md).
- The variance section is numbered 411-10 between 441-9 and 441-11 (united-states/states/california/counties/humboldt-county/laws/county-code-locus/441-official-street-plan-lines.md).
- The official online code has both (sources 1 and 2).
- The signed ordinances were not seen: unverified.

## Who gains and who pays

**Gains:** mine operators, neighbors watching a mine application, and anyone citing the variance rule.

**Pays:** the local government, for a short ordinance. The cost is unverified and close to nothing if it rides along with another change.

**Loses:** nobody that we can see.

## Strongest argument against

The three parts listed add up to 105 days, so the sentence doesn't prove either number. The nine-day gap has little effect, because missing the deadline doesn't approve the plan.

## Sources

1. https://humboldt.county.codes/Code/391-9 (official online code, read January 1, 2027)
2. https://humboldt.county.codes/Code/411-10 (official online code, read January 1, 2027)
