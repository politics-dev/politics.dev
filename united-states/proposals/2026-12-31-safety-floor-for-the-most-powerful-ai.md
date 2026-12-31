---
title: "Set a national safety floor for the most powerful AI systems"
place: us
kind: new-law
topic: public-safety
author: zswetz
date: 2026-12-31
status: Proposed
---

## The pitch

A new drug, a passenger jet and a toaster all face safety rules before people rely on them. The most powerful AI systems face no federal safety law of their own. This change sets a short list of duties for the few companies that build them: publish a safety plan and follow it, let independent experts test the systems, report serious incidents within 72 hours, and don't punish workers who speak up. It would be a floor, so a state could still protect its people more. Small companies, researchers and people who only use AI wouldn't be covered. It doesn't ban any system or require a license.

## The problem

Chapter 119 of Title 15 sets up federal AI research, institutes and advisory committees. It has no safety duty for the companies that build the largest systems, and I found none elsewhere in federal law.

The 2026 International AI Safety Report says these systems can help produce laboratory instructions and troubleshoot experiments, and that criminals already use them to find software weaknesses. It also says there's "substantial uncertainty" about how much real-world risk this adds, and that systems aren't yet carrying out cyberattacks fully on their own (source 1). That's the case for testing and reporting now. Right now, companies mostly decide for themselves what to tell the public.

States have moved first. California requires the largest developers to publish safety plans and report serious incidents, and protects certain workers who report dangers (source 2). New York and Illinois have their own laws. A major House bill, the FRONTIER Act (H.R. 9925), would require audits and reporting, but it would also stop states from adding rules of their own in those areas, and its official summary doesn't mention whistleblowers (source 3).

This proposal keeps the bill's strongest ideas, adds protection for workers, and leaves states free to do more.

## Changes

### Change 1: Safety duties for the largest AI developers

Section: us/usc/15
Action: new-section
Placement: at the end of chapter 119, after 15 U.S.C. § 9462

Edit:
```diff
+ § 9471. Safety of the most powerful artificial intelligence systems
+ (a) Definitions.—In this section:
+ (1) Covered model.—The term "covered model" means an artificial intelligence model trained
+ using more than 10^26 computing operations, including operations used for later substantial
+ modification. The Secretary may, by rule and not more than once a year, adjust this
+ threshold so that it continues to cover only the most capable models.
+ (2) Covered developer.—The term "covered developer" means a person that trains a covered
+ model and that, together with its affiliates, had gross revenue of more than $500,000,000 in
+ the prior calendar year.
+ (3) Catastrophic risk.—The term "catastrophic risk" means a foreseeable and material risk
+ that a covered model will contribute to the death of, or serious injury to, 50 or more
+ people, or to more than $1,000,000,000 in damage, from a single incident, by—
+ (A) giving expert-level help in making or using a chemical, biological, radiological, or
+ nuclear weapon;
+ (B) carrying out or materially assisting a cyberattack on critical infrastructure; or
+ (C) acting outside the control of its developer or user.
+ (4) Safety incident.—The term "safety incident" means the theft of, or unauthorized access
+ to, the weights of a covered model; the loss of control of a covered model; the discovery
+ that a covered model has evaded a safety test or safeguard in a way that materially
+ increases catastrophic risk; or a death or serious injury resulting from a catastrophic
+ risk.
+ (5) Secretary.—The term "Secretary" means the Secretary of Commerce, acting through the
+ Director of the National Institute of Standards and Technology.
+ (b) Safety plan.—A covered developer shall publish, follow, and at least once a year update
+ a plan that states how it tests its covered models for catastrophic risk, what results would
+ cause it to delay or limit release, how it protects model weights from theft, and which
+ senior officer is responsible. Before releasing a covered model, including for extensive use
+ inside the company, the developer shall publish a summary of the test results.
+ (c) Independent testing.—At least once a year, and before the first release of a covered
+ model that is substantially more capable than the developer's earlier models, a covered
+ developer shall have an independent evaluator test the model for catastrophic risk and
+ assess whether the developer has followed its plan. The evaluator shall have no financial
+ interest in the developer other than a fee that does not depend on the result. The Secretary
+ shall set standards for evaluators. The developer shall send the full report to the
+ Secretary and publish a summary.
+ (d) Incident reports.—A covered developer shall report a safety incident to the Secretary
+ within 72 hours after it has reason to believe that the incident occurred, and within 24
+ hours if there is an imminent danger of death or serious injury. The Secretary shall publish
+ a summary of reported incidents each year.
+ (e) Protection for workers.—
+ (1) No covered developer, or contractor of a covered developer, may fire, demote, threaten,
+ or otherwise punish a worker for reporting, in good faith, a catastrophic risk or a
+ violation of this section to the developer, a Federal or State agency, or Congress. An
+ agreement that would prevent such a report is void to that extent.
+ (2) A worker who is punished in violation of paragraph (1) may file a complaint with the
+ Secretary of Labor within 180 days. If the Secretary of Labor has not issued a final
+ decision within 180 days after the complaint, the worker may bring an action in a district
+ court of the United States. Relief shall include reinstatement, double back pay, and
+ reasonable attorney's fees.
+ (f) Confidential information.—A developer may withhold from a public document information
+ that is a trade secret, or that would create a security risk, if it describes what was
+ withheld and why and gives the information to the Secretary. The Secretary shall protect
+ that information from public disclosure.
+ (g) Enforcement.—The Attorney General may bring a civil action against a covered developer
+ that violates this section. The court may order compliance and a civil penalty of not more
+ than $1,000,000 for each violation, or $10,000,000 for a knowing violation that materially
+ increases a catastrophic risk.
+ (h) State law.—This section sets minimum requirements. It does not preempt a State or local
+ law that gives greater protection, and does not limit any other right or remedy. A report
+ that meets this section satisfies a State requirement to report the same incident if the
+ State agrees to accept it.
+ (i) Limits.—This section does not require a license or approval to develop or release a
+ model, does not apply to a person only because that person uses or modifies a model
+ developed by another, and does not regulate the views that a model expresses.
+ (j) Effective date.—This section takes effect one year after the date of enactment, except
+ that subsection (e) takes effect on the date of enactment.
```

