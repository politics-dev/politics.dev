---
title: "Keep phone calls human: ban robocalls and AI callers"
place: us
kind: amend
topic: public-safety
author: zswetz
date: 2027-01-01
status: Proposed
---

## The pitch

When your phone rings, you should know a person is calling. This bans calls to homes and cell phones that use a recorded or AI voice. Burying consent in the fine print would no longer count. Two kinds stay legal: emergencies, and a notice you asked that one caller to send you, like a school closing or a prescription reminder. People who speak through a device because of a disability are fully protected, and so are AI systems that answer when you place the call. Phone companies that knowingly carry illegal robocalls could be sued too, because most illegal callers are hard to find and the company that lets them in isn't.

## The problem

Americans got over 4.2 billion robocalls in November 2026, about 141 million a day. YouMail, a call-blocking company, estimates that 43% were telemarketing or scams, 41% were notifications and 16% were payment reminders (source 1). Only 42% of registered phone companies say they have fully installed the technology that verifies callers (source 2).

The federal law, 47 U.S.C. § 227, already bans many calls with an "artificial or prerecorded voice," and the FCC said in 2024 that AI voices count (source 3). But the ban has wide gaps:

- **Consent.** A call is legal with "prior express consent." Giving a company your number can be enough for calls that aren't sales pitches, and consent to sales calls can sit in a web form.
- **Exemptions.** The FCC may exempt whole classes of calls. Its rules let charities, businesses and health companies place some recorded calls to home lines with no consent at all.
- **Phone companies.** The law reaches the caller, who is often overseas. It says little about the company that brings the call into the country.

AI makes this urgent. A recording can't hold a conversation. An AI voice can, and it can call a million people at once while sounding like a neighbor or a grandchild.

A narrower proposal already on this board defines AI voices as artificial and makes them say so. This one goes further and bans the calls.

## Changes

### Change 1: Say what an artificial voice is, and what a requested notice is

Section: us/usc/47/227
Action: insert-after

Edit:
```diff
@@ unchanged text left out @@
  person without that person’s prior express invitation or permission, in writing or
  otherwise.
+ (6) The term “artificial or prerecorded voice” includes a voice that is generated or altered
+ by artificial intelligence or other computer technology to sound like a human voice, whether
+ the words are fixed in advance or generated during the call. Such term does not include the
+ voice of an individual who is taking part live in the call and who—
+ (A) speaks through a speech-generating device, a relay service, or similar technology
+ because of a disability; or
+ (B) uses technology that only reduces noise or improves sound quality.
+ (7) The term “requested notice” means a call that the called party asked one named caller to
+ make, if—
+ (A) the called party made the request directly to that caller, separately from any other
+ agreement, after being told that the call would use an artificial or prerecorded voice;
+ (B) the request identifies the kind of notice wanted, and the call delivers only that kind
+ of notice;
+ (C) the caller did not make the request a condition of buying, receiving, or keeping any
+ good, service, or benefit; and
+ (D) the called party may end the request at any time by any reasonable means, including by
+ saying so during the call.
```

Before:
~~~
(5) The term “unsolicited advertisement” means any material advertising the commercial availability or quality of any property, goods, or services which is transmitted to any person without that person’s prior express invitation or permission, in writing or otherwise.
~~~

After:
~~~
(6) The term “artificial or prerecorded voice” includes a voice that is generated or altered by artificial intelligence or other computer technology to sound like a human voice, whether the words are fixed in advance or generated during the call. Such term does not include the voice of an individual who is taking part live in the call and who—

(A) speaks through a speech-generating device, a relay service, or similar technology because of a disability; or

(B) uses technology that only reduces noise or improves sound quality.

(7) The term “requested notice” means a call that the called party asked one named caller to make, if—

(A) the called party made the request directly to that caller, separately from any other agreement, after being told that the call would use an artificial or prerecorded voice;

(B) the request identifies the kind of notice wanted, and the call delivers only that kind of notice;

(C) the caller did not make the request a condition of buying, receiving, or keeping any good, service, or benefit; and

(D) the called party may end the request at any time by any reasonable means, including by saying so during the call.
~~~

