---
type: adr
project: "[[FarmPulse]]"
adr: "011"
status: proposed
date: 2027-01-01
deciders: [Aniki]
tags: [farmpulse, adr]
---
# ADR-011 · Sales and payments are separate records

**Status:** proposed · **Date:** 2027-01-01 · **Deciders:** Aniki · [[FarmPulse - Decision Log|Decision log]]

## Context and problem

One buyer takes 400 birds, another takes 150. "Some people pay cash while some people pay after reselling the chicken" ([[FarmPulse - Farmer Research|Farmer Research]], answer 3). The February 2026 design had a sale with a total and nothing about payment. How should FarmPulse record what was sold, and what was paid?

**Where the decision comes from.** Proposed by Claude on 2027-01-01, from that answer and from the July 2026 rule that money is append-only. **Waiting for Aniki.**

## Decision drivers

- Many sales per batch, each at its own price
- Payment later, in parts, sometimes after the batch is closed
- The farmer must see profit, cash and debts without mixing them
- Two phones can record payments without internet

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| **Separate sale and payment records** | Parts, delays and several methods are natural. Money owed is a simple subtraction. Payments add up when two phones sync | Two things to record. Solved by asking "paid now?" on the sale screen |
| A mark "paid or unpaid" on the sale | One record, very simple | Cannot hold a part payment or its date. Two phones overwrite each other |
| One account per buyer, without linking payments to sales | Close to a shop notebook | Nobody can say which batch is still unpaid, so the cash of a batch is unknown |

## Decision

We choose **Separate sale and payment records** because a debt is the difference between the two.

- A sale has zero, one or several payments. Its state is calculated: unpaid, partly paid, paid, written off.
- **Profit counts the sale on its day.** Cash received and money owed are always shown beside it.
- A debt that will not be paid is written off. This lowers profit and can be reversed if the buyer pays.
- Payments are accepted on closed batches.
- Nothing is overwritten: a mistake is voided and replaced, and payments follow the corrected sale.
- A sale has a unit: head first, kilogram for weighed animals, other units with later activities.

## Consequences

- Good: in the worked example, profit 510,000, cash 2,143,000 and 220,000 owed are three clear figures.
- Good: *Who owes me* is a list the notebook could not give.
- Bad: a farmer can take profit for cash. The three figures are never shown alone.
- Bad: a payment before the sale has no place yet. It is an open question for the farmer.

## Confirmation

- Calculation cases CC-M01 to CC-M11 in [[FarmPulse - DD-006 Sales, Payments and Profit#4.18 Calculation cases|DD-006 §4.18]].
- In the pilot, the farmer finds who owes him money without help ([[FP-169]]).

## Links

- Design: [[FarmPulse - DD-006 Sales, Payments and Profit|DD-006]]
- [[FP-ADR-022 - Licensed partners for money moved on behalf of others|ADR-022]]
- Stories: [[FP-154]], [[FP-156]], [[FP-157]]
