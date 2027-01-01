---
title: "Fix a wrong word and a wrong number in Davis"
place: us-ca-davis
kind: cleanup
topic: government
author: zswetz
date: 2027-01-01
status: Proposed
---

## The pitch

Davis updated its rules on moving lot lines in 2025. One line says a certificate "is been recorded." It means "has been." And the rule on hiring the city clerk cites section 02.03.020(e), with a stray zero. Two quick fixes.

## The problem

§ 36.12.120 says an approval runs out unless "A certificate of compliance for each affected parcel is been recorded by the city engineer."

§ 2.06.010 cites "Section 02.03.020(e)." The city manager's power to hire is § 2.03.020(e). The official online code has both slips (sources 1 and 2).

## Changes

### Change 1: Has been

Section: us-ca-davis/code/2091
Action: replace

Edit:
```diff
- for each affected parcel is been recorded by
+ for each affected parcel has been recorded by
```

Before:
~~~
for each affected parcel is been recorded by
~~~

After:
~~~
for each affected parcel has been recorded by
~~~

Why: the sentence needs "has" (united-states/states/california/counties/yolo-county/towns/davis/laws/city-code-locus/36-subdivision-maps-3.md).

### Change 2: 2.03.020(e)

Section: us-ca-davis/code/70
Action: replace

Edit:
```diff
- under Section 02.03.020(e) of the Davis
+ under Section 2.03.020(e) of the Davis
```

Before:
~~~
under Section 02.03.020(e) of the Davis
~~~

After:
~~~
under Section 2.03.020(e) of the Davis
~~~

Why: § 2.03.020(e) is the power to appoint staff (us-ca-davis/code/60).

## Key claims

- § 36.12.120 says "is been recorded" (united-states/states/california/counties/yolo-county/towns/davis/laws/city-code-locus/36-subdivision-maps-3.md).
- § 2.06.010 cites 02.03.020(e) (united-states/states/california/counties/yolo-county/towns/davis/laws/city-code-locus/02-city-government.md).
- § 2.03.020(e) lets the city manager appoint staff (united-states/states/california/counties/yolo-county/towns/davis/laws/city-code-locus/02-city-government.md).
- The official online code has both (sources 1 and 2).

## Who gains and who pays

**Gains:** people who move a lot line, and city staff.

**Pays:** the local government, for a note to its code publisher or a short ordinance. The cost is unverified and close to nothing.

**Loses:** nobody that we can see.

## Strongest argument against

Nobody would misread either one. They can ride along with the next update.

## Sources

1. https://ecode360.com/DA4922/search?query=%22is%20been%20recorded%22&scope=all&sortOrder=relevance (official online code, § 36.12.120, read January 1, 2027)
2. https://ecode360.com/DA4922/search?query=%2202.03.020%22&scope=all&sortOrder=relevance (official online code, § 2.06.010, read January 1, 2027)