Why: Paragraph (6) uses the same words as us/2026-12-31-ai-voices-in-robocalls, so the two fit together. If Congress passes that one first, only paragraph (7) is needed. Paragraph (7) turns on who asked whom, not on what the call is about. Courts have upheld exceptions of that kind (source 4) and struck down one based on the topic of the call (source 5).

### Change 2: Ban the calls to cell phones, hospitals and emergency lines

Section: us/usc/47/227
Action: replace

Edit:
```diff
- (A) to make any call (other than a call made
+ (A) to make any call using an artificial or prerecorded voice (other than a call made for
+ emergency purposes or a requested notice), or to make any call using any automatic telephone
+ dialing system (other than a call made
  for emergency purposes or made with the prior
- express consent of the called party) using any automatic telephone dialing system or an
- artificial or prerecorded voice—
+ express consent of the called party)—
```

Before:
~~~
(A) to make any call (other than a call made for emergency purposes or made with the prior express consent of the called party) using any automatic telephone dialing system or an artificial or prerecorded voice—
~~~

After:
~~~
(A) to make any call using an artificial or prerecorded voice (other than a call made for emergency purposes or a requested notice), or to make any call using any automatic telephone dialing system (other than a call made for emergency purposes or made with the prior express consent of the called party)—
~~~

Why: separates the voice ban from the older rule on autodialers. Autodialed calls by a live person keep today's consent rule.

### Change 3: Drop the exception the Supreme Court struck down

Section: us/usc/47/227
Action: replace

Edit:
```diff
  (iii) to any telephone number assigned to a paging service, cellular telephone service,
  specialized mobile radio service, or other radio common carrier service, or any service for
  which the called
- party is charged for the call, unless such call is made solely to collect a debt owed to or
- guaranteed by the United States;
+ party is charged for the call;
```

Before:
~~~
(iii) to any telephone number assigned to a paging service, cellular telephone service, specialized mobile radio service, or other radio common carrier service, or any service for which the called party is charged for the call, unless such call is made solely to collect a debt owed to or guaranteed by the United States;
~~~

After:
~~~
(iii) to any telephone number assigned to a paging service, cellular telephone service, specialized mobile radio service, or other radio common carrier service, or any service for which the called party is charged for the call;
~~~

Why: in *Barr v. AAPC* (2020), the Court held that the 2015 exception for government debt calls was unconstitutional and removed it. The words are still in the Code (source 5).

### Change 4: Ban the calls to home phones

Section: us/usc/47/227
Action: replace

Edit:
```diff
  (B) to initiate any telephone call to any residential telephone line
- using an artificial or prerecorded voice to deliver a message without the prior express
- consent of the called party, unless the call is initiated for emergency purposes, is made
- solely pursuant to the collection of a debt owed to or guaranteed by the United States, or
- is exempted by rule or order by the Commission under paragraph (2)(B);
+ using an artificial or prerecorded voice, unless the call is initiated for emergency
+ purposes or is a requested notice;
```

Before:
~~~
(B) to initiate any telephone call to any residential telephone line using an artificial or prerecorded voice to deliver a message without the prior express consent of the called party, unless the call is initiated for emergency purposes, is made solely pursuant to the collection of a debt owed to or guaranteed by the United States, or is exempted by rule or order by the Commission under paragraph (2)(B);
~~~

After:
~~~
(B) to initiate any telephone call to any residential telephone line using an artificial or prerecorded voice, unless the call is initiated for emergency purposes or is a requested notice;
~~~

Why: gives home lines the same protection as cell phones.

### Change 5: End the exemptions for home phones

Section: us/usc/47/227
Action: replace

Edit:
```diff
- (B) may, by rule or order, exempt from the requirements of paragraph (1)(B) of this
- subsection, subject to such conditions as the Commission may prescribe—
- (i) calls that are not made for a commercial purpose; and
- (ii) such classes or categories of calls made for commercial purposes as the Commission
- determines—
- (I) will not adversely affect the privacy rights that this section is intended to protect;
- and
- (II) do not include the transmission of any unsolicited advertisement;
+ (B) may not exempt any call from the requirements of paragraph (1)(B), and may, by rule,
+ describe the calls that are made for emergency purposes, including calls about a threat to
+ health or safety and the closing of a school;
```

