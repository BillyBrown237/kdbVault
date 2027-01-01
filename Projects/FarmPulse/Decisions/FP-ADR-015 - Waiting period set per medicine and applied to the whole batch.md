---
type: adr
project: "[[FarmPulse]]"
adr: "015"
status: proposed
date: 2027-01-01
deciders: [Aniki]
tags: [farmpulse, adr]
---
# ADR-015 · Waiting period set per medicine and applied to the whole batch

**Status:** proposed · **Date:** 2027-01-01 · **Deciders:** Aniki · [[FarmPulse - Decision Log|Decision log]]

## Context and problem

After a medicine, an animal must not be sold or eaten for some time. The February 2026 documents did not mention it. Aniki's father says: "it should be something that is configurable, some medicine take longer in the system some take shorter" ([[FarmPulse - Farmer Research|Farmer Research]], answer 5). Where does the number of days come from, and to which birds does it apply once treated birds are back among the others?

**Where the decision comes from.** That the period is configurable was said by Aniki and his father: this part is final. Applying it to the whole batch after a return is proposed by Claude on 2027-01-01. **Waiting for Aniki.**

## Decision drivers

- Safety of the people who eat the animal
- Never give a veterinary number without a source
- Once mixed, treated birds may not be recognizable
- The farmer decides about his farm; the app informs him

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| **Days per medicine, whole batch waits after a return** | Safe when birds cannot be told apart. One date for the batch, easy to read | A few treated birds can delay the sale of a thousand |
| Days per medicine, only the treated birds wait | Sells sooner | Needs a mark on each treated bird, and trust that the right ones are taken |
| One fixed number of days for everything | Simplest | Wrong for most medicines, against the farmer's words |
| Block the sale until the date | Strongest protection | The farmer would record the sale elsewhere, and the record would be lost |

## Decision

We choose **Days per medicine, whole batch waits after a return**.

- Waiting days belong to a medicine, for one species and one product. Meat comes first. Eggs and milk get their own number with their activities. Fish need degree-days, which is new code in [[FP-219]].
- The number comes from the product label or a vet, and its source is stored. **It never comes from AI.** An unknown number is shown as unknown, not as zero.
- The number used is copied into the treatment.
- **Safe-to-sell date** = the latest (last dose + waiting days) among the treatments that concern the birds.
- Treated birds still in isolation do not restrict the others. When they return before their date, the whole batch waits.
- The period follows birds that are split, merged or moved.
- Before the date, the app **warns** on sale, home use and birds given away. The farmer may continue, and it is recorded.

## Consequences

- Good: no treated bird leaves the farm without the farmer knowing it.
- Good: a useful habit appears: keep treated birds apart until their date, and the batch stays free to sell.
- Bad: the first days are slower, because each medicine needs its number typed from the label.
- Bad: a warning can be ignored. Blocking would only hide the truth.
- Bad: if the farmer can recognize treated birds, the rule is stricter than needed. Open question 3 in DD-004.

## Confirmation

- [[FP-166]]: ask the farmer whether he can still tell which birds were treated. If yes, the second option comes back as a choice.
- Calculation cases CC-B08 to CC-B12 in [[FarmPulse - DD-004 Broiler Batches#4.17 Calculation cases|DD-004 §4.17]].
- A vet reads the medicine list before the pilot.

## Links

- Design: [[FarmPulse - DD-004 Broiler Batches#4.13 Waiting period and safe-to-sell date|DD-004 §4.13]], [[FarmPulse - DD-002 Production Engine and Packs#4.11 What a pack cannot do|DD-002 §4.11]]
- [[FP-ADR-009 - Isolation group instead of a split for sick animals|ADR-009]]
- Stories: [[FP-150]], [[FP-151]], [[FP-152]]
