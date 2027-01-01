---
title: "Fix two wrong section numbers in Greenville"
place: us-mi-greenville
kind: cleanup
topic: government
author: zswetz
date: 2027-01-01
status: Proposed
---

## The pitch

Greenville's rule on bike paths is numbered 20-126, but it sits between 42-125 and 42-127. And the phone and internet company fee rule points to section 38-86(d) for a $500 fee that's in 36-86(d). Two small number fixes make both rules findable.

## The problem

"Sec. 20-126. Use of bicycle paths required" is in chapter 42, between 42-125 and 42-127.

§ 36-92 speaks of "the non-refundable application fee paid to the city set forth in section 38-86(d)." The $500 non-refundable application fee is in § 36-86(d), six sections earlier. The official online code has both slips (source 1).

## Changes

### Change 1: 42-126

Section: us-mi-greenville/code/944
Action: replace

Edit:
```diff
- Sec. 20-126. Use of bicycle paths required.
+ Sec. 42-126. Use of bicycle paths required.
```

Before:
~~~
Sec. 20-126. Use of bicycle paths required.
~~~

After:
~~~
Sec. 42-126. Use of bicycle paths required.
~~~

Why: it sits between 42-125 and 42-127 (united-states/states/michigan/counties/montcalm-county/towns/greenville/laws/city-code-locus/42-traffic-and-parking.md).

### Change 2: 36-86(d)

Section: us-mi-greenville/code/859
Action: replace

Edit:
```diff
- set forth in section 38-86(d), a telecommunications
+ set forth in section 36-86(d), a telecommunications
```

Before:
~~~
set forth in section 38-86(d), a telecommunications
~~~

After:
~~~
set forth in section 36-86(d), a telecommunications
~~~

Why: § 36-86(d) sets the one-time, non-refundable fee (us-mi-greenville/code/853).

## Key claims

- "Sec. 20-126" sits between 42-125 and 42-127 (united-states/states/michigan/counties/montcalm-county/towns/greenville/laws/city-code-locus/42-traffic-and-parking.md).
- § 36-92 cites 38-86(d) (united-states/states/michigan/counties/montcalm-county/towns/greenville/laws/city-code-locus/36-street-permits-and-repairs.md).
- § 36-86(d) sets a $500 non-refundable application fee (united-states/states/michigan/counties/montcalm-county/towns/greenville/laws/city-code-locus/36-street-permits-and-repairs.md).
- The official online code, updated October 8, 2026, has both (source 1).

## Who gains and who pays

**Gains:** bike riders, phone and internet companies, and city staff.

**Pays:** the local government, for a note to its code publisher or a short ordinance. The cost is unverified and close to nothing.

**Loses:** nobody that we can see.

## Strongest argument against

Nobody is likely to be misled for long. These can wait for the next code update.

## Sources

1. https://library.municode.com/mi/greenville/codes/code_of_ordinances (official online code, §§ 36-86, 36-92 and the section between 42-125 and 42-127, read January 1, 2027)
