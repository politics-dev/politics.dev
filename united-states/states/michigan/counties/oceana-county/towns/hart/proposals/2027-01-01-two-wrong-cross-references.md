---
title: "Fix two wrong section numbers in Hart"
place: us-mi-hart
kind: cleanup
topic: government
author: zswetz
date: 2027-01-01
status: Proposed
---

## The pitch

If Hart makes a street project bigger, neighbors who'd pay for it get a second hearing. The rule cites notice section 252.08. It's 208.08. The peddler fee rule cites section 850.01 for a license that 860.02 requires. Fix both numbers.

## The problem

§ 208.09 says that when a special assessment project grows, "another hearing shall be held pursuant to notice required by Section 252.08." The notice rule is § 208.08, the section just before it.

§ 860.04 says "No license required by Section 850.01 shall be issued" until the fee is paid. § 860.02 is the section that requires a peddler's license. The official online code has both numbers (source 1).

## Changes

### Change 1: The notice rule

Section: us-mi-hart/code/207
Action: replace

Edit:
```diff
- pursuant to notice required by Section 252.08.
+ pursuant to notice required by Section 208.08.
```

Before:
~~~
pursuant to notice required by Section 252.08.
~~~

After:
~~~
pursuant to notice required by Section 208.08.
~~~

Why: § 208.08 is the notice of hearing for these projects (us-mi-hart/code/206).

### Change 2: The license rule

Section: us-mi-hart/code/458
Action: replace

Edit:
```diff
- No license required by Section 850.01 shall be issued
+ No license required by Section 860.02 shall be issued
```

Before:
~~~
No license required by Section 850.01 shall be issued
~~~

After:
~~~
No license required by Section 860.02 shall be issued
~~~

Why: § 860.02 makes it unlawful to peddle without a license (us-mi-hart/code/456).

## Key claims

- § 208.09 cites 252.08 (united-states/states/michigan/counties/oceana-county/towns/hart/laws/city-code-locus/208-special-assessment-projects.md).
- § 208.08 sets the notice (united-states/states/michigan/counties/oceana-county/towns/hart/laws/city-code-locus/208-special-assessment-projects.md).
- § 860.04 cites 850.01 (united-states/states/michigan/counties/oceana-county/towns/hart/laws/city-code-locus/b860-peddler-licenses.md).
- § 860.02 is the license requirement (united-states/states/michigan/counties/oceana-county/towns/hart/laws/city-code-locus/b860-peddler-licenses.md).
- The official online code, complete to May 26, 2026, has both (source 1).

## Who gains and who pays

**Gains:** property owners who pay for street projects, and peddlers.

**Pays:** the local government, for a short ordinance. The cost is unverified and close to nothing if it rides along with another change.

**Loses:** nobody that we can see.

## Strongest argument against

For peddlers, 860.01 is closer to the number printed, so the city may have meant that one. But 860.01 only defines the word peddler. It doesn't require a license.

## Sources

1. https://codelibrary.amlegal.com/codes/hart/latest/overview (official online code, §§ 208.09 and 860.04, read January 1, 2027)

## Left alone

- § 1042.05 charges sewer hookup fees "up until January 1, 1990." We could not find what the city charges now.
- § 818.08 ends the marijuana rules three years after they took effect unless the council confirmed them. We could not tell whether it did. The city clerk would know.
