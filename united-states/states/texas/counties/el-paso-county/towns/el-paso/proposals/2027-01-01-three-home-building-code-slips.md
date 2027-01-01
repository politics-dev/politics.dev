---
title: "Fix three mix-ups in the El Paso home building rules"
place: us-tx-el-paso
kind: cleanup
topic: housing
author: zswetz
date: 2027-01-01
status: Proposed
---

## The pitch

El Paso's 2023 home building rules adopt parts of a national code by name. Three names don't match. The water pipe sizing rule adopts "Venting methods." The heating rule cites the wrong section. The straw wall rule cites "Appendix R." Builders need the right pages.

## The problem

Three sections say one thing in the heading and another in the text:

- § 18.10.363 is "Appendix AP, Sizing of Water Piping Systems," but adopts "Appendix AP, Venting methods." Venting methods is Appendix AN, one section up.
- § 18.10.060 is about Section R303.10, and the new text is numbered R303.10, but it says it amends "Section R303.8."
- § 18.10.365 is "Appendix AR, Light Straw Construction," but adopts "Appendix R."

The official online code has all three (source 1).

## Changes

### Change 1: Water pipe sizing

Section: us-tx-el-paso/code/2710
Action: replace

Edit:
```diff
- Edition Appendix AP, Venting methods, is hereby
+ Edition Appendix AP, Sizing of Water Piping Systems, is hereby
```

Before:
~~~
Edition Appendix AP, Venting methods, is hereby
~~~

After:
~~~
Edition Appendix AP, Sizing of Water Piping Systems, is hereby
~~~

Why: the heading says so, and § 18.10.362 already adopts Venting Methods as Appendix AN (us-tx-el-paso/code/2709).

### Change 2: Heating

Section: us-tx-el-paso/code/2672
Action: replace

Edit:
```diff
- Section R303.8, Required heating, is hereby
+ Section R303.10, Required heating, is hereby
```

Before:
~~~
Section R303.8, Required heating, is hereby
~~~

After:
~~~
Section R303.10, Required heating, is hereby
~~~

Why: the heading and the new text both say R303.10 (us-tx-el-paso/code/2672).

### Change 3: Straw walls

Section: us-tx-el-paso/code/2712
Action: replace

Edit:
```diff
- Edition Appendix R, Light Straw
+ Edition Appendix AR, Light Straw
```

Before:
~~~
Edition Appendix R, Light Straw
~~~

After:
~~~
Edition Appendix AR, Light Straw
~~~

Why: the heading says AR, and the appendices around it are AQ and AS (us-tx-el-paso/code/2712).

## Key claims

- § 18.10.363 adopts "Appendix AP, Venting methods" (united-states/states/texas/counties/el-paso-county/towns/el-paso/laws/city-code-locus/i18-building-and-property-codes-1.md).
- § 18.10.362 adopts Appendix AN, Venting methods (united-states/states/texas/counties/el-paso-county/towns/el-paso/laws/city-code-locus/i18-building-and-property-codes-1.md).
- § 18.10.060 amends "R303.8" with text numbered R303.10 (united-states/states/texas/counties/el-paso-county/towns/el-paso/laws/city-code-locus/i18-building-and-property-codes-1.md).
- § 18.10.365 adopts "Appendix R" (united-states/states/texas/counties/el-paso-county/towns/el-paso/laws/city-code-locus/i18-building-and-property-codes-1.md).
- The official online code, updated December 21, 2026, has all three (source 1).

## Who gains and who pays

**Gains:** home builders, plan reviewers and people who buy the homes.

**Pays:** the local government, for a short ordinance. The cost is unverified and close to nothing if it rides along with another change.

**Loses:** nobody that we can see.

## Strongest argument against

The city adopts a new edition every few years, so these could wait for the next one. Inspectors already know which pages apply.

## Sources

1. https://library.municode.com/tx/el_paso/codes/code_of_ordinances (official online code, §§ 18.10.060, 18.10.363 and 18.10.365, Ordinance 019528, read January 1, 2027)

## Left alone

- § 18.10.367 adopts "Appendix U, Solar-Ready Provisions." The letter may also be out of date in the 2021 edition. Its heading and text agree, so we left it for the city to check.
