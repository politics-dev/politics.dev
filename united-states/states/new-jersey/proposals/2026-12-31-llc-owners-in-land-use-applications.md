---
title: "Make LLCs name their main owners when they ask a town for a big building approval"
place: us-nj
kind: amend
topic: government
author: zswetz
date: 2026-12-31
status: Proposed
---

## The pitch

When a corporation or partnership asks a New Jersey town to approve a large project, state law makes it name everyone who owns 10% or more. The law dates from 1977 and never mentions limited liability companies, which New Jersey didn't have until the 1990s. So the kind of company often used to hold a single property isn't named in the rule. In 2016 the Legislature closed the same gap for companies bidding on public contracts. This does it for land use. Neighbors and board members could see who is behind a project, and whether anyone voting on it has a conflict.

## The problem

N.J.S.A. 40:55D-48.1 requires "a corporation or partnership" to list its 10% owners when it seeks to split land into six or more lots, build 25 or more homes under a variance, or get a commercial site approved. Section 48.2 follows the chain upward, but only through corporations and partnerships. An LLC that applies, or one in the middle of the chain, isn't mentioned.

The reason is timing. The disclosure law passed in 1977. New Jersey's first LLC law came in 1993.

The Legislature has already fixed the twin of this law. N.J.S.A. 52:25-24.2, on public contracts, dates from the same year. In 2016 it was amended to cover "corporation, partnership, or limited liability company."

Towns have been filling the gap with their own forms. Cherry Hill's application asks LLCs for the same list. But a local form is weaker than a statute. Section 48.3, which bars approval without disclosure, and section 48.4, which sets fines of $1,000 to $10,000 for hiding an owner, reach only a "corporation or partnership."

## Changes

### Change 1: LLCs that apply must list their 10% owners

Section: us-nj/statutes/40:55D-48.1
Action: replace

Edit:
```diff
- A corporation or partnership applying to a planning board
+ A corporation, partnership, or limited liability company applying to a planning board
```

Before:
~~~
A corporation or partnership applying to a planning board
~~~

After:
~~~
A corporation, partnership, or limited liability company applying to a planning board
~~~

Why: matches the 2016 wording of N.J.S.A. 52:25-24.2 (united-states/states/new-jersey/laws/statutes/52-25/52-25-24.2.md).

### Change 2: Members of an LLC count as owners, and home addresses stay private

Section: us-nj/statutes/40:55D-48.1
Action: replace

Edit:
```diff
- shall list the names and addresses of all stockholders or individual partners owning at
- least 10% of
+ shall list the names and addresses of all stockholders, individual partners, or members
+ owning at least 10% of
  its stock of any class or at least 10%
- of the interest in the partnership, as the case may be.
+ of the interest in the partnership or limited liability company, as the case may be. An
+ individual may list a business or mailing address in place of a home address.
```

Before:
~~~
shall list the names and addresses of all stockholders or individual partners owning at least 10% of its stock of any class or at least 10% of the interest in the partnership, as the case may be.
~~~

After:
~~~
shall list the names and addresses of all stockholders, individual partners, or members owning at least 10% of its stock of any class or at least 10% of the interest in the partnership or limited liability company, as the case may be. An individual may list a business or mailing address in place of a home address.
~~~

Why: an LLC has members, not stockholders or partners (N.J.S.A. 42:2C-2). The address line protects individual owners, since these filings are public.

### Change 3: The chain runs through LLCs too

Section: us-nj/statutes/40:55D-48.2
Action: replace

Edit:
```diff
- If a corporation or partnership owns 10% or more of
+ If a corporation, partnership, or limited liability company owns 10% or more of
  the stock of a corporation, or 10%
- or greater interest in a partnership, subject to disclosure pursuant to section 1 of this
- act, that corporation or partnership shall list the names and
+ or greater interest in a partnership or limited liability company, subject to disclosure
+ pursuant to section 1 of this act, that corporation, partnership, or limited liability
+ company shall list the names and
  addresses of its stockholders holding
- 10% or more of its stock or of 10% or greater interest in the partnership, as the case may
- be,
+ 10% or more of its stock, or of its partners or members holding 10% or greater interest in
+ it, as the case may be,
- and this requirement shall be followed by every corporate stockholder or partner in a
- partnership, until the names and addresses of the noncorporate stockholders and individual
- partners, exceeding the 10% ownership criterion
+ and this requirement shall be followed by every corporate stockholder, partner in a
+ partnership, or member of a limited liability company, until the names and addresses of the
+ noncorporate stockholders, individual partners, and individual members, exceeding the 10%
+ ownership criterion
- established in this act, have been listed.
+ established in this act, have been listed. For an owner that is publicly traded, or is owned
+ by a publicly traded entity, the applicant may comply in the manner provided for bidders in
+ section 1 of P.L.1977, c.33 (C.52:25-24.2).
```

Before:
~~~
If a corporation or partnership owns 10% or more of the stock of a corporation, or 10% or greater interest in a partnership, subject to disclosure pursuant to section 1 of this act, that corporation or partnership shall list the names and addresses of its stockholders holding 10% or more of its stock or of 10% or greater interest in the partnership, as the case may be, and this requirement shall be followed by every corporate stockholder or partner in a partnership, until the names and addresses of the noncorporate stockholders and individual partners, exceeding the 10% ownership criterion established in this act, have been listed.
~~~

