---
title: "The government can't buy the personal data it would need a warrant to get"
place: us
kind: amend
topic: civil-rights
author: zswetz
date: 2027-01-01
status: Proposed
---

## The pitch

If police want your phone's location from your phone company, they need a warrant. But many apps sell location data to brokers, and the government can just buy it from them. This closes that gap. No federal, state or local agency could buy or trade for your location, messages, browsing history or account records if it would need a court's approval to demand them. Data bought that way couldn't be used in court, and agencies would delete what they've already bought. Emergencies, public records and data you choose to hand over stay allowed.

## The problem

In 2018 the Supreme Court held that police generally need a warrant for a week of a person's cell phone location records (*Carpenter v. United States*). In June 2026, in *Chatrie v. United States*, it held that getting a person's stored phone location history is a search too (source 1). Neither case is about data that the government buys.

Federal law has the same hole. A phone or email company may not give customer records to "any governmental entity" without a court order or an exception. But it may give them "to any person other than a governmental entity" (18 U.S.C. 2702(c)(6)), and the law doesn't stop that person from selling them on to the police. Apps and data brokers mostly aren't covered at all.

Agencies use the gap. In September 2023, the Homeland Security inspector general found that Customs and Border Protection, ICE and the Secret Service had used bought phone location data without the privacy reviews the law requires. At CBP, an employee had used it to track coworkers (source 2). In March 2026 the FBI's director told the Senate that the FBI buys commercially available information that can be used to track people (source 3).

The House passed a fix, H.R. 4639, by 219 to 199 in April 2024. The Senate never voted on it (source 4). Montana has already done it at the state level, in Mont. Code 46-5-603.

## Changes

### Change 1: No buying around the warrant

Section: us/usc/18/2702
Action: insert-after
Placement: at the end of section 2702, after subsection (d)

Edit:
```diff
  (3) the number of accounts from which the Department of Justice has received voluntary
  disclosures under subsection (c)(4).
+ (e) Ban on Buying Protected Personal Data.—
+ (1) Definitions.—In this subsection:
+ (A) Protected personal data.—The term "protected personal data" means any of the following
+ that is linked or can reasonably be linked to a person in the United States or a United
+ States person, or to that person's device:
+ (i) the location of a device or person, other than a location seen by an officer or a camera
+ in public;
+ (ii) the contents of a communication;
+ (iii) a history of browsing, searches, or use of applications; and
+ (iv) a record or other information described in section 2703(c) pertaining to a subscriber
+ or customer, whoever holds it.
+ (B) Obtain in exchange for value.—The term "obtain in exchange for value" means to get data
+ by paying money or giving anything else of value, including access to other data, a service,
+ or a contract, whether directly or through a contractor or another person.
+ (2) Ban.—A governmental entity may not obtain protected personal data in exchange for value,
+ and may not get it from another governmental entity that obtained it that way, unless it
+ first has the warrant, court order, or other process that the law would require to compel a
+ provider described in subsection (a) to disclose the same kind of data. For the purpose of
+ this paragraph, the location of a device or person requires a warrant, or, for foreign
+ intelligence, an order under the Foreign Intelligence Surveillance Act of 1978 (50 U.S.C.
+ 1801 et seq.).
+ (3) Exceptions.—Paragraph (2) does not apply to—
+ (A) information that is lawfully available to the public at no charge, a public record, or a
+ news report;
+ (B) data that a person gives to, or agrees in writing to share with, the governmental
+ entity;
+ (C) data about the governmental entity's own devices, accounts, or employees acting in their
+ jobs;
+ (D) data that cannot reasonably be linked to a person, household, or device, if the
+ governmental entity does not try to link it; or
+ (E) an emergency involving danger of death or serious physical injury, if the governmental
+ entity applies for the required process within 48 hours and destroys the data if the
+ application is denied.
+ (4) Exclusion.—Data obtained in violation of this subsection, and evidence that comes from
+ it, may not be received in evidence in any trial, hearing, or other proceeding before a
+ court, grand jury, agency, or legislative committee of the United States, a State, or a
+ political subdivision.
+ (5) Data already bought.—Within 1 year after the date of the enactment of this subsection,
+ each governmental entity shall delete protected personal data that it obtained in exchange
+ for value without the process that paragraph (2) requires, except data that a court orders
+ it to keep for a pending case.
+ (6) Yearly report.—Each Federal agency shall publish each year the contracts under which it
+ obtained personal data in exchange for value, the kind of data, and the legal process used.
```

Before:
~~~
(3) the number of accounts from which the Department of Justice has received voluntary disclosures under subsection (c)(4).
~~~

After:
~~~
(e) Ban on Buying Protected Personal Data.—

(1) Definitions.—In this subsection:

(A) Protected personal data.—The term "protected personal data" means any of the following that is linked or can reasonably be linked to a person in the United States or a United States person, or to that person's device:

(i) the location of a device or person, other than a location seen by an officer or a camera in public;

(ii) the contents of a communication;

(iii) a history of browsing, searches, or use of applications; and

