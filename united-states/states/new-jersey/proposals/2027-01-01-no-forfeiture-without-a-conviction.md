---
title: "Police can't keep your cash unless you're convicted of a crime"
place: us-nj
kind: amend
topic: civil-rights
author: zswetz
date: 2027-01-01
status: Proposed
---

## The pitch

In New Jersey, the state can keep your cash or car even if you're never charged with a crime, or a jury finds you not guilty. It only has to show that the property was probably tied to a crime and is worth enough: over $1,000 in cash, or $10,000 for anything else. Police and prosecutors then keep the money. This ends both parts. No conviction, no forfeiture, with narrow exceptions for people who flee or property nobody claims. The money goes first to victims and then to the state's general fund, so no agency profits from what it takes. And agencies can't get around the rule by handing cases to the federal government.

## The problem

Since 2020, N.J.S.A. 2C:64-3(k) has protected people who aren't charged or are cleared, but only for small amounts. Above $1,000 in cash or $10,000 in other property, the state can still keep it by showing that it was probably tied to a crime, even after an acquittal. The protection is weakest where a person has the most to lose, like the cash to buy a used car.

The money then goes to the agencies that took it. N.J.S.A. 2C:64-6 says forfeited property "shall be used solely for law enforcement purposes" and for "the exclusive use" of the agency that helped take it. New Jersey agencies took in at least $428 million in state and federal forfeitures from 2000 through 2023, including nearly $237 million through federal sharing programs (source 1).

Most people never get a real hearing. New Jersey's advisory committee to the US Commission on Civil Rights found that 97% of forfeitures in 2016 ended by default, with no one contesting them (source 2). The median cash forfeiture in 2022 and 2023 was $635, so a lawyer would cost more than the money was worth (source 1).

Federal sharing is a way around any state rule. An agency can pass seized property to a federal agency and get a share back.

New Mexico and Maine both now require a conviction (their laws are in this repo). The New Jersey committee recommended the same.

## Changes

### Change 1: No conviction, no forfeiture

Section: us-nj/statutes/2C:64-3
Action: replace

Edit:
```diff
- k. Seized property other than prima
+ k. (1) Seized property other than prima
  facie contraband shall not be subject to forfeiture pursuant
- to the provisions of this chapter if there are no criminal charges arising out of or related
- to the property seizure or a criminal prosecution arising out of or related to the property
- seizure terminates with no criminal culpability unless:
- (1) there is no known owner of the seized property and no person credibly asserts an
- ownership interest in the seized property; or
- (2) the State establishes by a preponderance of the evidence, in the case of seized property
- in the form of cash, negotiable instruments, or other cash equivalents, that the property
- has a value of greater than $1,000, or in the case of seized property other than cash,
- negotiable instruments, or other cash equivalent, that the property has a value of greater
- than $10,000.
+ to the provisions of this chapter, whatever its value, unless a person is convicted of a
+ crime arising out of or related to the property seizure (or, in the case of an all-terrain
+ vehicle or dirt bike described in paragraph (5) of subsection a. of N.J.S.2C:64-1, of the
+ violation described in that paragraph) and the State establishes by clear and convincing
+ evidence that the property was used in, or is the proceeds of, that crime or violation.
+ (2) A court may waive the requirement of a conviction if the State establishes by clear and
+ convincing evidence that:
+ (a) the person charged with the crime died, was deported, or fled the jurisdiction before
+ the criminal case ended; or
+ (b) after the notice required by this section and a diligent search for the owner, no person
+ has claimed an interest in the property for at least 180 days.
+ (3) Nothing in this subsection prevents a forfeiture that a person agrees to as part of a
+ plea agreement, an admission into a program of supervisory treatment, or an agreement to
+ cooperate, if a court approves it.
+ (4) Unless the property is needed as evidence, it shall be returned to the person entitled
+ to it, at no charge, within 10 days after a criminal prosecution terminates with no criminal
+ culpability, or within 10 days after the 90th day following the seizure if no criminal
+ charge has been filed by then.
```

Before:
~~~
k. Seized property other than prima facie contraband shall not be subject to forfeiture pursuant to the provisions of this chapter if there are no criminal charges arising out of or related to the property seizure or a criminal prosecution arising out of or related to the property seizure terminates with no criminal culpability unless:

(1) there is no known owner of the seized property and no person credibly asserts an ownership interest in the seized property; or

(2) the State establishes by a preponderance of the evidence, in the case of seized property in the form of cash, negotiable instruments, or other cash equivalents, that the property has a value of greater than $1,000, or in the case of seized property other than cash, negotiable instruments, or other cash equivalent, that the property has a value of greater than $10,000.
~~~

