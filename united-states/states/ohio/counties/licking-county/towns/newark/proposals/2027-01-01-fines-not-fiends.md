---
title: "Accept fines, not fiends, and fix a ward line"
place: us-oh-newark
kind: cleanup
topic: government
author: zswetz
date: 2027-01-01
status: Proposed
---

## The pitch

Newark's law tells the city to "accept fiends" under the drunk driving law. It means fines, which pay for police work on drunk driving. Fix that, and a grammar slip in the Sixth Ward's boundary.

## The problem

§ 222.05(a) says the city is "directed to accept fiends distributed pursuant to Ohio R.C. 4511.99." The next parts set up an "Enforcement and Education Fund" for that money. State law still sends a share of each drunk driving fine to a fund with that name. That part now sits in R.C. 4511.19.

§ 206.07 says "The Sixth Ward shall contains that territory." The other six wards say "shall contain."

The official online code has both (source 1).

## Changes

### Change 1: Fines

Section: us-oh-newark/code/170
Action: replace

Edit:
```diff
- directed to accept fiends distributed pursuant to
+ directed to accept fines distributed pursuant to
```

Before:
~~~
directed to accept fiends distributed pursuant to
~~~

After:
~~~
directed to accept fines distributed pursuant to
~~~

Why: state law pays part of each drunk driving fine into these funds (us-oh/statutes/45/4511.19).

### Change 2: The Sixth Ward

Section: us-oh-newark/code/132
Action: replace

Edit:
```diff
- The Sixth Ward shall contains that territory
+ The Sixth Ward shall contain that territory
```

Before:
~~~
The Sixth Ward shall contains that territory
~~~

After:
~~~
The Sixth Ward shall contain that territory
~~~

Why: the other six wards say "shall contain."

## Key claims

- § 222.05 says "accept fiends" (united-states/states/ohio/counties/licking-county/towns/newark/laws/city-code-locus/222-petty-cash-and-police-funds.md).
- State law sends part of drunk driving fines to an "enforcement and education fund" (united-states/states/ohio/laws/statutes/45/4511-traffic-laws-operation-of-motor-vehicles-part-1.md).
- § 206.07 says "shall contains" (united-states/states/ohio/counties/licking-county/towns/newark/laws/city-code-locus/206-ward-boundaries.md).
- The official online code has both slips (source 1).

## Who gains and who pays

**Gains:** the police fund, and anyone who reads the law.

**Pays:** the local government, for a note to its code publisher or a short ordinance. The cost is unverified and close to nothing.

**Loses:** nobody that we can see.

## Strongest argument against

"Funds" would also fit the first sentence. We chose "fines" because it is one letter away and the state law is about fines. The city should also check whether the old reference to R.C. 4511.99 needs updating.

## Sources

1. https://codelibrary.amlegal.com/codes/newark/latest/overview (official online code, §§ 206.07 and 222.05, found by searching for "fiends" and "Sixth Ward shall", read January 1, 2027)