(iv) a record or other information described in section 2703(c) pertaining to a subscriber or customer, whoever holds it.

(B) Obtain in exchange for value.—The term "obtain in exchange for value" means to get data by paying money or giving anything else of value, including access to other data, a service, or a contract, whether directly or through a contractor or another person.

(2) Ban.—A governmental entity may not obtain protected personal data in exchange for value, and may not get it from another governmental entity that obtained it that way, unless it first has the warrant, court order, or other process that the law would require to compel a provider described in subsection (a) to disclose the same kind of data. For the purpose of this paragraph, the location of a device or person requires a warrant, or, for foreign intelligence, an order under the Foreign Intelligence Surveillance Act of 1978 (50 U.S.C. 1801 et seq.).

(3) Exceptions.—Paragraph (2) does not apply to—

(A) information that is lawfully available to the public at no charge, a public record, or a news report;

(B) data that a person gives to, or agrees in writing to share with, the governmental entity;

(C) data about the governmental entity's own devices, accounts, or employees acting in their jobs;

(D) data that cannot reasonably be linked to a person, household, or device, if the governmental entity does not try to link it; or

(E) an emergency involving danger of death or serious physical injury, if the governmental entity applies for the required process within 48 hours and destroys the data if the application is denied.

(4) Exclusion.—Data obtained in violation of this subsection, and evidence that comes from it, may not be received in evidence in any trial, hearing, or other proceeding before a court, grand jury, agency, or legislative committee of the United States, a State, or a political subdivision.

(5) Data already bought.—Within 1 year after the date of the enactment of this subsection, each governmental entity shall delete protected personal data that it obtained in exchange for value without the process that paragraph (2) requires, except data that a court orders it to keep for a pending case.

(6) Yearly report.—Each Federal agency shall publish each year the contracts under which it obtained personal data in exchange for value, the kind of data, and the legal process used.
~~~

Why: follows H.R. 4639, which the House passed in 2024 (source 4), with a deadline to delete old data and a limit on agencies swapping data. It sits in the Stored Communications Act, so people can use that law's existing lawsuits and discipline rules, 18 U.S.C. 2707 and 2712.

## Key claims

- The Supreme Court held in June 2026 that getting stored phone location history is a search. It didn't decide whether buying data is one (source 1).
- A provider may not give customer records to a governmental entity without an exception, but may give them to others (united-states/laws/usc/18/ch121/2702.md).
- The Homeland Security inspector general found three agencies used bought location data without the required privacy reviews, in report OIG-23-61 (source 2).
- The FBI's director confirmed the FBI's purchases in March 2026 (source 3).
- H.R. 4639 passed the House 219 to 199 on April 17, 2024 (source 4).
- Montana's law already limits such purchases (united-states/states/montana/laws/statutes/46/46-5.md).
- How many agencies buy this data, and how much they spend, is unverified. No public count that I found covers state and local police.

## Who gains and who pays

**Gains:** anyone with a phone. People who are near a protest, a clinic, a church or a border by chance would no longer be in a government file because an app sold their location.

**Pays:** law enforcement and intelligence agencies, which would need court orders and the time to get them. Some leads would be lost. Courts would see more warrant requests. Agencies would have to find and delete old data. I found no official cost estimate for this version.

**Loses:** data brokers and the companies that sell tracking tools to agencies. Local police departments with few investigators may feel it most.

## Strongest argument against

Bought data helps solve crimes. Police may use it to find who was near a kidnapping or a hit-and-run when they have no suspect, and a warrant often needs a suspect first. Opponents such as the Software & Information Industry Association say that bills like this cut agencies off from tools that anyone else can buy, including foreign governments, and that they'd hurt investigations of missing children, trafficking and fraud (source 5).

It's an odd result, too. A marketer, a hedge fund or a stalker could still buy your location, and only the police couldn't. The better target may be the sale itself. And throwing out evidence could free someone who is clearly guilty over a purchase that the officer thought was legal.

The reply is that only the government can arrest you, so it has always had to follow stricter rules than a marketer does. An emergency exception covers the kidnapping. And nothing here stops an agency from using the data after a judge agrees.

## Sources

1. https://www.law.cornell.edu/supremecourt/text/25-112 (Chatrie v. United States, June 29, 2026)
2. https://media.reclaimthenet.org/docs/oig-23-61-sep23.pdf (copy of DHS inspector general report OIG-23-61, September 28, 2023)
3. https://techcrunch.com/2026/03/18/fbi-is-buying-location-data-to-track-us-citizens-kash-patel-wyden/ (FBI director's Senate testimony)
4. https://www.congress.gov/118/bills/hr4639/BILLS-118hr4639eh.pdf (H.R. 4639 as passed by the House)
5. https://www.siia.net/debunking-the-data-broker-loophole/ (Software & Information Industry Association, against)

## Left alone

- Private sales of location data. A broad privacy law should handle that, and it's a much bigger fight.
- Cameras and license plate readers in public, which raise different questions.
- Section 702 surveillance, which is a separate debate.
- Credit reports, which have their own law, the Fair Credit Reporting Act.
