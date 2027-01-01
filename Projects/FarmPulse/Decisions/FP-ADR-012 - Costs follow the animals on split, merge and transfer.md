---
type: adr
project: "[[FarmPulse]]"
adr: "012"
status: proposed
date: 2027-01-01
deciders: [Aniki]
tags: [farmpulse, adr]
---
# ADR-012 · Costs follow the animals on split, merge and transfer

**Status:** proposed · **Date:** 2027-01-01 · **Deciders:** Aniki · [[FarmPulse - Decision Log|Decision log]]

## Context and problem

Animals move: a batch is divided between two houses, two small batches are joined, piglets are weaned into a fattening batch, a pig is chosen for breeding. The February 2026 design started the new batch at **zero cost**. The first batch then looked too expensive and the new one almost free. What should happen to the money already spent?

**Where the decision comes from.** Proposed by Claude on 2027-01-01. The February scope document already planned a proportional share for a later version. The first proposal shared the costs among the live animals only. It was rejected on the same day, during the writing of the design, because it is wrong once part of a batch is sold (see the options). **Waiting for Aniki.**

## Decision drivers

- The profit of each batch should be believable
- The total cost of the farm must not change because animals moved
- The rule must be explained in one sentence
- The result must not depend on the order in which records are typed or synced

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| **Same cost for every animal raised** | One sentence: each animal raised costs the same, sold or not. Same rule for split, merge, weaning and selection. Nothing is lost | Small and large animals of one batch take the same part. The exits before the move must be counted too |
| Share among the live animals only (first proposal, rejected) | One number less in the formula. Same result when nothing was sold | Wrong after a sale: the animals that move take too much. In the worked example, 205 of the 410 birds left would take 926,500, half of all costs: 4,520 per bird moved and 1,211 per bird that stays or was sold, instead of 1,910 for all |
| New batch at zero cost (February) | Nothing to calculate | False profit on both sides |
| Share by weight | Fairer when sizes differ | Needs a weighing at each move |
| The farmer types the amount | Free | An invented number, and a worker may not see money |

## Decision

We choose **Same cost for every animal raised**:

**cost that moves = animals moved / (live before the move + already sold, eaten at home or given away) x costs still in the batch**

- Example, nothing sold: 980 live, 500,000 spent, 196 moved: 100,000 goes with them.
- Example, after sales: 410 live, 550 sold, 10 eaten at home, 1,853,000 spent, 205 moved: 205 / 970, so 391,613 goes with them.
- Deaths and losses are not in the formula. Their cost is spread over the animals that were raised.
- Costs already moved out are no longer in the batch, so a second move is right too.
- A merge moves the cost of all live animals. If part of the emptied batch was sold before, that part of the cost stays with its sales.
- The amount is rounded to whole francs, and the rest stays in the first batch.
- It is calculated from event dates. A cost entered late but dated before the move is shared too.
- A running waiting period follows the animals in the same way.

## Consequences

- Good: the profit of the farm is exact, whatever moves.
- Good: a pig chosen for breeding starts with its real cost.
- Good: birds sold before a split and birds sold after it have the same cost, so the two batches can be compared.
- Bad: sales stay with the batch that made them. After a split, the lowest price is 202 in the first batch of the example and 1,911 in the new one, instead of 1,057 for all. Each is right for its own batch.
- Bad: feed eaten after a sale is also shared with the animals already sold, because the rule uses one average for the whole batch.
- Bad: a late cost can change two batches at once. Both show "changed".

## Confirmation

- Calculation cases CC-B14 to CC-B19, CC-B34 and CC-B35 in [[FarmPulse - DD-004 Broiler Batches#4.17 Calculation cases|DD-004 §4.17]] and CC-P06 to CC-P12, CC-P16 and CC-P17 in [[FarmPulse - DD-005 Pig Breeding and Litters#4.13 Calculation cases|DD-005 §4.13]]. CC-M24 in [[FarmPulse - DD-006 Sales, Payments and Profit#4.18 Calculation cases|DD-006 §4.18]] proves the profit of both parts.
- A test with random costs, sales, deaths and moves proves that the total cost and the total profit of the farm never change.

## Links

- Design: [[FarmPulse - DD-004 Broiler Batches#4.9 Split, merge and move|DD-004 §4.9]], [[FarmPulse - DD-005 Pig Breeding and Litters#4.9 Moves and their cost|DD-005 §4.9]]
- [[FP-ADR-009 - Isolation group instead of a split for sick animals|ADR-009]]: sick birds are not a split
- Stories: [[FP-138]], [[FP-172]]
