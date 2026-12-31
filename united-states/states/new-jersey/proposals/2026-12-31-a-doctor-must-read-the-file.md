---
title: "A doctor, not an algorithm, must read your file before insurance says no"
place: us-nj
kind: amend
topic: health
author: zswetz
date: 2026-12-31
status: Proposed
---

## The pitch

When a New Jersey health insurer refuses care that your doctor ordered, state law says a physician has to make that decision. It doesn't say the physician has to open your file. This change does. Before a denial, a doctor would have to read your records and reach their own judgment. Software and AI could still sort requests and approve them fast, but couldn't be the reason for a no. The denial would give the doctor's name, the reason that applies to you, and whether AI was used. Insurers would also have to publish how often AI was involved and how often those denials were overturned.

## The problem

N.J.S.A. 17B:30-55.8 says any denial of prior authorization "shall be made by a physician." It controls who supervises that doctor and how the doctor is paid. It never says what the doctor must do before signing. The same law encourages automation: its findings say prior authorization "should utilize an automated process."

That gap matters because signing can be very fast. In 2023, ProPublica reported that doctors at one large insurer had denied more than 300,000 claims in two months, spending an average of 1.2 seconds on each. A computer had flagged the mismatches. The insurer called the reporting "biased and incomplete" (source 1). The story was about claims after treatment and a national company, and I found no public count for New Jersey.

Doctors think AI is making it worse. In a survey the American Medical Association released in February 2025, 61% said they were concerned that health plans' use of AI is increasing denials (source 2). That measures worry, not denials, and doctors are paid when care is approved.

California passed a law on this in 2024. It says AI may not deny, delay or modify care based on medical necessity, and that decision belongs to a licensed professional (source 3).

## Changes

### Change 1: The doctor has to review the case

Section: us-nj/statutes/17B:30-55.8
Action: replace

Edit:
```diff
  b. not be compensated by a payer based on the approval or
- denial rate of the reviewing physician; and
+ denial rate of the reviewing physician, or on the speed of the physician's reviews;
  c. not be provided preferential treatment by a payer in the requests for prior authorization
  of the reviewing physician if that physician is also
- a network provider for the payer.
+ a network provider for the payer; and
+ d. before making the adverse determination, personally review the covered person's relevant
+ medical records and any information submitted by the treating health care provider, and make
+ an independent medical judgment about that covered person.
+ A payer may use an artificial intelligence system, algorithm, or other automated tool to
+ sort, route, or approve requests. A payer shall not deny, delay, reduce, or end a service on
+ the basis of medical necessity by relying on the output of an automated tool in place of the
+ physician's judgment, or by relying on data about a group of patients without considering
+ the covered person's own condition. The payer shall keep a record of the documents the
+ physician reviewed and the time the review began and ended, and shall provide it to the
+ Department of Banking and Insurance on request.
```

Before:
~~~
b. not be compensated by a payer based on the approval or denial rate of the reviewing physician; and

c. not be provided preferential treatment by a payer in the requests for prior authorization of the reviewing physician if that physician is also a network provider for the payer.
~~~

After:
~~~
b. not be compensated by a payer based on the approval or denial rate of the reviewing physician, or on the speed of the physician's reviews;

c. not be provided preferential treatment by a payer in the requests for prior authorization of the reviewing physician if that physician is also a network provider for the payer; and

d. before making the adverse determination, personally review the covered person's relevant medical records and any information submitted by the treating health care provider, and make an independent medical judgment about that covered person.

A payer may use an artificial intelligence system, algorithm, or other automated tool to sort, route, or approve requests. A payer shall not deny, delay, reduce, or end a service on the basis of medical necessity by relying on the output of an automated tool in place of the physician's judgment, or by relying on data about a group of patients without considering the covered person's own condition. The payer shall keep a record of the documents the physician reviewed and the time the review began and ended, and shall provide it to the Department of Banking and Insurance on request.
~~~

Why: "made by a physician" becomes a real review that a regulator can check. Fast approvals stay legal.

### Change 2: The denial says who decided, why, and whether AI was used

Section: us-nj/statutes/17B:30-55.11
Action: insert-after

