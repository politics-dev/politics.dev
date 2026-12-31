---
title: "Write it into law: an AI voice on a robocall is an artificial voice, and must say so"
place: us
kind: amend
topic: public-safety
author: zswetz
date: 2026-12-31
status: Proposed
---

## The pitch

Federal law has banned most robocalls that use an "artificial or prerecorded voice" without your consent since 1991. In 2024 the FCC said that covers voices made by AI. But in 2025 the Supreme Court ruled that trial courts don't have to follow the FCC's reading of this law. So whether a cloned voice counts now depends on the judge, or on the next FCC. Two sentences from Congress would settle it: an AI voice is an artificial voice, and an AI robocall has to say at the start that you're not hearing a live person. People who speak through a device because of a disability are protected.

## The problem

The Telephone Consumer Protection Act, 47 U.S.C. § 227, limits calls that use an "artificial or prerecorded voice," and lets people who get illegal calls sue. The law was written in 1991 and never defines those words.

In February 2024 the FCC ruled that the phrase covers "current AI technologies that generate human voices." That ruling is still in place. Then, in *McLaughlin Chiropractic v. McKesson* (June 2025), the Supreme Court held that the law on reviewing agency orders "does not bind district courts in civil enforcement proceedings to an agency's interpretation of a statute." Judges owe the FCC respect, but decide for themselves.

That leaves room for a caller to argue that a voice that talks back and makes up its own words is neither "prerecorded" nor "artificial" in the 1991 sense. One legal review at the end of 2026 found no appeals court decision on the point. It also said the plain words support the FCC, and I agree. But a rule that protects every phone in the country shouldn't rest on winning that argument again in each court.

Bills in Congress come close without fixing this. The QUIET Act (H.R. 1027) would require AI robocalls to disclose the AI. It wouldn't define AI voices as artificial, and it dies on January 3, 2027, unless enacted.

## Changes

### Change 1: Define the phrase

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
~~~

Why: puts the FCC's 2024 reading (source 1) in the statute, where *McLaughlin* (source 2) can't unsettle it, and adds an exception for disability that the ruling doesn't mention.

### Change 2: The call must say it isn't a live person

Section: us/usc/47/227
Action: replace

Edit:
```diff
  (A) all artificial or prerecorded telephone messages (i) shall, at the beginning of the
  message, state clearly the identity of the business, individual,
- or other entity initiating the call, and (ii) shall, during or
+ or other entity initiating the call and, if the voice is generated or altered by artificial
+ intelligence, that the voice is not that of a live person, and (ii) shall, during or
  after the message, state clearly the telephone number or address of such business, other
  entity, or individual; and
```

Before:
~~~
(A) all artificial or prerecorded telephone messages (i) shall, at the beginning of the message, state clearly the identity of the business, individual, or other entity initiating the call, and (ii) shall, during or after the message, state clearly the telephone number or address of such business, other entity, or individual; and
~~~

After:
~~~
(A) all artificial or prerecorded telephone messages (i) shall, at the beginning of the message, state clearly the identity of the business, individual, or other entity initiating the call and, if the voice is generated or altered by artificial intelligence, that the voice is not that of a live person, and (ii) shall, during or after the message, state clearly the telephone number or address of such business, other entity, or individual; and
~~~

Why: callers already have to say who they are at the start of the message. This adds a few words to that. The idea comes from the QUIET Act (source 3).

## Key claims

- The statute restricts calls that use "an artificial or prerecorded voice" and has no definition of the phrase (united-states/laws/usc/47/ch5/227.md).
- The FCC ruled in February 2024 that the restrictions "encompass current AI technologies that generate human voices" (source 1).
- The Supreme Court held in 2025 that district courts aren't bound by an agency's reading in civil enforcement cases (source 2).
- A review of robocall law at the end of 2026 found no appellate decision on AI voices (source 4).
- H.R. 1027 would require disclosure and raise penalties for AI impersonation (source 3). A December 2026 tracker shows no committee action after its referral, and says bills not enacted by January 3, 2027 expire (source 5).
- States keep their power to set stricter in-state rules on these calls, because § 227(f)(1) says so (united-states/laws/usc/47/ch5/227.md).

## Who gains and who pays

**Gains:** anyone with a phone, and mainly older people, who are often the target of calls that imitate a relative or an official (unverified here). Honest companies gain a clear rule in place of a guess about each court.

**Pays:** businesses that make outbound calls with AI voice agents. They need consent, as the FCC already says, plus a short disclosure, and some people will hang up when they hear it. Courts may see more suits, since the law lets people recover $500 or more for each illegal call.

**Loses:** campaigns and charities that would like to use AI callers without asking first. Calls that a person makes to a company, and that an AI answers, aren't affected, because the law covers only calls the company starts.

## Strongest argument against

The law may already do this. The FCC's ruling stands, the ordinary meaning of "artificial" covers a synthetic voice, and no court is known to have disagreed. Opening the statute could invite lobbying that leaves it weaker than it is now.

It also won't stop the worst calls. Criminals who clone a grandchild's voice from overseas already break several laws and won't add a disclosure. The costs fall on legal businesses, such as a pharmacy with a helpful AI reminder line. This law is also known for lawsuits driven by lawyers, and a new definition gives them new material. "Altered by" could reach tools that soften an accent or translate a live speaker, which many people would find useful.

The reply is that settled words lower the number of lawsuits over meaning, and that phone companies and state attorneys general can act faster on a clear rule. But Congress should look hard at the live translation case before it passes this text.

## Sources

1. https://docs.fcc.gov/public/attachments/FCC-24-17A1.pdf (FCC declaratory ruling, February 2024)
2. https://www.supremecourt.gov/opinions/24pdf/23-1226_1a72.pdf (*McLaughlin Chiropractic Associates v. McKesson*, 2025)
3. https://docs.house.gov/meetings/IF/IF16/20260722/119488/BILLS-1191027ih.pdf (H.R. 1027, the QUIET Act, as introduced)
4. https://suerobocalls.com/analysis/state-of-robocall-law-2026/ (review of robocall law, end of 2026)
5. https://www.henson-legal.com/newsroom/2027-telemarketing-and-tcpa-bills-to-watch (bill tracker, December 2026)

## Left alone

- New Jersey's own robocall law, N.J.S.A. 48:17-28, covers only a "recorded message" from a caller inside the state, so it likely misses AI voices. A federal fix reaches more calls. The state fix is worth its own proposal.
