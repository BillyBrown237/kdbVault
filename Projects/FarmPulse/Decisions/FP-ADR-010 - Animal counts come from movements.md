---
type: adr
project: "[[FarmPulse]]"
adr: "010"
status: proposed
date: 2027-01-01
deciders: [Aniki]
tags: [farmpulse, adr]
---
# ADR-010 · Animal counts come from movements

**Status:** proposed · **Date:** 2027-01-01 · **Deciders:** Aniki · [[FarmPulse - Decision Log|Decision log]]

## Context and problem

How many birds are alive now? The February 2026 design stored a *current quantity* and changed it after each death or sale. It also calculated deaths as the initial number less the current one, so **sold birds were counted as dead**. With several phones, late records and partial sales, where does the true number come from?

**Where the decision comes from.** Proposed by Claude on 2027-01-01. It applies to animals what Aniki's July 2026 architecture already settled for stocks: movements are sent, never totals. **Waiting for Aniki.**

## Decision drivers

- Two people record on the same day, without internet
- Records arrive late, with an earlier date (FR-021)
- Birds leave in many ways: death, sale, home use, given away, lost, moved
- The farmer must be able to see **why** the count is 410

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| **Sum of movements** | Two phones add up. Any day can be calculated. Every number can be explained. Backdating works by itself | Needs care to stay fast. An error is found in a list, not in one field |
| Stored total, edited in place | Simple and fast to read | The last phone wins and deaths disappear. No explanation. Backdating is a special case |
| Stored total, recalculated each night | Fast to read | Wrong during the day, and two truths to compare |

## Decision

We choose **Sum of movements** because it is the only option that survives two offline phones and a late record.

- Nobody types the live count. A physical recount adds a correction movement with a reason.
- A count that would be negative on any day is refused at entry. If it appears after sync, it is flagged and both records stay.
- **Death rate** = deaths / (placed + moved in - moved out). Sold birds are never deaths.
- A phone may keep a calculated total to draw a screen faster. That copy is never synced and can always be rebuilt.

## Consequences

- Good: in the worked example, 30 deaths among 1,000 chicks give 3.0%. The February formula gives 59% once 550 birds are sold and 10 eaten.
- Good: sick, sold, eaten and lost birds are never mixed.
- Bad: every screen with a count depends on one calculation, so it is the first one proven in Kotlin and C#.
- Bad: farmers who like to type "I have 400 left" use the recount, which takes one more step and asks why.
- Bad: for a batch emptied by a merge the death rate has no meaning, and the app shows the number of deaths only.

## Confirmation

- Calculation cases CC-B01 to CC-B07 in [[FarmPulse - DD-004 Broiler Batches#4.17 Calculation cases|DD-004 §4.17]].
- [[FP-132]] shows the count and the list that explains it.
- During the pilot, the farmer counts the birds from time to time. Each difference is explained.

## Links

- Design: [[FarmPulse - DD-002 Production Engine and Packs#4.4 Movements|DD-002 §4.4]], [[FarmPulse - DD-004 Broiler Batches#4.4 Live count|DD-004 §4.4]]
- [[FP-ADR-007 - Sync by change log and movements, never totals|ADR-007]] · [[FP-ADR-016 - Two dates on every record|ADR-016]]