After:
~~~
k. (1) Seized property other than prima facie contraband shall not be subject to forfeiture pursuant to the provisions of this chapter, whatever its value, unless a person is convicted of a crime arising out of or related to the property seizure (or, in the case of an all-terrain vehicle or dirt bike described in paragraph (5) of subsection a. of N.J.S.2C:64-1, of the violation described in that paragraph) and the State establishes by clear and convincing evidence that the property was used in, or is the proceeds of, that crime or violation.

(2) A court may waive the requirement of a conviction if the State establishes by clear and convincing evidence that:

(a) the person charged with the crime died, was deported, or fled the jurisdiction before the criminal case ended; or

(b) after the notice required by this section and a diligent search for the owner, no person has claimed an interest in the property for at least 180 days.

(3) Nothing in this subsection prevents a forfeiture that a person agrees to as part of a plea agreement, an admission into a program of supervisory treatment, or an agreement to cooperate, if a court approves it.

(4) Unless the property is needed as evidence, it shall be returned to the person entitled to it, at no charge, within 10 days after a criminal prosecution terminates with no criminal culpability, or within 10 days after the 90th day following the seizure if no criminal charge has been filed by then.
~~~

Why: removes the dollar limits and raises the proof to clear and convincing evidence, as New Mexico does (N.M. Stat. § 31-27-4). The exceptions follow Maine (15 M.R.S. § 5826(9)).

### Change 2: Make the matching section agree

Section: us-nj/statutes/2C:64-4
Action: replace

Edit:
```diff
  b. The fact that a prosecution involving seized property other than prima facie contraband
  terminates with no criminal culpability shall preclude forfeiture proceedings against
- the property pursuant to this chapter if the State fails to establish by a preponderance of
- evidence that the seized property has a value of more than $1,000 in the case of property in
- the form of cash, negotiable instruments, or other cash equivalents or more than $10,000 in
- the case of property other than cash, negotiable instruments, or other cash equivalent;
- otherwise, the fact that a prosecution involving seized property other than prima facie
- contraband terminates with no criminal culpability shall not preclude forfeiture proceedings
- against the property pursuant to this chapter.
+ the property pursuant to this chapter, whatever its value.
```

Before:
~~~
b. The fact that a prosecution involving seized property other than prima facie contraband terminates with no criminal culpability shall preclude forfeiture proceedings against the property pursuant to this chapter if the State fails to establish by a preponderance of evidence that the seized property has a value of more than $1,000 in the case of property in the form of cash, negotiable instruments, or other cash equivalents or more than $10,000 in the case of property other than cash, negotiable instruments, or other cash equivalent; otherwise, the fact that a prosecution involving seized property other than prima facie contraband terminates with no criminal culpability shall not preclude forfeiture proceedings against the property pursuant to this chapter.
~~~

After:
~~~
b. The fact that a prosecution involving seized property other than prima facie contraband terminates with no criminal culpability shall preclude forfeiture proceedings against the property pursuant to this chapter, whatever its value.
~~~

Why: this section repeats the same dollar limits.

### Change 3: Take away the profit

Section: us-nj/statutes/2C:64-6
Action: replace

Edit:
```diff
- All other forfeited property or any proceeds resulting from the forfeiture and all money
- seized pursuant to this chapter shall become the property of the entity funding the
- prosecuting agency involved and shall be disposed of, distributed, appropriated and used in
- accordance with the provisions of this chapter.
+ All other forfeited property shall be sold at public auction. The proceeds of the sale, and
+ all money forfeited pursuant to this chapter, shall be used in the following order:
+ (1) to pay restitution owed to victims of the crime;
+ (2) to pay the reasonable costs of storing and selling the property; and
+ (3) to the State General Fund.
- The prosecutor or the Attorney General, whichever is prosecuting the case, shall divide the
- forfeited property, any proceeds resulting from the forfeiture or any money seized pursuant
- to this chapter with any other entity where the other entity's law enforcement agency
- participated in the surveillance, investigation, arrest or prosecution resulting in the
- forfeiture, in proportion to the other entity's contribution to the surveillance,
- investigation, arrest or prosecution resulting in the forfeiture, as determined in the
- discretion of the prosecutor or the Attorney General, whichever is prosecuting the case.
- Notwithstanding any other provision of law, such forfeited property and proceeds shall be
- used solely for law enforcement purposes, and shall be designated for the exclusive use of
- the law enforcement agency which contributed to the surveillance, investigation, arrest or
- prosecution resulting in the forfeiture.
+ No law enforcement agency or prosecuting agency shall keep or use forfeited property, or
+ receive forfeited money or the proceeds of forfeited property, except to recover the costs
+ described in paragraph (2) of this subsection.
```

Before:
~~~
All other forfeited property or any proceeds resulting from the forfeiture and all money seized pursuant to this chapter shall become the property of the entity funding the prosecuting agency involved and shall be disposed of, distributed, appropriated and used in accordance with the provisions of this chapter.

