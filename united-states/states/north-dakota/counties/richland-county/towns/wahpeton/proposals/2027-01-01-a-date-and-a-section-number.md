---
title: "Fix a date from the year 1012 and a wrong section number"
place: us-nd-wahpeton
kind: cleanup
topic: taxes
author: zswetz
date: 2027-01-01
status: Proposed
---

## The pitch

Wahpeton stores can keep a little of the sales tax they collect. The code caps it at $37.50 a month "commencing on January 1, 1012." That's centuries before there was a city. It means 2012. A street map rule also cites 36-31 where it means 38-31.

## The problem

§ 40-29 caps what a store may keep each month, "commencing on January 1, 1012."

§ 38-32 is about the effect of a street map adopted "as provided in section 36-31." Maps are adopted under § 38-31, the section just before, and § 38-34 cites 38-31 for the same map. The official online code has both slips (source 1).

## Changes

### Change 1: 2012

Section: us-nd-wahpeton/code/1453
Action: replace

Edit:
```diff
- commencing on January 1, 1012, the maximum
+ commencing on January 1, 2012, the maximum
```

Before:
~~~
commencing on January 1, 1012, the maximum
~~~

After:
~~~
commencing on January 1, 2012, the maximum
~~~

Why: one digit is off, and no other year fits that way (united-states/states/north-dakota/counties/richland-county/towns/wahpeton/laws/city-code-locus/40-sales-lodging-and-restaurant-taxes.md).

### Change 2: 38-31

Section: us-nd-wahpeton/code/1387
Action: replace

Edit:
```diff
- adoption of a map as provided in section 36-31 shall
+ adoption of a map as provided in section 38-31 shall
```

Before:
~~~
adoption of a map as provided in section 36-31 shall
~~~

After:
~~~
adoption of a map as provided in section 38-31 shall
~~~

Why: § 38-31 is the map rule, and § 38-34 cites it correctly (us-nd-wahpeton/code/1386).

## Key claims

- § 40-29 says "January 1, 1012" (united-states/states/north-dakota/counties/richland-county/towns/wahpeton/laws/city-code-locus/40-sales-lodging-and-restaurant-taxes.md).
- § 38-32 cites 36-31 (united-states/states/north-dakota/counties/richland-county/towns/wahpeton/laws/city-code-locus/38-subdivisions-and-platting.md).
- § 38-34 cites 38-31 for the same map (united-states/states/north-dakota/counties/richland-county/towns/wahpeton/laws/city-code-locus/38-subdivisions-and-platting.md).
- The official online code, updated March 23, 2026, has both (source 1).
- We did not find the ordinance that set the cap, so 2012 is read from the digits: unverified.

## Who gains and who pays

**Gains:** store owners who file city sales tax, and land owners near planned streets.

**Pays:** the local government, for a short ordinance. The cost is unverified and close to nothing if it rides along with another change.

**Loses:** nobody that we can see.

## Strongest argument against

A cap that started in 1012 still applies today, so nobody pays a different amount.

## Sources

1. https://library.municode.com/nd/wahpeton/codes/code_of_ordinances (official online code, §§ 38-32 and 40-29, read January 1, 2027)