Before:
~~~
(B) may, by rule or order, exempt from the requirements of paragraph (1)(B) of this subsection, subject to such conditions as the Commission may prescribe—

(i) calls that are not made for a commercial purpose; and

(ii) such classes or categories of calls made for commercial purposes as the Commission determines—

(I) will not adversely affect the privacy rights that this section is intended to protect; and

(II) do not include the transmission of any unsolicited advertisement;
~~~

After:
~~~
(B) may not exempt any call from the requirements of paragraph (1)(B), and may, by rule, describe the calls that are made for emergency purposes, including calls about a threat to health or safety and the closing of a school;
~~~

Why: the exemptions at 47 C.F.R. § 64.1200(a)(3) let businesses, charities and health companies make some recorded calls without asking. The FCC would keep the job of saying what an emergency is.

### Change 6: End the exemptions for cell phones

Section: us/usc/47/227
Action: replace

Edit:
```diff
  (C) may, by rule or order, exempt from the requirements of paragraph (1)(A)(iii) of this
  subsection calls to a telephone number assigned to
- a cellular telephone service that are not charged to the
+ a cellular telephone service that do not use an artificial or prerecorded voice and are not
+ charged to the
  called party, subject to such conditions as the Commission may prescribe as necessary in the
  interest of the privacy rights this section is intended to protect;
```

Before:
~~~
(C) may, by rule or order, exempt from the requirements of paragraph (1)(A)(iii) of this subsection calls to a telephone number assigned to a cellular telephone service that are not charged to the called party, subject to such conditions as the Commission may prescribe as necessary in the interest of the privacy rights this section is intended to protect;
~~~

After:
~~~
(C) may, by rule or order, exempt from the requirements of paragraph (1)(A)(iii) of this subsection calls to a telephone number assigned to a cellular telephone service that do not use an artificial or prerecorded voice and are not charged to the called party, subject to such conditions as the Commission may prescribe as necessary in the interest of the privacy rights this section is intended to protect;
~~~

Why: keeps the FCC's power over autodialed calls and texts and removes it for recorded and AI voices.

### Change 7: Hold phone companies responsible for calls they know are illegal

Section: us/usc/47/227
Action: insert-after

Edit:
```diff
  (F) Rule of construction.—Notwithstanding any law to the contrary, the Commission may not
  determine or impose a forfeiture penalty on a person under both subparagraphs (A) and (B)
  based on the same conduct.
+ (5) Liability of voice service providers.— (A) In general.—A provider of voice service that
+ originates a call, or that is the first provider in the United States to carry a call from
+ abroad, is liable under this subsection as if it had made the call if the call violates
+ subparagraph (A) or (B) of paragraph (1) by using an artificial or prerecorded voice and the
+ provider knew, or consciously avoided knowing, that the customer or provider that sent it
+ the call was sending calls in violation of this subsection.
+ (B) Notice.—A provider is presumed to have that knowledge if it keeps carrying calls from a
+ customer or provider more than 5 business days after the Commission, the attorney general of
+ a State, or the consortium that the Commission has registered to trace unlawful robocalls
+ gives it written notice of such violations, unless it shows that it took reasonable steps to
+ stop them.
+ (6) Effective date.—The prohibitions in paragraph (1) on a call using an artificial or
+ prerecorded voice without a request described in subsection (a)(7), and paragraph (5), apply
+ to calls made more than 1 year after the date of enactment of this paragraph.
```

Before:
~~~
(F) Rule of construction.—Notwithstanding any law to the contrary, the Commission may not determine or impose a forfeiture penalty on a person under both subparagraphs (A) and (B) based on the same conduct.
~~~

After:
~~~
(5) Liability of voice service providers.— (A) In general.—A provider of voice service that originates a call, or that is the first provider in the United States to carry a call from abroad, is liable under this subsection as if it had made the call if the call violates subparagraph (A) or (B) of paragraph (1) by using an artificial or prerecorded voice and the provider knew, or consciously avoided knowing, that the customer or provider that sent it the call was sending calls in violation of this subsection.

(B) Notice.—A provider is presumed to have that knowledge if it keeps carrying calls from a customer or provider more than 5 business days after the Commission, the attorney general of a State, or the consortium that the Commission has registered to trace unlawful robocalls gives it written notice of such violations, unless it shows that it took reasonable steps to stop them.