The prosecutor or the Attorney General, whichever is prosecuting the case, shall divide the forfeited property, any proceeds resulting from the forfeiture or any money seized pursuant to this chapter with any other entity where the other entity's law enforcement agency participated in the surveillance, investigation, arrest or prosecution resulting in the forfeiture, in proportion to the other entity's contribution to the surveillance, investigation, arrest or prosecution resulting in the forfeiture, as determined in the discretion of the prosecutor or the Attorney General, whichever is prosecuting the case. Notwithstanding any other provision of law, such forfeited property and proceeds shall be used solely for law enforcement purposes, and shall be designated for the exclusive use of the law enforcement agency which contributed to the surveillance, investigation, arrest or prosecution resulting in the forfeiture.
~~~

After:
~~~
All other forfeited property shall be sold at public auction. The proceeds of the sale, and all money forfeited pursuant to this chapter, shall be used in the following order:

(1) to pay restitution owed to victims of the crime;

(2) to pay the reasonable costs of storing and selling the property; and

(3) to the State General Fund.

No law enforcement agency or prosecuting agency shall keep or use forfeited property, or receive forfeited money or the proceeds of forfeited property, except to recover the costs described in paragraph (2) of this subsection.
~~~

Why: pays victims first and sends the rest to the general fund, as New Mexico does (N.M. Stat. § 31-27-7) and as the New Jersey advisory committee recommended (source 2).

### Change 4: Give title to the State, not to the agency

Section: us-nj/statutes/2C:64-7
Action: replace

Edit:
```diff
  Title to property forfeited under this
- chapter shall vest in the entity funding the prosecuting agency involved at the time the
- item was utilized illegally, or, in the case of proceeds, when received.
- If another entity's law enforcement agency has participated in the surveillance,
- investigation, arrest or prosecution resulting in the forfeiture, then the prosecutor or the
- Attorney General, whichever is prosecuting the case, shall vest title to forfeited property,
- including motor vehicles, by dividing the forfeited property with the other entity in
- proportion to the other entity's contribution to the surveillance, investigation, arrest or
- prosecution resulting in the forfeiture, as determined in the discretion of the prosecutor
- or the Attorney General. If the property, including motor vehicles, cannot be divided as
- required by this section, then the prosecutor or the Attorney General, whichever is
- prosecuting the case, shall sell the property, including motor vehicles, and the proceeds of
- the sale shall be divided with the other entity in proportion to the other entity's
- contribution to the surveillance, investigation, arrest or prosecution resulting in the
- forfeiture, as determined in the discretion of the prosecutor or the Attorney General.
+ chapter shall vest in the State upon the entry of a final judgment of forfeiture, subject to
+ the rights of owners and others holding interests pursuant to N.J.S.2C:64-5.
```

Before:
~~~
Title to property forfeited under this chapter shall vest in the entity funding the prosecuting agency involved at the time the item was utilized illegally, or, in the case of proceeds, when received.

If another entity's law enforcement agency has participated in the surveillance, investigation, arrest or prosecution resulting in the forfeiture, then the prosecutor or the Attorney General, whichever is prosecuting the case, shall vest title to forfeited property, including motor vehicles, by dividing the forfeited property with the other entity in proportion to the other entity's contribution to the surveillance, investigation, arrest or prosecution resulting in the forfeiture, as determined in the discretion of the prosecutor or the Attorney General. If the property, including motor vehicles, cannot be divided as required by this section, then the prosecutor or the Attorney General, whichever is prosecuting the case, shall sell the property, including motor vehicles, and the proceeds of the sale shall be divided with the other entity in proportion to the other entity's contribution to the surveillance, investigation, arrest or prosecution resulting in the forfeiture, as determined in the discretion of the prosecutor or the Attorney General.
~~~

After:
~~~
Title to property forfeited under this chapter shall vest in the State upon the entry of a final judgment of forfeiture, subject to the rights of owners and others holding interests pursuant to N.J.S.2C:64-5.
~~~

Why: this section now divides the property among the agencies that took part.

### Change 5: Close the federal route

Section: us-nj/statutes
Action: new-section
Placement: after N.J.S.A. 2C:64-13

Edit:
```diff
+ 2C:64-14. Limits on transferring seized property to the federal government.
+ a. A law enforcement agency or prosecuting agency of this State, or of a county or
+ municipality, shall not transfer or refer seized property to a federal agency for
+ forfeiture, directly, by adoption, through a joint task force, or by any other means, unless
+ a person is charged with a federal crime related to the property.
+ b. No such agency shall accept any part of the proceeds of a federal forfeiture in which no
+ person was convicted of a crime related to the property.
+ c. This section does not limit cooperation with a federal agency in an investigation or
+ prosecution.
```

