---
title: "A person, not an AI, must decide before New Jersey cuts off someone's benefits"
place: us-nj
kind: new-law
topic: government
author: zswetz
date: 2026-12-31
status: Proposed
---

## The pitch

If a computer flags your unemployment, food or health benefits, a person should look at your case before the money stops, and the letter should tell you a computer was involved. New Jersey has guidance on this for state workers, but no law that a resident can rely on. Michigan shows the risk: its automated system flagged tens of thousands of unemployment cases as fraud, and a state review of some of them found it was wrong 93% of the time. This law keeps the useful part, letting software spot problems, and lets agencies freeze a suspicious payment for up to 10 business days. It just makes a person decide.

## The problem

Agencies use software to sort claims and look for fraud, and AI makes that cheaper. The danger is a wrong flag that becomes a final decision with nobody looking.

Between late 2013 and mid-2015, Michigan's automated system flagged 53,633 unemployment fraud cases. A state review of part of them found it was wrong 93% of the time. By 2016 Michigan had repaid $5.4 million, and it had stopped using the system to issue fraud findings.

New Jersey's safeguard today is a state technology circular, 25-OIT-001. It requires "decisional" generative AI to be cleared by the Chief Technology Officer and registered. That is a good start, with three gaps. It calls itself "an interim resource for employees." It covers only generative AI, so a scoring system like Michigan's may fall outside it. And it gives the resident no right to a human decision or to an explanation. The closest statute I found, N.J.S.A. 52:18A-230, asks the state to study where AI could be used.

Two pending bills, S4075 and A4981, include similar rights inside a much larger bill about workplace monitoring. An Assembly committee heard A4981 in November and didn't vote. The benefits part can stand by itself.

## Changes

### Change 1: Human decision, plain notice and a public list

Section: us-nj/statutes
Action: new-section
Placement: after N.J.S.A. 52:14B-9.1

Edit:
```diff
+ 52:14B-9.2. Human decision and notice when an automated system is used in a public benefit
+ case.
+ a. As used in this section:
+ "Adverse benefit decision" means a decision by a public agency to deny, reduce, suspend, or
+ end an individual's public benefit, to demand repayment of a public benefit, or to find that
+ an individual committed fraud in connection with a public benefit.
+ "Automated system" means an artificial intelligence system, a machine learning model, or any
+ other computer process that scores, flags, or makes a recommendation or decision about an
+ individual. The term does not include a process that only calculates an amount from facts
+ that the individual reported or that an employee has verified, or that only stores,
+ translates, or formats information.
+ "Public agency" means a State agency, and a county or municipal agency that administers a
+ public benefit.
+ "Public benefit" means cash, food, medical, child care, energy, or housing assistance based
+ on need; unemployment compensation; and temporary disability or family leave insurance
+ benefits paid by the State.
+ b. A public agency shall not make an adverse benefit decision that relies in whole or in
+ part on the output of an automated system unless an employee with authority to reach a
+ different result has reviewed the individual's case and made the decision. The case record
+ shall identify that employee.
+ c. In addition to any other notice required by law, the notice of an adverse benefit
+ decision that relies in whole or in part on the output of an automated system shall state in
+ plain language:
+ (1) that an automated system was used, and for what purpose;
+ (2) the main facts about the individual that led to the decision, and where the agency got
+ them; and
+ (3) how to correct a fact, how to appeal, and how to speak with an employee about the case.
+ d. A public agency may hold a payment for not more than 10 business days on the basis of an
+ automated system's output alone, if the output indicates that a claim was filed in another
+ person's name or that a payment was redirected without the individual's permission. The
+ agency shall notify the individual of the hold within two business days, using contact
+ information that was on file before the suspected activity. Before the hold ends, an
+ employee shall release the payment or make a decision under subsection b. of this section.
+ e. Not later than January 31 of each year, each public agency shall publish on its website a
+ list of the automated systems it used in the prior year in making adverse benefit decisions,
+ with the purpose and vendor of each system, the number of adverse benefit decisions in which
+ it was used, and the number of those decisions reversed on appeal. The agency may withhold
+ details that would help a person defeat fraud detection.
+ f. This section does not limit any other right of an individual, and does not require an
+ action that would conflict with federal law or cause the loss of federal funds.
+ g. This section takes effect on the first day of the seventh month after enactment.
```

After:
~~~
52:14B-9.2. Human decision and notice when an automated system is used in a public benefit case.

a. As used in this section:

"Adverse benefit decision" means a decision by a public agency to deny, reduce, suspend, or end an individual's public benefit, to demand repayment of a public benefit, or to find that an individual committed fraud in connection with a public benefit.

"Automated system" means an artificial intelligence system, a machine learning model, or any other computer process that scores, flags, or makes a recommendation or decision about an individual. The term does not include a process that only calculates an amount from facts that the individual reported or that an employee has verified, or that only stores, translates, or formats information.

"Public agency" means a State agency, and a county or municipal agency that administers a public benefit.