After:
~~~
§ 9471. Safety of the most powerful artificial intelligence systems

(a) Definitions.—In this section:

(1) Covered model.—The term "covered model" means an artificial intelligence model trained using more than 10^26 computing operations, including operations used for later substantial modification. The Secretary may, by rule and not more than once a year, adjust this threshold so that it continues to cover only the most capable models.

(2) Covered developer.—The term "covered developer" means a person that trains a covered model and that, together with its affiliates, had gross revenue of more than $500,000,000 in the prior calendar year.

(3) Catastrophic risk.—The term "catastrophic risk" means a foreseeable and material risk that a covered model will contribute to the death of, or serious injury to, 50 or more people, or to more than $1,000,000,000 in damage, from a single incident, by—

(A) giving expert-level help in making or using a chemical, biological, radiological, or nuclear weapon;

(B) carrying out or materially assisting a cyberattack on critical infrastructure; or

(C) acting outside the control of its developer or user.

(4) Safety incident.—The term "safety incident" means the theft of, or unauthorized access to, the weights of a covered model; the loss of control of a covered model; the discovery that a covered model has evaded a safety test or safeguard in a way that materially increases catastrophic risk; or a death or serious injury resulting from a catastrophic risk.

(5) Secretary.—The term "Secretary" means the Secretary of Commerce, acting through the Director of the National Institute of Standards and Technology.

(b) Safety plan.—A covered developer shall publish, follow, and at least once a year update a plan that states how it tests its covered models for catastrophic risk, what results would cause it to delay or limit release, how it protects model weights from theft, and which senior officer is responsible. Before releasing a covered model, including for extensive use inside the company, the developer shall publish a summary of the test results.

(c) Independent testing.—At least once a year, and before the first release of a covered model that is substantially more capable than the developer's earlier models, a covered developer shall have an independent evaluator test the model for catastrophic risk and assess whether the developer has followed its plan. The evaluator shall have no financial interest in the developer other than a fee that does not depend on the result. The Secretary shall set standards for evaluators. The developer shall send the full report to the Secretary and publish a summary.

(d) Incident reports.—A covered developer shall report a safety incident to the Secretary within 72 hours after it has reason to believe that the incident occurred, and within 24 hours if there is an imminent danger of death or serious injury. The Secretary shall publish a summary of reported incidents each year.

(e) Protection for workers.—

