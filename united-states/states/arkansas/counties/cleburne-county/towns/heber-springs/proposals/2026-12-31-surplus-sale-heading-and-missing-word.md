---
title: "Make the surplus property rule say $20,000 all the way through"
place: us-ar-heber-springs
kind: cleanup
topic: government
author: zswetz
date: 2026-12-31
status: Proposed
---

## The pitch

When Heber Springs sells off an old truck or spare equipment, the code says when the Mayor can skip taking bids. In 2025 the council's update put that line at $20,000, the same as state law. But the heading still says "less than five thousand dollars," and the sentence that requires bids lost a word: it now says "the sum of thousand dollars ($20,000.00)." This fixes both. The rule stays exactly where the council put it. Anyone skimming the headings, or checking whether a sale needed bids, gets the right number the first time.

## The problem

§ 3.04.04 is headed "Sale or exchange of supplies, materials or equipment valued at less than five thousand dollars." The text under it uses $20,000 three times. It was last changed by Ordinance No. 2025-04, § 4, on May 20, 2025.

The second sentence also has a gap. It bars a sale without bids "if the value thereof exceeds the sum of thousand dollars ($20,000.00)." The word "twenty" is missing, so the words and the figure don't match.

Both errors are in the official online code too (source 1), so they are not copying errors in this repo.

A heading is a signpost, and this one sends people to the wrong number. A resident asking whether the city should have taken bids on a $12,000 mower would read the heading and think yes.

## Changes

### Change 1: Heading matches the rule

Section: us-ar-heber-springs/code/205
Action: replace

Edit:
```diff
  3.04.04 Sale or exchange of supplies, materials or
- equipment valued at less than five thousand dollars
+ equipment valued at less than twenty thousand dollars
```

Before:
~~~
3.04.04 Sale or exchange of supplies, materials or equipment valued at less than five thousand dollars
~~~

After:
~~~
3.04.04 Sale or exchange of supplies, materials or equipment valued at less than twenty thousand dollars
~~~

Why: the text sets the limit at $20,000, and Ark. Code § 14-54-302(c) and (d) use the same figure (united-states/states/arkansas/laws/statutes/14/54-powers-of-municipalities-generally.md).

### Change 2: Put back the missing word

Section: us-ar-heber-springs/code/205
Action: replace

Edit:
```diff
- if the value thereof exceeds the sum of thousand dollars ($20,000.00)
+ if the value thereof exceeds the sum of twenty thousand dollars ($20,000.00)
```

Before:
~~~
if the value thereof exceeds the sum of thousand dollars ($20,000.00)
~~~

After:
~~~
if the value thereof exceeds the sum of twenty thousand dollars ($20,000.00)
~~~

Why: the figure in the same phrase is $20,000.00, and the sentences before and after it both say "twenty-thousand dollars."

## Key claims

- The heading says five thousand dollars and the text says $20,000.00 three times (united-states/states/arkansas/counties/cleburne-county/towns/heber-springs/laws/city-code-locus/03-purchasing-and-finance.md).
- The section was last amended by Ord. No. 2025-04, § 4, adopted 5-20-25 (united-states/states/arkansas/counties/cleburne-county/towns/heber-springs/laws/city-code-locus/03-purchasing-and-finance.md).
- The official online code, updated March 18, 2026 and codified through an ordinance of December 18, 2025, has both errors (source 1).
- State law lets a mayor sell city personal property worth $20,000 or less, and requires bids above $20,000 unless the mayor certifies a lower market value (united-states/states/arkansas/laws/statutes/14/54-powers-of-municipalities-generally.md; the state auditors' December 2025 guide says the same, source 2).
- That the five-thousand heading is left over from the original Ordinance No. 398 is likely but unverified.

## Who gains and who pays

**Gains:** city staff who follow the rule, bidders and residents who check on it, and the next auditor.

**Pays:** almost nobody. The codifier may be able to fix the heading without an ordinance. The missing word may need the council to confirm it. Cost unverified.

**Loses:** nobody. The limit doesn't move.

## Strongest argument against

It changes nothing in practice. The figure in parentheses already shows what the council meant, and headings rarely decide a case. The council's time is better spent elsewhere, and this should wait for the next purchasing update.

There is also a fair argument that $20,000 is a lot for a small city to sell without bids, and that the old $5,000 was better. That is a real debate, but the council settled it in 2025, and a cleanup shouldn't reopen it through the back door.

## Sources

1. https://library.municode.com/ar/heber_springs/codes/municipal_code?nodeId=TIT3FIAF_CH3.04PU (official online code, Chapter 3.04, read December 31, 2026)
2. https://arklegaudit.gov/docs/Prep_For_Audit.pdf (Arkansas Legislative Audit, Preparing for a Legislative Audit, December 9, 2025)

## Left alone

- An item worth exactly $20,000 falls between "less than" and "exceeds." State law says "$20,000 or less." Choosing a side is the council's call, so it isn't changed here.
- The spelling "twenty-thousand" elsewhere in the section. It reads oddly but misleads nobody.