After:
~~~
If a corporation, partnership, or limited liability company owns 10% or more of the stock of a corporation, or 10% or greater interest in a partnership or limited liability company, subject to disclosure pursuant to section 1 of this act, that corporation, partnership, or limited liability company shall list the names and addresses of its stockholders holding 10% or more of its stock, or of its partners or members holding 10% or greater interest in it, as the case may be, and this requirement shall be followed by every corporate stockholder, partner in a partnership, or member of a limited liability company, until the names and addresses of the noncorporate stockholders, individual partners, and individual members, exceeding the 10% ownership criterion established in this act, have been listed. For an owner that is publicly traded, or is owned by a publicly traded entity, the applicant may comply in the manner provided for bidders in section 1 of P.L.1977, c.33 (C.52:25-24.2).
~~~

Why: without this, a project owned by an LLC that is owned by another LLC would still hide its owners. The last sentence borrows the 2016 shortcut for public companies (united-states/states/new-jersey/laws/statutes/52-25/52-25-24.2.md).

### Change 4: No approval without disclosure

Section: us-nj/statutes/40:55D-48.3
Action: replace

Edit:
```diff
- the application of any corporation or partnership which does not comply with this act.
+ the application of any corporation, partnership, or limited liability company which does not
+ comply with this act.
```

Before:
~~~
the application of any corporation or partnership which does not comply with this act.
~~~

After:
~~~
the application of any corporation, partnership, or limited liability company which does not comply with this act.
~~~

Why: the rule needs the same consequence for every kind of applicant.

### Change 5: The fine for hiding an owner covers LLCs

Section: us-nj/statutes/40:55D-48.4
Action: replace

Edit:
```diff
- Any corporation or partnership which conceals the names of
+ Any corporation, partnership, or limited liability company which conceals the names of
  the stockholders owning 10% or more of its stock,
- or of the individual partners owning a 10% or greater interest in the partnership, as the
- case may be,
+ or of the individual partners or members owning a 10% or greater interest in the partnership
+ or limited liability company, as the case may be,
```

Before:
~~~
Any corporation or partnership which conceals the names of the stockholders owning 10% or more of its stock, or of the individual partners owning a 10% or greater interest in the partnership, as the case may be,
~~~

After:
~~~
Any corporation, partnership, or limited liability company which conceals the names of the stockholders owning 10% or more of its stock, or of the individual partners or members owning a 10% or greater interest in the partnership or limited liability company, as the case may be,
~~~

Why: the amount of the fine stays the same.

## Key claims

- The four sections name only corporations and partnerships, and date from 1977 (united-states/states/new-jersey/laws/statutes/40-55d/40-55D-48.1.md).
- New Jersey's first LLC act was P.L. 1993, c. 210 (source 1).
- The public bidding law was amended in 2016 (P.L. 2016, c. 43) to add limited liability companies (united-states/states/new-jersey/laws/statutes/52-25/52-25-24.2.md).
- Cherry Hill's board application already asks LLCs to list 10% owners, up the chain (source 2). How many other towns do is unverified.
- A 1998 bill, S-742, would have gone further and made nearly every applicant name all owners (source 3). It isn't in the current text of these sections.
- I found no pending bill that makes this change. My search may have missed one, so this is unverified.

## Who gains and who pays

**Gains:** neighbors, reporters and board members, who can see who stands to profit and spot conflicts of interest. Towns whose forms already ask get clear state backing.

**Pays:** developers who use LLCs. They fill in one more list, and investors with 10% or more lose some privacy. Applications with layered ownership take longer to prepare. Town staff check one more item.

**Loses:** investors with a lawful reason to stay out of the news, such as someone quietly assembling land. The 10% floor leaves small investors out, and nobody has to publish a home address.

## Strongest argument against

The 10% rule is easy to get around. An owner who wants to hide can split a stake among relatives, use a trust, or hold control through a manager who owns less than 10%, so the honest file more paper while the determined stay hidden. Many towns already ask LLCs on their forms, which means the practical gain may be small. And public disclosure can be used against a project: opponents may attack the investors when the board is supposed to judge the plan.

These are fair points. The reply is that the state already decided in 1977 that this information belongs in the file, and again in 2016 for public contracts. The type of company shouldn't decide whether the rule applies. If disclosure isn't worth having, the consistent choice is to repeal it for everyone.

## Sources

1. https://repo.njstatelib.org/items/99109f7e-74b7-410b-a7a7-59479eb94452/full (New Jersey State Library, history of the 1993 LLC act)
2. https://www.chnj.gov/DocumentCenter/View/3840 (Cherry Hill Township board application packet, ownership disclosure statement)
3. https://pub.njleg.gov/bills/9899/S1000/742_I1.PDF (Senate bill 742, 1998 session)
4. https://pub.njleg.gov/statutes/STATUTES-TEXT.zip (New Jersey Legislature, current statutes)
