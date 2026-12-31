---
title: "Fix five wrong section numbers, including the one that starts the clock on an appeal"
place: us-nj-cherry-hill
kind: cleanup
topic: zoning
author: zswetz
date: 2026-12-31
status: Proposed
---

## The pitch

If the zoning board lets a developer build something the zoning doesn't allow, neighbors have 10 days to appeal to the Township Council. The code says the clock starts with publication "pursuant to §611." There is no § 611. The right section is § 711. This cleanup fixes that and four other wrong references: the notice rules for a zone change, pool fences, driveway aprons and landscape plans. No rule changes. People who read the code without a lawyer just land on the right page.

## The problem

Cherry Hill's zoning ordinance refers to its own sections hundreds of times. Checking each reference against the compiled text turned up several that point to a section that doesn't exist, or to one on another subject. Five are clear enough to fix with confidence:

- § 709.B, the 10-day deadline to appeal a use variance, cites § 611. Article VI ends at § 604. Notice of decisions is § 711, and § 709.F cites it correctly.
- § 813.C.4.c, the notice to neighbors about a zone change, cites § 605. What a notice must contain is in § 705.
- § 506.A.1.e, pool fences, cites § 410.G. Section 410 is an inclusionary housing zone. Pool rules are § 431.G.
- § 505.B, driveway aprons, cites "§505.4." The concrete standard is § 505.A.3.
- § 810's landscape plan item cites § 807.B.5. The landscape plan list is § 807.B.8.

The first matters most. State law sets the same 10-day limit, counted from publication, and a neighbor who can't tell when the clock started can lose the right to appeal.

## Changes

### Change 1: Appeal deadline points to the real notice section

Section: us-nj-cherry-hill/zoning/709
Action: replace

Edit:
```diff
  within ten (10) days after the date of publication
- of the decision pursuant to §611 by serving
+ of the decision pursuant to §711 by serving
```

Before:
~~~
within ten (10) days after the date of publication of the decision pursuant to §611 by serving
~~~

After:
~~~
within ten (10) days after the date of publication of the decision pursuant to §711 by serving
~~~

Why: § 711.B is the newspaper notice of decision (united-states/states/new-jersey/counties/camden-county/towns/cherry-hill/laws/zoning/711.md). There is no § 611.

### Change 2: Zone change notices point to the notice contents

Section: us-nj-cherry-hill/zoning/813
Action: replace

Edit:
```diff
- c. Notices shall contain the information required in §605.
+ c. Notices shall contain the information required in §705.F.
```

Before:
~~~
c. Notices shall contain the information required in §605.
~~~

After:
~~~
c. Notices shall contain the information required in §705.F.
~~~

Why: § 705.F lists what a notice must state (united-states/states/new-jersey/counties/camden-county/towns/cherry-hill/laws/zoning/705.md). There is no § 605.

### Change 3: Pool fence rule points to the pool rules

Section: us-nj-cherry-hill/zoning/506
Action: replace

Edit:
```diff
- in accordance with the Uniform Construction Code (UCC) and §410.G.
+ in accordance with the Uniform Construction Code (UCC) and §431.G.
```

Before:
~~~
in accordance with the Uniform Construction Code (UCC) and §410.G.
~~~

After:
~~~
in accordance with the Uniform Construction Code (UCC) and §431.G.
~~~

Why: § 431.G is "Swimming Pools & Cabanas" (united-states/states/new-jersey/counties/camden-county/towns/cherry-hill/laws/zoning/431.md). Section 410 has no subsection G.

### Change 4: Driveway aprons point to the concrete standard

Section: us-nj-cherry-hill/zoning/505
Action: replace

Edit:
```diff
- shall be poured concrete, per the standards of §505.4.
+ shall be poured concrete, per the standards of §505.A.3.
```

Before:
~~~
shall be poured concrete, per the standards of §505.4.
~~~

After:
~~~
shall be poured concrete, per the standards of §505.A.3.
~~~

Why: § 505.A.3 is "Concrete Pavement" (united-states/states/new-jersey/counties/camden-county/towns/cherry-hill/laws/zoning/505.md). Section 505.A.4 is porous asphalt, so it can't be what was meant.

### Change 5: Landscape plan points to the landscape list

Section: us-nj-cherry-hill/zoning/810
Action: replace

Edit:
```diff
- as listed in §807.B.5, shall be shown on landscaping
+ as listed in §807.B.8, shall be shown on landscaping
```

Before:
~~~
as listed in §807.B.5, shall be shown on landscaping
~~~

After:
~~~
as listed in §807.B.8, shall be shown on landscaping
~~~

Why: § 807.B.8 is the landscape plan and lists the areas of public use (united-states/states/new-jersey/counties/camden-county/towns/cherry-hill/laws/zoning/807.md).

## Key claims

- No § 605 or § 611 exists: Article VI has §§ 601 to 604 (united-states/states/new-jersey/counties/camden-county/towns/cherry-hill/laws/zoning/README.md).
- The Township's own copy of Article VII also says "§611" in § 709.B, so this isn't a copying error in this repo (source 1).
- State law gives 10 days from publication to appeal a use variance to the governing body (united-states/states/new-jersey/laws/statutes/40-55d/40-55D-17.md).
- None of the ten amending ordinances since November 2022 on the Township's list covers §§ 505, 506, 709, 810 or 813 (source 2).

## Who gains and who pays

**Gains:** neighbors who want to appeal, homeowners putting in a pool, fence or driveway, and staff who answer their questions. Applicants and their lawyers lose one small thing to argue about.

**Pays:** the Township, for drafting, a Planning Board review, two Council readings and a published notice. That cost is unverified. It drops to almost nothing if these fixes ride along with the next zoning amendment, and the Township has adopted several each year lately.

**Loses:** nobody. No standard, deadline or fee changes.

## Strongest argument against

It isn't worth an ordinance of its own. A court would almost certainly read "§611" as § 711, since § 709.F gets it right and state law sets the deadline anyway. No case is known where one of these errors cost someone a right. Staff time and hearing time would do more good on a rule that is actually unfair, and a short list like this can give the false impression that the rest of the code has been proofread.

The honest case for it is modest: it's cheap when bundled, it's certain to be right, and the appeal deadline is the kind of line a person reads alone, under time pressure, without a lawyer.

## Sources

1. https://www.chnj.gov/DocumentCenter/View/932 (Cherry Hill Township, Article VII)
2. https://www.chnj.gov/160/Zoning-Ordinance (the ordinance and its amendments)

## Left alone

- § 516 (stormwater) has several references that look wrong, such as "§516.E.617.a.ii." Later ordinances rewrote parts of that section, so it needs its own review against the current text.
- § 424.G.6 cites § 424.C.1. The right target isn't certain enough to fix by guessing.
