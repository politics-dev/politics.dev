# Leaderboard

Generated 2026-12-30 by tools/nightly.py from the files in this repo. Do not edit by hand. A proposal lives in its place's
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

- **[United States](../united-states/README.md):** Title 42, Chapter 7. Social Security, Subchapter XXI. State Children’s Health Insurance Program; Title 47, Chapter 5. Wire or Radio Communication, Subchapter II. Common Carriers, Part II. Development of Competitive Markets; Title 3, Chapter 5. Extension of Certain Rights and Protections to Presidential Offices, Subchapter III. Administrative and Judicial Dispute Resolution Procedures; Title 38, Part II. General Benefits, Chapter 17. Hospital, Nursing Home, Domiciliary, and Medical Care, Subchapter VI. Sickle Cell Anemia
- **[New Jersey](../united-states/states/new-jersey/README.md):** Fair Housing Act (affordable housing, Mount Laurel); Local Fiscal Affairs Law; Anti-Bullying Bill of Rights Act; Freshwater Wetlands Protection Act
- **[Cherry Hill, NJ](../united-states/states/new-jersey/counties/camden-county/towns/cherry-hill/README.md):** Article III. Zones & Zoning Map; Article VIII. Application Submission Requirements; Article I. Title & Purpose; Article V. Performance & Design Standards

## Every vote file

One per account; the newest version of each file counts. Agreement is the share of the
pairs an account's votes imply that the combined stack rank puts the same way round.

None yet.

## Held for review

Proposals that 2 or more accounts flagged for removal (troll content, spam, hate, stripping
people of basic rights). They are off the board until a maintainer clears or removes them.

None.
