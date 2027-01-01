---
type: adr
project: "[[FarmPulse]]"
adr: "016"
status: proposed
date: 2027-01-01
deciders: [Aniki]
tags: [farmpulse, adr]
---
# ADR-016 · Two dates on every record

**Status:** proposed · **Date:** 2027-01-01 · **Deciders:** Aniki · [[FarmPulse - Decision Log|Decision log]]

## Context and problem

The farmer records every day, but sometimes misses one: "in case he mises a day he should be able to backdate a record" ([[FarmPulse - Farmer Research|Farmer Research]], answer 4). A phone can also stay without internet for weeks, and its clock can be wrong. Which date does the app use, and for what?

**Where the decision comes from.** That a missed day can be recorded later was said by Aniki: this part is final. Keeping two dates, and the use of each, is proposed by Claude on 2027-01-01. **Waiting for Aniki.**

## Decision drivers

- Age, counts, alerts and costs must follow what really happened
- The history must show what was typed late
- Sync must not depend on a phone's clock
- A day without a record is not a day without deaths

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| **Event date and entry date** | Right calculations and honest history. Sync uses neither | Two dates to explain. The screen shows the second one only when it differs |
| One date, chosen by the farmer | Simple | Nobody can see that a record was added later. Money and audit need it |
| One date, set by the phone | Nothing to type | Backdating is impossible |

## Decision

We choose **Event date and entry date**.

| Date | Meaning | Used for |
| --- | --- | --- |
| **Event date** | The day it happened, chosen by the farmer, today by default | Every calculation, age, alert, report |
| **Entry date** | The moment it was typed, set by the phone | History and audit |
| Server sequence | The order in which the server received it | Sync, and nothing else |

- An event date is never in the future, nor before the animals arrived. "Today" follows the farm's time zone.
- **Results never depend on the order of typing.** A late record gives the same figures as one typed in time.
- After a day without an answer, the app asks: "No deaths, or not recorded?" It never assumes zero.
- A late record that would make a count negative on any day is refused. After sync, it is flagged and kept.

## Consequences

- Good: a week of notes on paper can be typed on Sunday.
- Good: two phones reach the same figures.
- Bad: figures of past days can change. The screen says so, and a closed batch keeps a copy of its first summary.
- Bad: an alert can appear about last week. It is shown as past.
- Bad: each calculation must accept records in any order, which needs its own test.

## Confirmation

- Calculation cases CC-B02, CC-B03, CC-B13b, CC-B13c, CC-B19, CC-B21 and CC-M18.
- The order test of [[FarmPulse - DD-004 Broiler Batches#8. Testing and rollout|DD-004 §8]]: same records, random order, same figures.
- Stories [[FP-135]] and [[FP-136]] are shown to the farmer before the pilot.

## Links

- Design: [[FarmPulse - DD-004 Broiler Batches#4.7 Records for an earlier day|DD-004 §4.7]], [[FarmPulse - DD-003 Offline Sync|DD-003]]
- [[FP-ADR-007 - Sync by change log and movements, never totals|ADR-007]] · [[FP-ADR-010 - Animal counts come from movements|ADR-010]]