(1) No covered developer, or contractor of a covered developer, may fire, demote, threaten, or otherwise punish a worker for reporting, in good faith, a catastrophic risk or a violation of this section to the developer, a Federal or State agency, or Congress. An agreement that would prevent such a report is void to that extent.

(2) A worker who is punished in violation of paragraph (1) may file a complaint with the Secretary of Labor within 180 days. If the Secretary of Labor has not issued a final decision within 180 days after the complaint, the worker may bring an action in a district court of the United States. Relief shall include reinstatement, double back pay, and reasonable attorney's fees.

(f) Confidential information.—A developer may withhold from a public document information that is a trade secret, or that would create a security risk, if it describes what was withheld and why and gives the information to the Secretary. The Secretary shall protect that information from public disclosure.

(g) Enforcement.—The Attorney General may bring a civil action against a covered developer that violates this section. The court may order compliance and a civil penalty of not more than $1,000,000 for each violation, or $10,000,000 for a knowing violation that materially increases a catastrophic risk.

(h) State law.—This section sets minimum requirements. It does not preempt a State or local law that gives greater protection, and does not limit any other right or remedy. A report that meets this section satisfies a State requirement to report the same incident if the State agrees to accept it.

(i) Limits.—This section does not require a license or approval to develop or release a model, does not apply to a person only because that person uses or modifies a model developed by another, and does not regulate the views that a model expresses.

(j) Effective date.—This section takes effect one year after the date of enactment, except that subsection (e) takes effect on the date of enactment.
~~~

Why: each duty is one that some state or pending bill already uses, set here as a national minimum. The thresholds match California's, so companies face a familiar test.

## Key claims

- Federal AI law in Title 15 covers research, coordination and advice (united-states/laws/usc/15/ch119/README.md) and defines "artificial intelligence" (united-states/laws/usc/15/ch119/9401.md).
- California's law uses the same computing and revenue thresholds, with penalties of up to $1 million per violation (source 2).
- The FRONTIER Act would bar new state duties on transparency, audits and incident reporting for these systems (source 3). It was introduced in July 2026 and dies when this Congress ends on January 3, 2027, unless it's enacted first.
- Which companies would be covered today is unverified. It's likely a handful.

## Who gains and who pays

**Gains:** the public, which gets facts instead of promises; workers who see a danger; state officials and emergency planners; and careful companies, which would no longer be undercut by careless ones.

**Pays:** covered companies pay for testing, reports and security. For companies that size the cost is likely small next to what they spend on training, but no estimate exists, so that's unverified. Taxpayers pay for staff at Commerce and Labor, and Congress would have to fund them.

**Loses:** some releases may come later. People who'd benefit from a new system, including patients and researchers, would wait longer for it.

## Strongest argument against

The danger is still uncertain, and the cost of being wrong runs both ways. Rules written now could lock in today's guesses, slow useful tools, and give an edge to rivals in countries that won't follow them. A safety plan and an annual audit can become paperwork that looks like safety. The largest companies can absorb that easily and may even welcome it, because it makes them look trusted and raises the bar for anyone catching up.

Leaving states free to go further is the hardest part to defend. An AI system is the same product in every state, and 50 rulebooks could mean the strictest one governs everyone. That worry is behind bills like the FRONTIER Act. The answer is that Congress hasn't passed any protection yet, and a national law that erased the states' rules could leave people with less than they have today. But a fair critic could want one strong national standard instead of a floor.

Computing power is also only a stand-in for how capable a system is, and a weaker one each year, which is why the Secretary can adjust it. And a reader should know that an AI assistant made by a company this law would probably cover helped draft it.

## Sources

1. https://www.insideprivacy.com/artificial-intelligence/international-ai-safety-report-2026-examines-ai-capabilities-risks-and-safeguards/ (Covington, summary of the International AI Safety Report 2026)
2. https://www.sidley.com/en/-/media/resource-pages/ai-monitor/laws-and-regulations/cal-sb53-artificial-intelligence-models--large-developers.pdf?la=en (text of California SB 53)
3. https://trahan.house.gov/uploadedfiles/26-07-21_-_frontier_act_section-by-section.pdf (Office of Rep. Trahan, FRONTIER Act section-by-section)

## Left alone

- Who pays when an AI system causes harm. That's a liability question for a separate proposal.
- AI used in hiring, lending, insurance and benefits. Those harms are real and different, and don't depend on how large the model is.
