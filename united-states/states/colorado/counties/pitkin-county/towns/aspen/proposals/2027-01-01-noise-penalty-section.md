---
title: "Cite the real penalty rule for noise"
place: us-co-aspen
kind: cleanup
topic: public-safety
author: zswetz
date: 2027-01-01
status: Proposed
---

## The pitch

Aspen's noise chapter says violators are punished "as set forth in Section 1.04.180." The code's general penalty is § 1.04.080. The section right above this one gets it right. Since this rule can mean a fine or jail, the number should lead to the penalty.

## The problem

§ 18.04.100 says anyone who breaks the noise rules may be punished "as set forth in Section 1.04.180 of this Code."

§ 18.04.090 says the same thing and cites § 1.04.080, "General penalty for violations of Code." This repo's copy has no § 1.04.180. The sentence also says "other a fine" where the twin says "both a fine." The official online code shows both numbers, one above the other (source 1).

## Changes

### Change 1: The penalty sentence

Section: us-co-aspen/code/1057
Action: replace

Edit:
```diff
- may be punished by a fine, imprisonment or other a fine and imprisonment, as set forth in
- Section 1.04.180 of this Code.
+ may be punished by a fine, imprisonment or both a fine and imprisonment, as set forth in
+ Section 1.04.080 of this Code.
```

Before:
~~~
may be punished by a fine, imprisonment or other a fine and imprisonment, as set forth in Section 1.04.180 of this Code.
~~~

After:
~~~
may be punished by a fine, imprisonment or both a fine and imprisonment, as set forth in Section 1.04.080 of this Code.
~~~

Why: § 18.04.090 says "or both" and cites § 1.04.080 for the same penalty (us-co-aspen/code/1056).

## Key claims

- § 18.04.100 cites "Section 1.04.180" (united-states/states/colorado/counties/pitkin-county/towns/aspen/laws/city-code-locus/d18-noise-rules.md).
- § 18.04.090 cites § 1.04.080 (united-states/states/colorado/counties/pitkin-county/towns/aspen/laws/city-code-locus/d18-noise-rules.md).
- § 1.04.080 is the general penalty (united-states/states/colorado/counties/pitkin-county/towns/aspen/laws/city-code-locus/b01-code-basics-and-penalties.md).
- The official online code, updated September 25, 2026, reads the same (source 1).

## Who gains and who pays

**Gains:** people cited for noise, the police and the municipal court.

**Pays:** the local government, for a short ordinance. The cost is unverified and close to nothing if it rides along with another change.

**Loses:** someone who might have used the wrong number as a defense.

## Strongest argument against

§ 18.04.090 already sets the penalty, so the better fix may be to delete § 18.04.100 as a repeat. This proposal keeps both and corrects the number.

## Sources

1. https://library.municode.com/co/aspen/codes/municipal_code?nodeId=TIT18NOAB_CH18.04NOAB2_S18.04.100VI (official online code, §§ 18.04.090 and 18.04.100, read January 1, 2027)
