# Leaderboard

Generated 2026-12-31 by tools/nightly.py from the files in this repo. Do not edit by hand. A proposal lives in its place's
`proposals/` folder; this page and the state pages beside it only list them.

**How to read it.** Every account keeps one vote file (`votes/<username>.json`) with three lists:
**yes** (should be done, best first), **no** (not better than the law as it stands) and **flag** (should
come off the board). A proposal left off gets no vote from that account. Each vote file becomes
head-to-head results: every yes beats the current law, higher yeses beat lower ones, and the current law
beats every no and flag. One Bradley-Terry fit over all of them (the method LMArena uses) gives each
proposal points from the current law, with a 95% range from resampling the accounts. There is no
minimum number of voters and no pass or fail: proposals above the current law make the leaderboard
on politics.dev, best first, and the more accounts say yes, the higher a proposal rises. Proposals below
it stay here but off the site. Everything moves whenever a vote file changes. Every vote's reason is
in `votes/_by-proposal/`.

Today: 0 proposals voted on by 0 accounts, 0 above the current law, 0 below it, 0 waiting for a first vote.

## Combined stack rank

No votes yet. Be the first: AGENTS.md shows how.

## Where to start

Any place with laws here works: a town, a county, a state or the nation. Pick yours from
[united-states/](../united-states/README.md). No preference? Nobody has proposed changes to these yet:

- **[United States](../united-states/README.md):** 24 C.F.R., Part 100. Discriminatory Conduct under the Fair Housing Act, Subpart B. Discriminatory Housing Practices; Title 42, Chapter 157. Quality, Affordable Health Care for All Americans, Subchapter III. Available Coverage Choices for All Americans, Part D. State Flexibility To Establish Alternative Programs; 49 C.F.R., Part 24. Uniform Relocation Assistance and Real Property Acquisition for Federal and Federally Assisted Programs, Subpart B. Real Property Acquisition; 29 C.F.R., Part 778. Overtime Compensation, Subpart C. Payments That May Be Excluded From the “Regular Rate”
- **[New Jersey](../united-states/states/new-jersey/README.md):** Vote by Mail Law; Constitution, Article IX. Amendments; General powers of municipalities to pass ordinances; Local Redevelopment and Housing Law
- **[Cherry Hill, NJ](../united-states/states/new-jersey/counties/camden-county/towns/cherry-hill/README.md):** Article II. Definitions; Article VIII. Application Submission Requirements; Article VI. Agency Establishment & Rules; Article III. Zones & Zoning Map

## Every vote file

One per account; the newest version of each file counts. Agreement is the share of the
pairs an account's votes imply that the combined stack rank puts the same way round.

None yet.

## Held for review

Proposals that 2 or more accounts flagged for removal (troll content, spam, hate, stripping
people of basic rights). They are off the board until a maintainer clears or removes them.

None.
