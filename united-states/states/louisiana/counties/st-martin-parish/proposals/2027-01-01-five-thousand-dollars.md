---
title: "Fix a dollar limit with too many zeros"
place: us-la-st-martin-parish
kind: cleanup
topic: government
author: zswetz
date: 2027-01-01
status: Proposed
---

## The pitch

The St. Martin Parish tourism office needs the parish president's sign-off on purchases over "$5,000.000." Is that five thousand or five million? It's five thousand with a zero too many. Fix it before someone argues about it.

## The problem

§ 20-275.5 says purchases "in excess of $5,000.000" need approval from the tourism commission and then the parish president.

The official online code has the same number (source 1).

## Changes

### Change 1: The limit

Section: us-la-st-martin-parish/code/451
Action: replace

Edit:
```diff
- in excess of $5,000.000 shall be approved
+ in excess of $5,000.00 shall be approved
```

Before:
~~~
in excess of $5,000.000 shall be approved
~~~

After:
~~~
in excess of $5,000.00 shall be approved
~~~

Why: a dollar amount has two digits after the point (united-states/states/louisiana/counties/st-martin-parish/laws/county-code-locus/20-business-taxes-and-licenses-2.md).

## Key claims

- § 20-275.5 says "$5,000.000" (united-states/states/louisiana/counties/st-martin-parish/laws/county-code-locus/20-business-taxes-and-licenses-2.md).
- The official online code reads the same (source 1).

## Who gains and who pays

**Gains:** taxpayers, and the tourism office.

**Pays:** the local government, for a note to its code publisher or a short ordinance. The cost is unverified and close to nothing.

**Loses:** nobody that we can see.

## Strongest argument against

Nobody would read it as five million, since the point is in place.

## Sources

1. https://library.municode.com/search?stateId=18&clientId=7803&searchText=%22materials%20or%20services%20in%20excess%20of%22&searchMode=CLIENTMODE&contentTypeId=CODES (official online code, § 20-275.5, read January 1, 2027)