(6) Effective date.—The prohibitions in paragraph (1) on a call using an artificial or prerecorded voice without a request described in subsection (a)(7), and paragraph (5), apply to calls made more than 1 year after the date of enactment of this paragraph.
~~~

Why: the company that first carries a call in the United States can stop it. The "consciously avoided knowing" test comes from the FTC's telemarketing rule, 16 C.F.R. § 310.3(b). One year gives honest callers time to ask people what they want.

## Key claims

- November 2026 had over 4.2 billion robocalls, and the past 12 months about 48.9 billion, in a longer downward trend (source 1).
- 42% of 11,467 registered phone companies report full use of caller verification (source 2).
- The FCC ruled in 2024 that the law covers AI voices (source 3).
- The FCC may now exempt classes of calls (united-states/laws/usc/47/ch5/227.md), and its rules allow some recorded calls to home lines with no consent (united-states/laws/cfr/47/part-64/64.1200.md).
- The Seventh Circuit upheld Indiana's robocall ban in 2017 because its exceptions "collectively concern who may be called, not what may be said" (source 4).
- In 2020 the Supreme Court struck an exception based on content and left the 1991 robocall limits in place (source 5).
- Today's law covers calls placed to you, and so does this ban (united-states/laws/usc/47/ch5/227.md). An AI system that answers a call you make isn't covered.
- People can already sue for $500 or more per illegal call, and states may set stricter rules inside their borders (united-states/laws/usc/47/ch5/227.md).

## Who gains and who pays

**Gains:** everyone with a phone. Scam calls would be easier to spot, because any recorded or AI voice you didn't ask for would be illegal, whatever it says. Small businesses whose calls now go unanswered may reach people again (unverified).

**Pays:** companies that send notifications and payment reminders by recorded call, 57% of robocalls by YouMail's count. They'd have to ask each customer, switch to texts, email or an app, or hire people. Pharmacies, utilities, schools and banks would feel it most, and customers may pay part of the cost. Phone companies would spend more on checking who sends them traffic.

**Loses:** companies that sell AI calling services, and campaigns and charities that use recorded calls. They could still call with real people. The maker of an AI assistant that helped draft this could lose business too.

## Strongest argument against

Most recorded calls people get aren't scams. A missed reminder can mean a missed dose, a shutoff or a skipped court date, and the people most likely to rely on a phone call are older or don't use apps. Requiring a separate request will shrink the number who get them. The worst callers, criminals overseas, already break the law and will keep calling.

The free speech risk is real. Courts have upheld robocall limits that let people consent. This one would make ordinary consent not enough, and a political group could argue that it goes too far. Lawyers would also have new reasons to sue, including over honest mistakes.

And some AI calls help, such as a daily check-in with someone who lives alone. This allows them only when the person asks for them.

The reply is that asking is easy for a caller people want to hear from, and that phone companies, unlike overseas scammers, can be reached by a US court. If Congress finds the ban too broad, the disclosure rule in the narrower proposal is the fallback.

## Sources

1. https://www.webull.com/news/16058382231700480 (YouMail Robocall Index, November 2026, company release)
2. https://pirg.org/edfund/resources/ringing-in-our-fears-2026/ (PIRG Education Fund, *Ringing in Our Fears 2026*)
3. https://docs.fcc.gov/public/attachments/FCC-24-17A1.pdf (FCC declaratory ruling, February 2024)
4. https://cases.justia.com/federal/appellate-courts/ca7/16-2059/16-2059-2017-01-03.pdf (*Patriotic Veterans v. Indiana*, 7th Cir. 2017)
5. https://www.law.cornell.edu/supremecourt/text/19-631 (*Barr v. American Association of Political Consultants*, 2020)

## Left alone

- Text messages. They don't use a voice, and other rules cover them.
- Recorded and AI calls to business lines. The law's core ban covers homes, cell phones and emergency lines, and this keeps that reach.
- AI systems that answer the phone. A separate proposal for New Jersey gives callers a right to reach a person.
- The definition of an autodialer, which the Supreme Court narrowed in 2021 (unverified here). The ban turns on the voice, not the dialing equipment.
