---
title: "Fix two wrong numbers: the penalty for abandoning an animal, and a 1993 deadline"
place: us-ga-echols-county
kind: cleanup
topic: government
author: zswetz
date: 2026-12-31
status: Proposed
---

## The pitch

Abandoning a pet is illegal in Echols County, but the section that says so sends you to the wrong place for the penalty. It points to a rule about officers' job titles. The real penalty section is 1-19, and the rest of the county code cites it correctly. This fixes that, along with a deadline in the adult business rules that is 120 days in one sentence and "such 90-day period" in the next. No rule gets tougher or looser. The code just says what it means.

## The problem

**Abandoned animals.** § 10-78 says a person who abandons a domestic animal is "punished as provided in section 1-7." § 1-7 is about what titles of officers mean. The general penalty is § 1-19: a fine of up to $1,000, up to 180 days, or both.

**Adult businesses.** § 6-34 gives existing businesses "120 days from the effective date" of the 1993 ordinance to comply. The next sentence closes those that haven't complied "at the end of such 90-day period." No 90-day period has been mentioned. "Such" can only point back to the 120 days.

Both errors are in the official online code (sources 1 and 2).

## Changes

### Change 1: Send animal abandonment to the real penalty section

Section: us-ga-echols-county/code/280
Action: replace

Edit:
```diff
  shall be in violation of this section and
- punished as provided in section 1-7.
+ punished as provided in section 1-19.
```

Before:
~~~
shall be in violation of this section and punished as provided in section 1-7.
~~~

After:
~~~
shall be in violation of this section and punished as provided in section 1-19.
~~~

Why: § 1-19 is "General penalty"; § 1-7 is "References to titles of officers, employees, public bodies" (united-states/states/georgia/towns/echols-county/laws/city-code-locus/01-code-adoption-and-rules.md).

### Change 2: One deadline, not two

Section: us-ga-echols-county/code/205
Action: replace

Edit:
```diff
- at the end of such 90-day period shall cease and desist such use
+ at the end of such 120-day period shall cease and desist such use
```

Before:
~~~
at the end of such 90-day period shall cease and desist such use
~~~

After:
~~~
at the end of such 120-day period shall cease and desist such use
~~~

Why: "such" refers to the period just described, and the only one described is 120 days (united-states/states/georgia/towns/echols-county/laws/city-code-locus/06-adult-business-licenses.md).

## Key claims

- § 10-78 cites § 1-7, which sets no penalty (united-states/states/georgia/towns/echols-county/laws/city-code-locus/10-animals-and-dogs.md; united-states/states/georgia/towns/echols-county/laws/city-code-locus/01-code-adoption-and-rules.md).
- Other penalty clauses in the code, including § 10-62 in the same chapter and § 6-33, cite § 1-19 (united-states/states/georgia/towns/echols-county/laws/city-code-locus/10-animals-and-dogs.md; united-states/states/georgia/towns/echols-county/laws/city-code-locus/06-adult-business-licenses.md).
- § 6-34 says 120 days, then "such 90-day period" (united-states/states/georgia/towns/echols-county/laws/city-code-locus/06-adult-business-licenses.md).
- The official online code has both errors. It was last updated September 17, 2009 and is codified through January 7, 2008, so a later county ordinance could have changed either section: unverified (sources 1 and 2).
- The 1993 deadline ran out more than 30 years ago, so Change 2 affects no business today (united-states/states/georgia/towns/echols-county/laws/city-code-locus/06-adult-business-licenses.md).

## Who gains and who pays

**Gains:** animal control, the magistrate court and residents reading a citation, who can find the penalty. The adult business fix mostly helps whoever next copies or updates that article.

**Pays:** the county, for a short ordinance. Cost unverified. It makes most sense as part of the county's next code update.

**Loses:** nobody. § 1-19 already applies to any violation that has no penalty of its own.

## Strongest argument against

Neither fix changes an outcome. § 1-19(e) covers every violation without its own penalty, so a judge can already fine someone for abandoning an animal. The adult business deadline expired in 1993. A small county with a code last updated in 2009 has bigger gaps to close, and a full update would catch these on the way.

On the deadline, the county's 1993 original wasn't found. If it said 90 days in both places, 120 is the error. It makes no difference now, since both dates are long past.

## Sources

1. https://library.municode.com/ga/echols_county/codes/code_of_ordinances?nodeId=PTIICOOR_CH6AMEN (official online code, Chapter 6, read December 31, 2026)
2. https://library.municode.com/ga/echols_county/codes/code_of_ordinances?nodeId=PTIICOOR_CH10AN (official online code, Chapter 10, read December 31, 2026)

## Left alone

- § 6-104(a)(4) mentions "Georgia or Tennessee laws," though Echols County borders Florida. It may be copied from another county's ordinance. What the county meant isn't clear enough to fix by guessing.
