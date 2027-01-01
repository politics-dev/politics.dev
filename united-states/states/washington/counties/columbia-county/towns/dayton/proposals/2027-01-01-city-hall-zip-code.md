---
title: "Fix City Hall's ZIP code"
place: us-wa-dayton
kind: cleanup
topic: government
author: zswetz
date: 2027-01-01
status: Proposed
---

## The pitch

Dayton's code gives City Hall two ZIP codes. One section says 99361. Another says 99328, and so does the city's own website. This puts the right one in both places, so a letter addressed from the code gets where it's going.

## The problem

§ 1-1.04 says "The address of the city is 111 S. 1st Street, Dayton, WA 99361."

§ 1-21.020, on public records requests, gives the same street address with 99328, twice. The city's contact page also says 99328 (source 2).

The official online code still has 99361 in § 1-1.04 (source 1).

## Changes

### Change 1: The right ZIP code

Section: us-wa-dayton/code/32
Action: replace

Edit:
```diff
- 111 S. 1st Street, Dayton, WA 99361.
+ 111 S. 1st Street, Dayton, WA 99328.
```

Before:
~~~
111 S. 1st Street, Dayton, WA 99361.
~~~

After:
~~~
111 S. 1st Street, Dayton, WA 99328.
~~~

Why: § 1-21.020 and the city's website both say 99328 (source 2).

## Key claims

- § 1-1.04 says 99361; § 1-21.020 says 99328 (united-states/states/washington/counties/columbia-county/towns/dayton/laws/city-code-locus/01-city-government.md).
- The city's contact page says 99328 (source 2).
- The official online code has 99361 (source 1).

## Who gains and who pays

**Gains:** anyone who mails a claim, a notice or a records request.

**Pays:** the local government, for a short ordinance. The cost is unverified and close to nothing if it rides along with another change.

**Loses:** nobody that we can see.

## Strongest argument against

Mail with the right town and street probably arrives anyway. It's a small thing, but it costs almost nothing.

## Sources

1. https://library.municode.com/wa/dayton/codes/code_of_ordinances?nodeId=COOR_TIT1ORAD_CH1-1CIOFHO_1-1.04OFLO (official online code, § 1-1.04, read January 1, 2027)
2. https://daytonwa.com/contact-us/important-contacts (City of Dayton, read January 1, 2027)