"Public benefit" means cash, food, medical, child care, energy, or housing assistance based on need; unemployment compensation; and temporary disability or family leave insurance benefits paid by the State.

b. A public agency shall not make an adverse benefit decision that relies in whole or in part on the output of an automated system unless an employee with authority to reach a different result has reviewed the individual's case and made the decision. The case record shall identify that employee.

c. In addition to any other notice required by law, the notice of an adverse benefit decision that relies in whole or in part on the output of an automated system shall state in plain language:
(1) that an automated system was used, and for what purpose;
(2) the main facts about the individual that led to the decision, and where the agency got them; and
(3) how to correct a fact, how to appeal, and how to speak with an employee about the case.

d. A public agency may hold a payment for not more than 10 business days on the basis of an automated system's output alone, if the output indicates that a claim was filed in another person's name or that a payment was redirected without the individual's permission. The agency shall notify the individual of the hold within two business days, using contact information that was on file before the suspected activity. Before the hold ends, an employee shall release the payment or make a decision under subsection b. of this section.

e. Not later than January 31 of each year, each public agency shall publish on its website a list of the automated systems it used in the prior year in making adverse benefit decisions, with the purpose and vendor of each system, the number of adverse benefit decisions in which it was used, and the number of those decisions reversed on appeal. The agency may withhold details that would help a person defeat fraud detection.

f. This section does not limit any other right of an individual, and does not require an action that would conflict with federal law or cause the loss of federal funds.

g. This section takes effect on the first day of the seventh month after enactment.
~~~

Why: I found no current New Jersey statute that requires a human decision in these cases. Subsection b. borrows from S4075 (source 3). The definition reaches scoring systems like Michigan's (source 1).

## Key claims

- Michigan's system flagged 53,633 fraud cases from late 2013 to mid-2015, and a review of some of them found a 93% error rate (source 1).
- Circular 25-OIT-001 covers generative AI, calls itself "an interim resource for employees," and requires clearance and registration of "decisional" systems (source 2).
- The closest New Jersey statute I found on state agencies' own use of AI directs an annual study of feasibility (united-states/states/new-jersey/laws/statutes/52-18a/52-18A-230.md). That comes from a search of section titles, so a rule inside another section could have been missed.
- S4075 and A4981 would cover public benefits along with workplace AI and are still pending (sources 3 and 4).
- New Jersey's labor department handles more than 500,000 unemployment claims a year. It took its benefit systems offline on December 2, 2026, after an attack that involved fraudulent claims (source 5).
- As of December 18, 2026, no federal statute overrides state AI laws (source 7). The December 2025 executive order on them leaves "State government procurement and use of AI" out of the preemption it asks Congress for (source 6).
- Whether New Jersey uses an automated system to deny benefits today is unverified. The public list in subsection e. would answer that.

## Who gains and who pays

**Gains:** people who rely on unemployment, food, health or family leave benefits, mainly those wrongly flagged. Honest agencies gain trust, and the state lowers its risk of a Michigan-style repayment.

**Pays:** taxpayers. Agencies need staff time to review flagged cases, to change notice letters and to publish the list. I found no estimate, so the cost is unverified. It grows with the number of flags, which also gives agencies a reason to use accurate tools.

**Loses:** some fraud will be caught a little later, because a person has to confirm it. The 10-day hold is there to limit that.

## Strongest argument against

Fraud now moves at machine speed. This month New Jersey had to shut down its benefit systems during an AI-driven attack. Requiring an employee for each denial could bury a department that handles half a million claims a year. Honest people would wait longer for their money, and stolen payments could go out when the 10-day hold expires. "Human review" can also be hollow: a tired worker who clicks "agree" 200 times a day adds delay and no judgment.

Much of this protection may also exist already. Federal rules require notices and hearings in many of these programs, and New Jersey law has a "deputy" examine unemployment claims.

The reply is that the rule applies only when a computer's output is part of a decision against someone, and that published reversal numbers would expose rubber-stamping. If staffing can't keep up, the hold should be lengthened before the human decision is dropped.

## Sources

1. https://www.michiganpublic.org/post/state-review-93-state-unemployment-fraud-findings-were-wrong
2. https://www.nj.gov/it/docs/ps/25-OIT-001-State-of-New-Jersey-Guidance-on-Responsible-Use-of-Generative-AI.pdf
3. https://pub.njleg.gov/Bills/2026/S4500/4075_I1.HTM (Senate bill 4075)
4. https://jerseyvindicator.org/2026/11/20/nj-lawmakers-weigh-new-limits-on-ai-use-in-business-decisions/ (hearing on A4981)
5. https://patch.com/new-jersey/montclair/ai-attack-disrupts-nj-state-benefit-services-ap
6. https://www.govinfo.gov/content/pkg/DCPD-202501186/html/DCPD-202501186.htm (Executive Order 14365, section 8)
7. https://globaloilshock.com/en/ai-security/ai-regulation-us/ (summary of federal AI law as of December 18, 2026)
