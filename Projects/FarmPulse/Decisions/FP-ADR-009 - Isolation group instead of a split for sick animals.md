---
type: adr
project: "[[FarmPulse]]"
adr: "009"
status: proposed
date: 2027-01-01
deciders: [Aniki]
tags: [farmpulse, adr]
---
# ADR-009 · Isolation group instead of a split for sick animals

**Status:** proposed · **Date:** 2027-01-01 · **Deciders:** Aniki · [[FarmPulse - Decision Log|Decision log]]

## Context and problem

When birds are sick, the farmer separates them, treats them, and puts the healed ones back. The February 2026 design used a *split* for this: a new batch, starting at zero cost, that could not easily come back. How should FarmPulse record sick animals kept apart?

**Where the decision comes from.** Proposed by Claude on 2027-01-01, from the words of Aniki's father: "if some are sick they are separated but once they are healed they are put back in the batch, and their cost is calculated same time with the batch" ([[FarmPulse - Farmer Research|Farmer Research]], answer 1). **Waiting for Aniki.**

## Decision drivers

- The farmer sees one batch, with one cost
- Healed birds come back, several times if needed
- Medicine given to sick birds belongs to the batch
- The waiting period after medicine must be known for the birds treated

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| **Isolation group inside the batch** | Matches what the farmer does and says. Cost never moves. Live count stays one number, with the isolated birds shown apart. Treatments can target the group only | A batch can have several groups, so each count is checked per group too |
| Split into a new batch, then merge back | Reuses split and merge | Creates false batches, moves costs back and forth, and breaks the age, death rate and comparison of both |
| A note "20 birds sick" on the batch | Simplest | Nobody knows how many are still apart, and the waiting period cannot be followed |

## Decision

We choose **Isolation group inside the batch** because it is the farmer's own description.

- Birds move in and out with `isolate` and `return` movements that do not change the live count of the batch.
- They leave the group by returning, dying, or any other exit.
- Deaths in isolation count for the batch and for the death alert.
- All costs stay with the batch.

## Consequences

- Good: "980 live, 12 isolated" is always visible.
- Good: the cost and profit of the batch need no correction after an illness.
- Bad: the farmer must record the return, or the app keeps showing them apart. The app asks after the treatment ends.
- Bad: splitting for other reasons, such as another house, stays a different action. The two words must be clear on screen.

## Confirmation

- [[FP-166]]: the rule is read to the farmer with an example of 20 birds.
- Calculation cases CC-B05, CC-B08 and CC-B09 in [[FarmPulse - DD-004 Broiler Batches#4.17 Calculation cases|DD-004 §4.17]].
- During the pilot, no farmer should create a batch named "sick".

## Links

- Design: [[FarmPulse - DD-004 Broiler Batches#4.6 Isolation|DD-004 §4.6]]
- [[FP-ADR-012 - Costs follow the animals on split, merge and transfer|ADR-012]] · [[FP-ADR-015 - Waiting period set per medicine and applied to the whole batch|ADR-015]]
- Story: [[FP-134]]
