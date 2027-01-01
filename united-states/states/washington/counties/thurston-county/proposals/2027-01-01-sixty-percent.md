---
title: "Fix two slips in the affordable housing tax rule"
place: us-wa-thurston-county
kind: cleanup
topic: housing
author: zswetz
date: 2027-01-01
status: Proposed
---

## The pitch

Thurston County's housing tax helps people who earn up to "sixty present of the median income." It means percent. The same sentence is missing a word too. This is the line that says who gets help, so get it right.

## The problem

§ 5.50.040(B) says "The housing and services provided to this section may only be provided to persons whose income is at or below sixty present of the median income."

The state law behind the tax says "provided pursuant to" and "60 percent." The official online code has the same slips (source 1).

## Changes

### Change 1: Percent, and pursuant to

Section: us-wa-thurston-county/code/809
Action: replace

Edit:
```diff
- The housing and services provided to this section may only
+ The housing and services provided pursuant to this section may only
  be provided to persons whose income
- is at or below sixty present of the median income
+ is at or below sixty percent of the median income
```

Before:
~~~
The housing and services provided to this section may only be provided to persons whose income is at or below sixty present of the median income
~~~

After:
~~~
The housing and services provided pursuant to this section may only be provided to persons whose income is at or below sixty percent of the median income
~~~

Why: RCW 82.14.540(7) uses these words (us-wa/statutes/82/82.14.540).

## Key claims

- § 5.50.040 says "provided to this section" and "sixty present" (united-states/states/washington/counties/thurston-county/laws/county-code-locus/05-county-tax-levies.md).
- State law says "provided pursuant to" and "60 percent" (united-states/states/washington/laws/statutes/82/82-14-part-2.md).
- The official online code reads the same (source 1).

## Who gains and who pays

**Gains:** people who need housing, and the groups that build it.

**Pays:** the local government, for a note to its code publisher or a short ordinance. The cost is unverified and close to nothing.

**Loses:** nobody that we can see.

## Strongest argument against

State law now also allows help up to 80 percent for homes people will own. The county may want to add that at the same time. This leaves that choice alone.

## Sources

1. https://library.municode.com/search?stateId=47&clientId=7932&searchText=%22sixty%20present%22&searchMode=CLIENTMODE&contentTypeId=CODES (official online code, § 5.50.040, read January 1, 2027)