After:
~~~
2C:64-14. Limits on transferring seized property to the federal government.

a. A law enforcement agency or prosecuting agency of this State, or of a county or municipality, shall not transfer or refer seized property to a federal agency for forfeiture, directly, by adoption, through a joint task force, or by any other means, unless a person is charged with a federal crime related to the property.

b. No such agency shall accept any part of the proceeds of a federal forfeiture in which no person was convicted of a crime related to the property.

c. This section does not limit cooperation with a federal agency in an investigation or prosecution.
~~~

Why: without this, agencies could keep the old system by using federal law. Maine has a transfer ban like this one (15 M.R.S. § 5821), and New Mexico and Ohio limit transfers.

## Key claims

- The state must show by a preponderance of the evidence only that cash is over $1,000 or other property over $10,000 for the no-charge and acquittal protections to fall away (united-states/states/new-jersey/laws/statutes/2c-64/2C-64-3.md).
- Forfeited property goes to the "exclusive use" of the agencies that took part (united-states/states/new-jersey/laws/statutes/2c-64/2C-64-6.md).
- At least $427,858,936 in state and federal forfeiture revenue from 2000 to 2023, with some years of state data missing. Only 6% of forfeitures in the 2022 and 2023 data were contested, and the median cash amount was $635 (source 1, from a group that campaigns against civil forfeiture).
- 97% of 2016 forfeitures ended by default judgment. The committee recommended a conviction in every case and sending the money to a general fund (source 2).
- New Mexico requires a conviction and clear and convincing evidence (united-states/states/new-mexico/laws/statutes/31/31-27.md).
- Maine requires a conviction and bars transfers that get around its law (united-states/states/maine/laws/statutes/15/517.md).
- A study of New Mexico's 2015 change found no significant rise in crime compared with Colorado and Texas. Its author works for the same advocacy group (source 3).
- A study of the 1984 federal sharing law found that crime fell about 17% where the law let police keep more (source 4).
- New Jersey owners have a right to a jury trial in these cases (source 5).

## Who gains and who pays

**Gains:** people whose property was taken and who were never convicted. The advisory committee found that eight of the ten cities with the most seizures are among the state's poorest. Crime victims move to the front of the line.

**Pays:** police departments and county prosecutors lose a source of money they use for equipment, training and overtime. Towns would have to fund those through the normal budget, where residents can see and vote on them, or do without. County costs could rise, and property taxes with them (amount unverified).

**Loses:** task forces that depend on shared federal money. Prosecutors also lose a tool against drug sellers whom they can't convict. A small state fund for hepatitis shots gets 5% of the Attorney General's forfeiture proceeds, and would need money from elsewhere.

## Strongest argument against

Forfeiture takes the profit out of crime when a conviction isn't possible. A courier with $80,000 in a hidden compartment may say nothing and be impossible to convict, and under this proposal the state would have to give the cash back. That money may well go to the people who sent it.

There's serious evidence for the other side. Economists who studied the 1984 federal law found crime fell about 17% where police could keep more of what they seized, as police put more effort into drug cases. Traffic deaths rose, because police did less traffic work. The best-known study that finds no harm from ending civil forfeiture was written inside a group that fights it.

New Jersey also already fixed the small cases in 2020, and since then it has published data on seizures. Lawmakers could raise the dollar limits instead of removing them.

The reply is that the state can still take property from people it convicts, and that a rule letting the government keep a person's money after a not guilty verdict is hard to defend at any dollar amount.

## Sources

1. https://ij.org/report/policing-for-profit-4/state-profile/new-jersey/ (Institute for Justice, *Policing for Profit*, 4th edition, laws as of May 2025)
2. https://www.usccr.gov/files/2021-10/combined-nj-forfeiture-report.pdf (New Jersey Advisory Committee to the US Commission on Civil Rights)
3. https://aeaweb.org/conference/2022/preliminary/paper/KH9N59fn (McDonald, *Does Civil Forfeiture Fight Crime? Evidence from New Mexico*)
4. https://nber.org/papers/w23873 (Kantor, Kitchens and Pawlowski, *Civil Asset Forfeiture, Crime, and Police Incentives*, 2017, later in *Economic Inquiry*)
5. https://law.justia.com/cases/new-jersey/supreme-court/1998/a-122-97-opn.html (*State v. One 1990 Honda Accord*, N.J. 1998)

## Left alone

- N.J.S.A. 2C:64-2, on things that are illegal to own, such as drugs and illegal guns. They can still be destroyed without a conviction.
- N.J.S.A. 2C:64-5, which protects owners who didn't know about the crime. It already puts the first burden on the prosecutor.
- N.J.S.A. 2C:64-3(g), the bond an owner posts to get property back early. It may be too high, but that's a separate fix.
- The racketeering and money laundering forfeiture laws, which have their own procedures.
