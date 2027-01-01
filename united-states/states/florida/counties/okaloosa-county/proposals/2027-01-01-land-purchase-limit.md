---
title: "Fix a garbled dollar limit on land purchases"
place: us-fl-okaloosa-county
kind: cleanup
topic: government
author: zswetz
date: 2027-01-01
status: Proposed
---

## The pitch

Okaloosa County staff can buy land for under $50,000 without a vote. At that price and up, the commissioners decide. But the second line says "$50,00000. Or more." A limit on spending public money should be readable.

## The problem

§ 18-22(a) lets the county administrator buy real property priced at "less than $50,000.00." Part (b) sends purchases to the board when the price "is $50,00000. Or more, shall be approved."

The point and a comma are in the wrong place, and the sentence breaks in two. The official online code has the same text (source 1).

## Changes

### Change 1: The limit

Section: us-fl-okaloosa-county/code/936
Action: replace

Edit:
```diff
- for the property is $50,00000. Or more, shall be approved
+ for the property is $50,000.00 or more, shall be approved
```

Before:
~~~
for the property is $50,00000. Or more, shall be approved
~~~

After:
~~~
for the property is $50,000.00 or more, shall be approved
~~~

Why: part (a) stops at "less than $50,000.00" (united-states/states/florida/counties/okaloosa-county/laws/county-code-locus/18-surplus-county-property.md).

## Key claims

- Part (a) says "less than $50,000.00" and part (b) says "$50,00000. Or more" (united-states/states/florida/counties/okaloosa-county/laws/county-code-locus/18-surplus-county-property.md).
- The official online code reads the same (source 1).

## Who gains and who pays

**Gains:** taxpayers, and staff who need to know when to ask the board.

**Pays:** the local government, for a note to its code publisher or a short ordinance. The cost is unverified and close to nothing.

**Loses:** nobody that we can see.

## Strongest argument against

Part (a) already makes the limit clear.

## Sources

1. https://library.municode.com/search?stateId=9&clientId=7124&searchText=%22purchase%20price%20for%20the%20property%20is%22&searchMode=CLIENTMODE&contentTypeId=CODES (official online code, § 18-22, read January 1, 2027)
