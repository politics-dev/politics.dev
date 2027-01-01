---
title: "Fix the police and fire health contribution and two wrong section numbers"
place: us-ca-san-jose
kind: cleanup
topic: government
author: zswetz
date: 2027-01-01
status: Proposed
---

## The pitch

San José's code tells some police officers and firefighters to pay "five percent (4.0%)" of base pay toward retiree health care. On a $150,000 salary, that gap is $1,500 a year. The city's own guide says 4.0%. This makes the words match, and fixes two references to a section that isn't there.

## The problem

**The contribution.** § 3.57.200 funds a health care account for police and fire. Paragraph A sets "four percent (4.0%)" for newer members. Paragraph B, for everyone else who joined, says "five percent (4.0%)."

The city's program description lists 4.0% for police and 4.0% for fire among those who opted in (source 1). Its 2018 question-and-answer sheet says the same (source 2).

**The references.** §§ 14.16.370 and 14.16.380 rely on "the Act cited in Section 14.36.360." The act, the Street Opening Act of 1903, is cited in § 14.16.360, just above them.

The official online code has both problems (sources 3 and 4).

## Changes

### Change 1: Four percent

Section: us-ca-san-jose/code/2236
Action: replace

Edit:
```diff
- shall make mandatory contributions equal to five percent (4.0%) of base pay.
+ shall make mandatory contributions equal to four percent (4.0%) of base pay.
```

Before:
~~~
shall make mandatory contributions equal to five percent (4.0%) of base pay.
~~~

After:
~~~
shall make mandatory contributions equal to four percent (4.0%) of base pay.
~~~

Why: the city's program description and its question-and-answer sheet both say 4.0% (sources 1 and 2).

### Change 2: Point to the section that cites the act

Section: us-ca-san-jose/code/7929
Action: replace

Edit:
```diff
- of the Act cited in Section 14.36.360,
+ of the Act cited in Section 14.16.360,
```

Before:
~~~
of the Act cited in Section 14.36.360,
~~~

After:
~~~
of the Act cited in Section 14.16.360,
~~~

Why: § 14.16.360 names the Street Opening Act of 1903 (united-states/states/california/counties/santa-clara-county/towns/san-jose/laws/city-code-locus/14-assessments-fees-and-reimbursements-2.md).

### Change 3: Same reference in the next section

Section: us-ca-san-jose/code/7930
Action: replace

Edit:
```diff
- of the Act cited in Section 14.36.360,
+ of the Act cited in Section 14.16.360,
```

Before:
~~~
of the Act cited in Section 14.36.360,
~~~

After:
~~~
of the Act cited in Section 14.16.360,
~~~

Why: same slip, same reason.

## Key claims

- § 3.57.200(B) says "five percent (4.0%)"; paragraph A says "four percent (4.0%)" (united-states/states/california/counties/santa-clara-county/towns/san-jose/laws/city-code-locus/03-employees-and-retirement-18.md).
- The city's VEBA program description, updated December 6, 2023, lists 4.0% for police and for fire (source 1).
- §§ 14.16.370 and 14.16.380 cite 14.36.360; the act is in § 14.16.360 (united-states/states/california/counties/santa-clara-county/towns/san-jose/laws/city-code-locus/14-assessments-fees-and-reimbursements-2.md).
- No section 14.36.360 was found in this repo's copy of the code. That it never existed is unverified.
- The official online code, updated November 11, 2026, has all three (sources 3 and 4).

## Who gains and who pays

**Gains:** police officers and firefighters, payroll, and anyone closing a street under the 1903 act.

**Pays:** the local government, for a short ordinance. The cost is unverified and close to nothing if it rides along with another change.

**Loses:** nobody that we can see.

## Strongest argument against

Payroll already uses 4.0%, going by the city's own guide, so nobody is known to be overcharged. This is insurance against a future dispute.

## Sources

1. https://sanjoseca.gov/home/showpublisheddocument/1962/638374774649230000 (City of San José, VEBA Program Description, read January 1, 2027)
2. https://sanjoseca.gov/home/showpublisheddocument/1966/636625050356170000 (City of San José, VEBA election questions and answers, read January 1, 2027)
3. https://library.municode.com/ca/san_jose/codes/code_of_ordinances (official online code, § 3.57.200, read January 1, 2027)
4. https://library.municode.com/ca/san_jose/codes/code_of_ordinances?nodeId=TIT14PUWOIM_CH14.16IMPRCO_PT3ACOPCLPR_14.16.370WOASCOTAPRAP (official online code, §§ 14.16.370 and 14.16.380, read January 1, 2027)
