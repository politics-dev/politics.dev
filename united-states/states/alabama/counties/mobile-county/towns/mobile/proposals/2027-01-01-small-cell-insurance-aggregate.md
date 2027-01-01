---
title: "Fix the insurance total for small cell companies"
place: us-al-mobile
kind: cleanup
topic: business
author: zswetz
date: 2027-01-01
status: Proposed
---

## The pitch

Mobile tells wireless companies to carry insurance with a total limit of "one million dollars ($3,000,000.00)." The words and the number disagree. One million can't be right, because the same sentence asks for two million per accident. This makes the words match the number.

## The problem

§ 57-263(a)(1) requires general liability insurance "in the amount of two million dollars ($2,000,000.00) per occurrence" and "one million dollars ($3,000,000.00) general aggregate."

The aggregate is the most a policy pays in total. It can't sensibly be less than what it pays for one accident. So $3,000,000 is the number that works.

The official online code has the same words (source 1).

## Changes

### Change 1: Three million, like the figure

Section: us-al-mobile/code/2244
Action: replace

Edit:
```diff
- and one million dollars ($3,000,000.00) general aggregate.
+ and three million dollars ($3,000,000.00) general aggregate.
```

Before:
~~~
and one million dollars ($3,000,000.00) general aggregate.
~~~

After:
~~~
and three million dollars ($3,000,000.00) general aggregate.
~~~

Why: a $1 million total would be lower than the $2 million the same sentence requires for a single occurrence (united-states/states/alabama/counties/mobile-county/towns/mobile/laws/city-code-locus/57-streets-sidewalks-and-utilities-2.md).

## Key claims

- § 57-263(a)(1) writes one million in words and $3,000,000.00 in figures, after $2,000,000.00 per occurrence (united-states/states/alabama/counties/mobile-county/towns/mobile/laws/city-code-locus/57-streets-sidewalks-and-utilities-2.md).
- State law lets cities ask small wireless companies for at least $2,000,000 per occurrence (united-states/states/alabama/laws/statutes/37/37-17.md).
- The official online code, updated June 22, 2026, reads the same (source 1).
- The signed ordinance was not seen, so what the council voted on is unverified.

## Who gains and who pays

**Gains:** wireless companies buying a policy, and the city staff who check it.

**Pays:** the local government, for a short ordinance. The cost is unverified and close to nothing if it rides along with another change.

**Loses:** a company that hoped to rely on the words "one million."

## Strongest argument against

Courts usually go with the words over the figures. A company could say the council wrote one million and should be held to it. That's a reason to fix it before someone tests it.

## Sources

1. https://library.municode.com/al/mobile/codes/code_of_ordinances?nodeId=COMOALVOII_CH57STSI_ARTIXSMCEFAPURI-W_S57-263INSE (official online code, § 57-263, read January 1, 2027)
