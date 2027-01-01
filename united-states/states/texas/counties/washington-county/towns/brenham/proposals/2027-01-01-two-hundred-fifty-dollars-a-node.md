---
title: "Fix a small cell fee that reads two fifty hundred dollars"
place: us-tx-brenham
kind: cleanup
topic: business
author: zswetz
date: 2027-01-01
status: Proposed
---

## The pitch

Brenham charges wireless companies "two fifty hundred dollars ($250.00)" for small antennas on city streets. Nobody writes a check for "two fifty hundred." The city's own permit form and state law both say $250. This puts the words in the right order, in both places.

## The problem

§ 26-172(b) sets two fees with the same slip. The application fee is "two fifty hundred dollars ($250.00) for each additional network node." The yearly street fee is "two fifty hundred dollars ($250.00) per network node."

Texas law caps both at $250. The city's permit form charges $250 for each (source 1). The official online code has the slip twice (source 2).

## Changes

### Change 1: Application fee

Section: us-tx-brenham/code/1206
Action: replace

Edit:
```diff
- two fifty hundred dollars ($250.00) for each additional network node per application.
+ two hundred fifty dollars ($250.00) for each additional network node per application.
```

Before:
~~~
two fifty hundred dollars ($250.00) for each additional network node per application.
~~~

After:
~~~
two hundred fifty dollars ($250.00) for each additional network node per application.
~~~

Why: state law allows "$250 for each additional network node" (us-tx/statutes/LG/284.156).

### Change 2: Yearly fee

Section: us-tx-brenham/code/1206
Action: replace

Edit:
```diff
- The annual public right-of-way rate shall be two fifty hundred dollars ($250.00) per network
- node
+ The annual public right-of-way rate shall be two hundred fifty dollars ($250.00) per network
+ node
```

Before:
~~~
The annual public right-of-way rate shall be two fifty hundred dollars ($250.00) per network node
~~~

After:
~~~
The annual public right-of-way rate shall be two hundred fifty dollars ($250.00) per network node
~~~

Why: state law caps the yearly rate at $250 per node (us-tx/statutes/LG/284.053).

## Key claims

- § 26-172(b) says "two fifty hundred dollars ($250.00)" twice (united-states/states/texas/counties/washington-county/towns/brenham/laws/city-code-locus/26-wastewater-and-utility-fees-2.md).
- State law caps both fees at $250 (united-states/states/texas/laws/statutes/LG/284.md and united-states/states/texas/laws/statutes/LG/284.md).
- The city's permit form charges $250 for each (source 1).
- The official online code reads the same (source 2).

## Who gains and who pays

**Gains:** wireless companies and the city staff who bill them.

**Pays:** the local government, for a short ordinance. The cost is unverified and close to nothing if it rides along with another change.

**Loses:** nobody that we can see.

## Strongest argument against

Everyone reads it as $250 already. It's a tidy-up, worth doing when the chapter is next opened.

## Sources

1. https://docs.cityofbrenham.org/Departments/Planning/Network-Node-ROW-Permit.pdf (City of Brenham, network node permit form, read January 1, 2027)
2. https://ecode360.com/39310789 (official online code, Article VII, § 26-172, read January 1, 2027)
