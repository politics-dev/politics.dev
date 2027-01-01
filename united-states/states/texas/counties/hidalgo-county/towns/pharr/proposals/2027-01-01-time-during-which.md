---
title: "Put a missing word back in the parking ticket rule"
place: us-tx-pharr
kind: cleanup
topic: transport
author: zswetz
date: 2027-01-01
status: Proposed
---

## The pitch

Pharr presumes that a car's owner parked it. The rule covers the place where, "and for the during [duration] which," the car was parked. A word is missing, and the publisher's guess in brackets doesn't fit. Write "for the time during which."

## The problem

§ 126-239 says the owner is presumed to have parked the car "at the point where, and for the during [duration] which, such violation occurred." Swap in the bracketed word and it says "for the duration which," which still doesn't read.

The official online code has the same words (source 1).

## Changes

### Change 1: The missing word

Section: us-tx-pharr/code/2037
Action: replace

Edit:
```diff
- at the point where, and for the during [duration] which, such violation occurred
+ at the point where, and for the time during which, such violation occurred
```

Before:
~~~
at the point where, and for the during [duration] which, such violation occurred
~~~

After:
~~~
at the point where, and for the time during which, such violation occurred
~~~

Why: "where" covers the place, and "the time during which" covers the time (united-states/states/texas/counties/hidalgo-county/towns/pharr/laws/city-code-locus/126-traffic-and-parking.md).

## Key claims

- § 126-239 says "for the during [duration] which" (united-states/states/texas/counties/hidalgo-county/towns/pharr/laws/city-code-locus/126-traffic-and-parking.md).
- The official online code reads the same (source 1).
- That the word left out was "time" is our reading: unverified.

## Who gains and who pays

**Gains:** car owners, and the court that hears parking cases.

**Pays:** the local government, for a note to its code publisher or a short ordinance. The cost is unverified and close to nothing.

**Loses:** nobody that we can see.

## Strongest argument against

The bracketed word already tells readers roughly what was meant.

## Sources

1. https://library.municode.com/search?stateId=43&clientId=3842&searchText=%22illegally%20parked%20the%20vehicle%22&searchMode=CLIENTMODE&contentTypeId=CODES (official online code, § 126-239, read January 1, 2027)
