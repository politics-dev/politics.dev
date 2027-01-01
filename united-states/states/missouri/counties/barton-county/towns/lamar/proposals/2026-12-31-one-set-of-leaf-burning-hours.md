---
title: "Keep the leaf-burning hours in one place"
place: us-mo-lamar
kind: cleanup
topic: environment
author: zswetz
date: 2026-12-31
status: Proposed
---

## The pitch

Lamar has updated its leaf-burning rule twice in recent years, most recently in July 2025. An older rule in the trash chapter never moved. It still says noon to 7:00 p.m. and carries its own fine. Someone burning leaves at 10:30 in the morning is following the new rule and breaking the old one. This points the old section at the current one, so the hours live in one place.

## The problem

§ 38-29(c)(1)b lets people burn leaves and yard trimmings "between the hours of 12:00 noon and 7:00 p.m." and says fires must be out by 7:00. It cites a 1987 ordinance. Breaking it is a misdemeanor with a fine of up to $100.

§ 20-33, in the fire chapter, covers the same burning. Ordinance No. 1827 updated it in 2017, when burning ran from noon until 30 minutes after sunset. Since Ordinance No. 1942, adopted July 21, 2025, it starts at 10:00 a.m. and has a wind limit. The current text is in the official online code (source 1). This repo's copy of § 20-33 still has the 2017 version, which began at noon.

The official code still prints the old hours in § 38-29 (source 2).

## Changes

### Change 1: Point the trash chapter at the fire chapter

Section: us-mo-lamar/code/860
Action: replace

Edit:
```diff
  It shall be permissible to burn
- such leaves, twigs, and rakings, burn off yards, lots, and gardens between the hours of
- 12:00 noon and 7:00 p.m., provided that such permissive burning shall at all times be
- supervised by a responsible person and further provided that all permissive fires shall be
- completely extinguished at the hour of 7:00 p.m.
+ such leaves, twigs, and rakings, and to burn off yards, lots, and gardens, during the hours
+ and under the conditions set in section 20-33.
```

Before:
~~~
It shall be permissible to burn such leaves, twigs, and rakings, burn off yards, lots, and gardens between the hours of 12:00 noon and 7:00 p.m., provided that such permissive burning shall at all times be supervised by a responsible person and further provided that all permissive fires shall be completely extinguished at the hour of 7:00 p.m.
~~~

After:
~~~
It shall be permissible to burn such leaves, twigs, and rakings, and to burn off yards, lots, and gardens, during the hours and under the conditions set in section 20-33.
~~~

Why: § 20-33 is the later rule, updated in 2017 and 2025 (source 1). Pointing to it means the next change only has to be made once.

## Key claims

- § 38-29 says noon to 7:00 p.m. and cites Ord. No. 1375 from 1987 (united-states/states/missouri/counties/barton-county/towns/lamar/laws/city-code-locus/38-trash-collection-and-disposal.md).
- This repo's copy of § 20-33 says noon until 30 minutes after sunset, from Ord. No. 1827 in 2017 (united-states/states/missouri/counties/barton-county/towns/lamar/laws/city-code-locus/20-fire-department.md).
- The official online code, updated June 17, 2026, says 10:00 a.m. until 30 minutes after sunset, and cites Ord. No. 1942, 7-21-2025 (source 1).
- The official online code still has the old hours in § 38-29 (source 2).

## Who gains and who pays

**Gains:** anyone with a yard full of leaves, and the police and fire staff who get the calls.

**Pays:** the local government, for a short ordinance. The cost is unverified and close to nothing if it rides along with another change.

**Loses:** neighbors bothered by smoke who would like the shorter hours back.

## Strongest argument against

Smoke bothers people with asthma, and the older, shorter window protected them better. If the council is going to touch this, it could go the other way and shorten the hours in § 20-33.

## Sources

1. https://library.municode.com/mo/lamar/codes/code_of_ordinances (official online code, § 20-33, read December 31, 2026)
2. https://library.municode.com/mo/lamar/codes/code_of_ordinances?nodeId=COOR_CH38SOWA_ARTIISTCODI_S38-29DISOWALA (official online code, § 38-29, read December 31, 2026)

## Left alone

- The business burning rule appears in both sections too, but the two versions agree.