Edit:
```diff
  e. If a hospital or health care provider fails to respond to a payer's request for
  additional information necessary to render an authorization decision within 72 hours, the
  hospital or health care provider's request for authorization shall be deemed withdrawn.
+ f. A denial or limitation communicated under this section shall also be sent to the covered
+ person and shall state in plain language:
+ (1) the name, specialty, and state of licensure of the physician who made the determination;
+ (2) the reason as it applies to the covered person's own condition, and the clinical
+ criteria used;
+ (3) whether an artificial intelligence system, algorithm, or other automated tool was used
+ in reviewing the request, and for what purpose; and
+ (4) how to appeal, including to an independent reviewer.
```

Before:
~~~
e. If a hospital or health care provider fails to respond to a payer's request for additional information necessary to render an authorization decision within 72 hours, the hospital or health care provider's request for authorization shall be deemed withdrawn.
~~~

After:
~~~

f. A denial or limitation communicated under this section shall also be sent to the covered person and shall state in plain language:

(1) the name, specialty, and state of licensure of the physician who made the determination;

(2) the reason as it applies to the covered person's own condition, and the clinical criteria used;

(3) whether an artificial intelligence system, algorithm, or other automated tool was used in reviewing the request, and for what purpose; and

(4) how to appeal, including to an independent reviewer.
~~~

Why: a patient can't answer a decision when they don't know who made it or why.

### Change 3: Public numbers on AI and denials

Section: us-nj/statutes/17B:30-55.16
Action: replace

Edit:
```diff
  h. the number of appeals generated for cases denied in which there was
- inadequate or no prior clinical information.
+ inadequate or no prior clinical information; and
+ i. the number of denials in which an artificial intelligence system, algorithm, or other
+ automated tool was used in reviewing the request, the number of those denials appealed and
+ reversed, and the median time physicians spent on reviews that ended in a denial.
```

Before:
~~~
h. the number of appeals generated for cases denied in which there was inadequate or no prior clinical information.
~~~

After:
~~~
h. the number of appeals generated for cases denied in which there was inadequate or no prior clinical information; and

i. the number of denials in which an artificial intelligence system, algorithm, or other automated tool was used in reviewing the request, the number of those denials appealed and reversed, and the median time physicians spent on reviews that ended in a denial.
~~~

Why: insurers already have to publish denial statistics. This adds the numbers that would show whether there's a problem.

## Key claims

- State law requires a physician to make a denial, and doesn't say the physician must read the records (united-states/states/new-jersey/laws/statutes/17b-30/17B-30-55.8.md).
- The law's findings favor automated prior authorization (united-states/states/new-jersey/laws/statutes/17b-30/17B-30-55.2.md).
- These rules cover plans issued in New Jersey, and leave out Medicaid and Medicare Advantage (united-states/states/new-jersey/laws/statutes/17b-30/17B-30-55.3.md). Employers that pay claims themselves are mostly outside state insurance law because of a federal law, ERISA (united-states/laws/usc/29/ch18/1144.md).
- I found no New Jersey bill that covers AI in health insurance denials. That search may have missed one, so it's unverified.
- How often New Jersey insurers use AI to deny care is unverified. Change 3 would show it.

## Who gains and who pays

**Gains:** patients with serious or unusual conditions, who fit a computer's pattern worst; their families; and the doctors' offices that spend hours on appeals.

**Pays:** insurers pay for more physician time, records and reports. Some of that will reach premiums, which employers and members pay. If more borderline care is approved, that costs money too.

**Loses:** people who pay premiums and rarely use care could pay slightly more. Some decisions could take longer, though the deadlines already in the law still apply.

## Strongest argument against

Denials exist for a reason. Some care that gets ordered is unnecessary, risky or overpriced, and reviewing it holds down premiums. Forcing a doctor to read every file before every no, including obvious ones like a duplicate request or a missing test, spends scarce physician time where it adds little. Insurers may respond by asking for more paperwork or by raising premiums.

A consistent, tested tool may also be fairer than a tired reviewer. The rule could push insurers to hide or avoid useful software, or doctors to click through files to log the minutes. And because the state can't reach employers that pay their own claims, many workers would see no change, while the cost falls on small businesses and people who buy their own coverage. A federal rule would be fairer, if Congress would pass one.

## Sources

1. https://www.propublica.org/article/cigna-pxdx-medical-health-insurance-rejection-claims (ProPublica, 2023)
2. https://www.ama-assn.org/press-center/ama-press-releases/physicians-concerned-ai-increases-prior-authorization-denials (American Medical Association, 2025)
3. https://sidley.com/en/-/media/resource-pages/ai-monitor/laws-and-regulations/california-sb-1120-health-care-coverage--utilization-review.pdf?la=en (text of California SB 1120)
