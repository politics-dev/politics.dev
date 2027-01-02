---
title: "A robot tax that only hits big companies replacing people with machines"
place: us
kind: amend
topic: taxes
author: zswetz
date: 2027-01-01
status: Proposed
---

## The pitch

When a company pays a worker, both of them pay taxes on it. When it buys a robot or software to replace that worker, it can write off the whole price in year one. We pay companies to swap people for machines. This ends that deal for companies with over $1 billion in yearly sales, but only in years when they're cutting what they pay American workers. A company that buys robots and keeps paying its people keeps the full break. The extra money goes to Social Security, which is supported by taxes on pay and runs short in 2032.

## The problem

The tax code treats people and machines very differently. A 2020 study by economists at MIT and Boston University put the tax on hiring someone at about 25.5%, and on equipment and software at about 5% after the 2017 tax law (source 1). In July 2025, Congress brought back a full write-off of machines and software in the first year and made it permanent (26 U.S.C. 168(k)).

So two choices that cost a company the same before tax don't cost the same after. A store that puts in self-checkout gets a tax break, and one that hires cashiers gets a tax bill. The economists found that this pushes companies to automate jobs even where machines aren't much better than people (source 1).

AI makes this bigger, because software can now do office work too. I found no reliable count of how many jobs it has replaced so far.

It also matters for Social Security, which is paid for mostly by taxes on wages. Its trustees said in 2026 that the retirement fund can pay full benefits only until late 2032, and about 78% after that (source 2). If pay shrinks and machines grow, that gets worse.

## Changes

### Change 1: No first-year write-off for machines that replace people

Section: us/usc/26/168
Action: insert-after
Placement: at the end of section 168(k)(9)

Edit:
```diff
  (B) any property used in a trade or business that has had floor plan financing indebtedness
  (as defined in paragraph (9) of section 163(j)), if the floor plan financing interest
  related to such indebtedness was taken into account under paragraph (1)(C) of such section.
+ (C) any automation property placed in service by a large employer in a taxable year for
+ which paragraph (11) applies to the employer.
```

Before:
~~~
(B) any property used in a trade or business that has had floor plan financing indebtedness (as defined in paragraph (9) of section 163(j)), if the floor plan financing interest related to such indebtedness was taken into account under paragraph (1)(C) of such section.
~~~

After:
~~~
(C) any automation property placed in service by a large employer in a taxable year for which paragraph (11) applies to the employer.
~~~

Why: the company still deducts the whole cost, spread over the normal years. It loses only the head start.

### Change 2: Who is covered, and when

Section: us/usc/26/168
Action: insert-after
Placement: at the end of section 168(k)

Edit:
```diff
  (C) Form of election.—Any election under this paragraph shall be made at such time and in
  such form and manner as the Secretary may prescribe.
+ (11) Large employers that automate while cutting payroll.—
+ (A) When this paragraph applies.—This paragraph applies to a large employer for a taxable
+ year if its United States payroll for the year is less than its average United States
+ payroll for the 3 preceding taxable years, adjusted for inflation.
+ (B) Large employer.—The term "large employer" means a person whose average annual gross
+ receipts for the 3 preceding taxable years exceed $1,000,000,000. All persons treated as a
+ single employer under subsection (a) or (b) of section 52 shall be treated as one person.
+ (C) United States payroll.—The term "United States payroll" means the total wages (as
+ defined in section 3121(a), without regard to the contribution and benefit base) that an
+ employer pays for services performed in the United States, except that wages above $500,000
+ paid to any one person in a year are not counted. The Secretary shall provide for
+ adjustments when a business is bought or sold, and shall count amounts paid to a staffing
+ company for workers who replace employees.
+ (D) Automation property.—The term "automation property" means—
+ (i) industrial and service robots;
+ (ii) self-service checkout, ordering, and payment equipment;
+ (iii) vehicles and equipment that operate without a human operator; and
+ (iv) computer software, including an artificial intelligence model, and computer equipment
+ used mainly to run it, if it is used to perform tasks that employees of the taxpayer perform
+ or performed.
+ (E) Exceptions.—The term "automation property" does not include property that is used mainly
+ to protect workers from injury, to help a person with a disability do a job, or to do work
+ that the Secretary of Labor determines is too dangerous for people.
+ (F) Report.—The Secretary shall report to Congress every 2 years on the revenue from this
+ paragraph and its effects on employment and wages.
```

Before:
~~~
(C) Form of election.—Any election under this paragraph shall be made at such time and in such form and manner as the Secretary may prescribe.
~~~

After:
~~~
(11) Large employers that automate while cutting payroll.—

(A) When this paragraph applies.—This paragraph applies to a large employer for a taxable year if its United States payroll for the year is less than its average United States payroll for the 3 preceding taxable years, adjusted for inflation.

(B) Large employer.—The term "large employer" means a person whose average annual gross receipts for the 3 preceding taxable years exceed $1,000,000,000. All persons treated as a single employer under subsection (a) or (b) of section 52 shall be treated as one person.

(C) United States payroll.—The term "United States payroll" means the total wages (as defined in section 3121(a), without regard to the contribution and benefit base) that an employer pays for services performed in the United States, except that wages above $500,000 paid to any one person in a year are not counted. The Secretary shall provide for adjustments when a business is bought or sold, and shall count amounts paid to a staffing company for workers who replace employees.

(D) Automation property.—The term "automation property" means—

(i) industrial and service robots;

(ii) self-service checkout, ordering, and payment equipment;

(iii) vehicles and equipment that operate without a human operator; and

