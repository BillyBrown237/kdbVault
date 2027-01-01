---
type: adr
project: "[[FarmPulse]]"
adr: "024"
status: accepted
date: 2027-01-01
deciders: [Aniki]
tags: [farmpulse, adr]
---
# ADR-024 · Fixed rights for a manager, extra rights from the owner

**Status:** accepted · **Date:** 2027-01-01 · **Deciders:** Aniki · [[FarmPulse - Decision Log|Decision log]]

## Context and problem

A Manager runs the daily work of a farm for its owner. How much may this person see and do? Farms differ: one owner trusts a brother with all the money, another wants a hired manager to see only the animals. The first draft of the design let every Manager see money, unless the owner closed it.

On 2027-01-01 Aniki answered: the farm manager has a definite list of rights, and the owner can then give more, so that a manager can have a wide range of capabilities.

## Decision drivers

- The owner decides who sees money, and nobody sees it by accident
- A farmer must understand the screen without help
- One trusted person must be able to run almost everything
- What a person may not see is never sent to their phone (FR-006)

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| **Fixed list, plus extra rights given by the owner** | Safe at the start. A few switches in simple words. Goes from "animals only" to "almost everything" | One more screen. A manager who sells cannot type the sale until the owner gives the right |
| Manager sees money unless the owner closes it (first draft) | Nothing to do for a trusted manager | An owner who forgets has already shown the profit |
| Two roles: Manager, and Manager with money | Very simple | Too rigid: recording sales, paying workers and planning budgets are different kinds of trust |
| Free choice of every right, for everybody | Most flexible | About thirty switches. Rejected in [[FP-ADR-018 - Roles per organization, with money hidden from workers\|ADR-018]]. It comes in M6 for large farms (FR-105) |

## Decision

We choose **Fixed list, plus extra rights given by the owner**. Decided by Aniki on 2027-01-01. The principle is Aniki's. The exact lists below are Claude's proposal, and Aniki can change them.

**What every Manager can do:** farms and houses, batches, deaths, feed given, weights, isolation, treatments, medicine settings, stock in quantities, tasks, days worked by each worker, accidents, farm settings, and the history of who did what. All of it without any amount.

**What the owner can add, one by one:**

| Extra right | It opens | It needs |
| --- | --- | --- |
| See money | Costs, prices, sales, payments, debts, profit, cash boxes: to read | Nothing |
| Record money | Purchases, expenses, sales and payments: to add and correct | See money |
| Pay workers | The pay of each worker | See money |
| Export money | Receipts and exports with amounts | See money |
| Budgets | Plans and budgets with amounts | See money |
| Manage workers | Invite and remove people with the role Worker | Nothing |

**What stays with the owner, always:** give or remove rights, name an owner or a manager, the subscription, the full export, deletion, consents, grants, support access. The private activity of another person stays closed too.

- An extra right belongs to one membership and to chosen farms. The same person can have it on one farm and not on another.
- A Manager cannot give a right to someone else.
- Giving or removing one is written in the audit log.
- This adds to [[FP-ADR-018 - Roles per organization, with money hidden from workers|ADR-018]] and changes nothing in it: one role for each membership, and money removed on the server. Only the role Manager accepts extra rights in M3.

## Consequences

- Good: a new manager never sees money by surprise.
- Good: the code already checks permissions and not role names, so an extra right is one more permission.
- Bad: when a right is removed, a phone that is offline keeps the old data until its next contact. The screen says so.
- Bad: without "Record money", a manager who buys feed records the kilograms, and the owner adds the price later.
- Bad: each extra right multiplies the cases to test.

## Confirmation

- [[FP-258]]: the database of a manager's phone holds no amount at the start, holds them after "See money" is given, and none after it is removed.
- Ask the first farms with a manager in M3 if the six rights are the right ones, and if a word is unclear.

## Links

- [[FarmPulse - DD-007 Identity, Tenancy and Access|DD-007]] · [[FP-183]] · [[FP-184]] · [[FP-258]]
