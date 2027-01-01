---
title: "Fix a curfew that starts at lunchtime, and one length for yard sale permits"
place: us-ms-kosciusko
kind: cleanup
topic: public-safety
author: zswetz
date: 2026-12-31
status: Proposed
---

## The pitch

As written, Kosciusko's weekend curfew for teenagers starts at 12:30 in the afternoon. It should say 12:30 a.m. The city's yard sale rules also give two lengths for the same permit: a week in the 1986 rule and three days in the 2008 one. This fixes both, using the newer yard sale rule.

## The problem

§ 16-14(a) sets a curfew for minors from 11:00 p.m. on weeknights. For weekends it says "12:30 p.m. Saturday to 6:00 a.m. Saturday; and 12:30 p.m. Sunday to 6:00 a.m. Sunday." Those spans run backward. With a.m. they make sense: half past midnight to 6:00 the same morning.

§ 15-22(a) says a garage, carport or rummage sale permit can't last "more than one (1) week." § 15-25, adopted in 2008 and amended in 2009, covers the same sales. It says the permit "shall be valid for a period of three (3) consecutive days."

The official online code has both problems (sources 1 to 3).

## Changes

### Change 1: The curfew starts after midnight

Section: us-ms-kosciusko/code/477
Action: replace

Edit:
```diff
- 12:30 p.m. Saturday to 6:00 a.m. Saturday; and 12:30 p.m. Sunday to 6:00 a.m. Sunday;
+ 12:30 a.m. Saturday to 6:00 a.m. Saturday; and 12:30 a.m. Sunday to 6:00 a.m. Sunday;
```

Before:
~~~
12:30 p.m. Saturday to 6:00 a.m. Saturday; and 12:30 p.m. Sunday to 6:00 a.m. Sunday;
~~~

After:
~~~
12:30 a.m. Saturday to 6:00 a.m. Saturday; and 12:30 a.m. Sunday to 6:00 a.m. Sunday;
~~~

Why: a span that ends at 6:00 a.m. Saturday has to start before it, and the weeknight curfew is also a nighttime one (united-states/states/mississippi/counties/attala-county/towns/kosciusko/laws/city-code-locus/16-noise-and-public-conduct.md).

### Change 2: Three days in both yard sale rules

Section: us-ms-kosciusko/code/404
Action: replace

Edit:
```diff
  but no permit shall be valid for
- a period of more than one (1) week.
+ a period of more than three (3) consecutive days.
```

Before:
~~~
but no permit shall be valid for a period of more than one (1) week.
~~~

After:
~~~
but no permit shall be valid for a period of more than three (3) consecutive days.
~~~

Why: § 15-25(2), the later rule, sets three consecutive days and defines yard sales to include garage and rummage sales (united-states/states/mississippi/counties/attala-county/towns/kosciusko/laws/city-code-locus/15-business-licenses-and-vending.md).

## Key claims

- § 16-14(a) says 12:30 p.m. for both weekend nights (united-states/states/mississippi/counties/attala-county/towns/kosciusko/laws/city-code-locus/16-noise-and-public-conduct.md).
- § 15-22 comes from Ord. No. 372 of 1986; § 15-25 from Ord. No. 622 of 2008 and No. 623 of 2009 (united-states/states/mississippi/counties/attala-county/towns/kosciusko/laws/city-code-locus/15-business-licenses-and-vending.md).
- The official online code, updated May 30, 2025, has the curfew times (source 1), the one-week permit (source 2) and the three-day permit (source 3).
- That the council meant 12:30 a.m. follows from the sentence. The signed ordinance was not seen: unverified.

## Who gains and who pays

**Gains:** teenagers and parents who read the curfew, people planning a yard sale, and the clerk who issues the permit.

**Pays:** the local government, for a short ordinance. The cost is unverified and close to nothing if it rides along with another change.

**Loses:** someone who wants a week-long sale. The newer rule already stops at three days.

## Strongest argument against

Nobody is arresting teenagers at lunchtime on a Saturday, and the clerk presumably writes three days on every permit. The curfew section may deserve a full review instead of a one-letter fix.

## Sources

1. https://library.municode.com/ms/kosciusko/codes/code_of_ordinances?nodeId=MUNICIPAL_CODE_CH16OFMIPR_ARTIINGE_S16-14CUUNMI (official online code, § 16-14, read December 31, 2026)
2. https://library.municode.com/ms/kosciusko/codes/code_of_ordinances?nodeId=MUNICIPAL_CODE_CH15OCLITARE_ARTIIGACARUSA_S15-22APPEDU (official online code, § 15-22, read December 31, 2026)
3. https://library.municode.com/ms/kosciusko/codes/code_of_ordinances?nodeId=MUNICIPAL_CODE_CH15OCLITARE_ARTIIGACARUSA_S15-25YASA (official online code, § 15-25, read December 31, 2026)

## Left alone

- § 15-23 allows two sales in six months and § 15-25 allows four permits a year. Those can both be met, so they stay.