(iv) computer software, including an artificial intelligence model, and computer equipment used mainly to run it, if it is used to perform tasks that employees of the taxpayer perform or performed.

(E) Exceptions.—The term "automation property" does not include property that is used mainly to protect workers from injury, to help a person with a disability do a job, or to do work that the Secretary of Labor determines is too dangerous for people.

(F) Report.—The Secretary shall report to Congress every 2 years on the revenue from this paragraph and its effects on employment and wages.
~~~

Why: the payroll test is what makes this different from most robot taxes. A company that automates and grows isn't touched. The $1 billion line keeps small and mid-size manufacturers out.

### Change 3: Send the money to Social Security

Section: us/usc/42
Action: new-section
Placement: after 42 U.S.C. § 401

Edit:
```diff
+ § 401a. Transfer of automation revenue to the Old-Age and Survivors Insurance Trust Fund.
+ (a) Appropriation.—There is appropriated to the Federal Old-Age and Survivors Insurance
+ Trust Fund for each fiscal year an amount equal to the increase in revenue for that year, as
+ estimated by the Secretary of the Treasury, from paragraphs (9)(C) and (11) of section
+ 168(k) of title 26.
+ (b) Timing.—The Secretary of the Treasury shall transfer the amount at least every quarter
+ on the basis of estimates, and shall correct later transfers for any error in them. An
+ amount under subsection (a) may not be less than zero.
+ (c) Effective date.—Paragraphs (9)(C) and (11) of section 168(k) of title 26 apply to
+ property placed in service in taxable years beginning after December 31, 2027.
```

After:
~~~
§ 401a. Transfer of automation revenue to the Old-Age and Survivors Insurance Trust Fund.

(a) Appropriation.—There is appropriated to the Federal Old-Age and Survivors Insurance Trust Fund for each fiscal year an amount equal to the increase in revenue for that year, as estimated by the Secretary of the Treasury, from paragraphs (9)(C) and (11) of section 168(k) of title 26.

(b) Timing.—The Secretary of the Treasury shall transfer the amount at least every quarter on the basis of estimates, and shall correct later transfers for any error in them. An amount under subsection (a) may not be less than zero.

(c) Effective date.—Paragraphs (9)(C) and (11) of section 168(k) of title 26 apply to property placed in service in taxable years beginning after December 31, 2027.
~~~

Why: Social Security loses money when wages shrink, so the revenue goes back to it. This follows how part of the income tax on benefits already goes to the trust funds.

## Key claims

- Companies can write off 100% of the cost of qualified property in its first year (united-states/laws/usc/26/ch1/168.md).
- Economists estimated a 25.5% tax on labor and about 5% on equipment and software after 2017 (source 1).
- Social Security's retirement fund is projected to run short in the fourth quarter of 2032, when it could pay 78% of benefits (source 2).
- A 2021 study found that an earlier version of the first-year write-off raised employment at the plants that used it by about 9.5%, with no gain in average pay (source 3).
- A House bill from August 2026 would tax AI revenue instead (source 4).
- How much this would raise is unverified. I found no estimate for a design like this one. Much of it is timing, since the company still gets the deduction later.
- Whether it would save jobs is unverified.

## Who gains and who pays

**Gains:** workers at very large companies, because replacing them would no longer come with a bonus from the tax code. People on Social Security gain a little, since the money goes to the trust fund.

**Pays:** companies with more than $1 billion in sales that automate while they cut payroll. They'd pay more tax in the first years and less later. Some of that would reach customers as higher prices. The IRS would need to check payroll and sort out which software counts.

**Loses:** companies that make robots, self-checkout machines and AI software could sell less. A reader should know that an AI assistant made by a company this law could affect helped draft it.

## Strongest argument against

Machines make us richer. Tax them more and we get fewer of them, lower productivity and, in the end, lower pay, while China and others don't hold back. The best study of this tax break points the other way from what people expect: plants that got it hired more people, not fewer (source 3). The Tax Foundation makes a broader case against special taxes on AI (source 5).

It's also hard to run. What counts as a robot? Is a spreadsheet automation? A company could rent AI by the month as a service, rather than buy it, and this law wouldn't reach that. A business losing sales in a recession would cut payroll and get hit with a tax bill at the worst time.

The reply is that this doesn't tax machines more than people. It only stops paying companies extra to replace people, and only the largest ones, only in years when their payroll shrinks. If a machine is really better, a company will still buy it.

## Sources

1. https://economics.mit.edu/sites/default/files/publications/Does%20the%20US%20Tax%20Code%20Favor%20Automation.pdf (Acemoglu, Manera and Restrepo, 2020)
2. https://www.ssa.gov/oact/trsum/ (Social Security trustees' summary, 2026)
3. https://www.nber.org/papers/w29485 (study of the first-year write-off and manufacturing jobs)
4. https://www.techtimes.com/articles/324177/20260812/casars-ai-token-tax-would-end-payroll-subsidy-automation-fund-new-wpa.htm (Rep. Casar's AI tax bill, August 2026)
5. https://taxfoundation.org/blog/ai-tax-policy/ (Tax Foundation, against special AI taxes)

## Left alone

- A tax on AI sales, as in Rep. Casar's bill. It would raise more and reach AI sold as a service. It would also tax uses that replace nobody, such as a doctor checking a scan.
- A fee for each worker replaced. It sounds fair, and nobody can prove which machine replaced which person.
- Payroll taxes. Cutting them would fix the same gap from the other side, and it would cost Social Security money.
- The separate write-off for research and software development, 26 U.S.C. 174A.
