---
type: adr
project: "[[FarmPulse]]"
adr: "018"
status: accepted
date: 2027-01-01
deciders: [Aniki]
tags: [farmpulse, adr]
---
# ADR-018 · Roles per organization, with money hidden from workers

**Status:** accepted · **Date:** 2027-01-01 · **Deciders:** Aniki · [[FarmPulse - Decision Log|Decision log]]

## Context and problem

A farm is rarely one person. A wife runs the chickens, a nephew feeds the pigs, an agent types for a neighbour, a vet reads the health records. Each of them may do some things and see some things. The February 2026 document gave one role to each user, and its permission table let workers **read** expenses and sales, while its text said they must never see them.

How are rights given, and how is money really kept private?

## Decision drivers

- Workers never see money, not even by opening the phone's database (FR-006)
- The same person can be owner of one farm and worker on another
- Most farms have one person: rights must be invisible to them
- Large farms will need their own roles (FR-105)
- Help from the platform must not open a farmer's figures

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| **One role per membership, built from named permissions** | A person can have a different role in each organization. Ready-made roles are easy to explain. Large farms can later build their own | A little more to build than one role |
| One role per user (February 2026) | Simplest | An owner cannot also be a worker elsewhere, or an agent for several farmers |
| Rights chosen one by one for each person | Most flexible | A farmer would have to understand thirty switches. Mistakes open doors |

And for money:

| Option | Pros | Cons |
| --- | --- | --- |
| **Money is removed on the server before it is sent** | What is not on the phone cannot be read there | The server must know which fields are money. A change of role needs a fresh copy of the data |
| Money is hidden on the screen | Easy | Anyone who opens the phone's data sees everything |

## Decision

We choose **one role per membership, built from named permissions**, and **money is removed on the server before it is sent**. Roles per membership come from the July 2026 architecture. Hiding money from workers comes from the February 2026 text. Both are accepted.

- Ten ready-made roles: Owner, Manager, Worker, Agent, Vet, Accountant, Cooperative manager, Platform administrator, Support agent, Government analyst. The full table is in [[FarmPulse - DD-007 Identity, Tenancy and Access|DD-007]].
- The code checks permissions, never role names. Roles of large farms (M6) then need no change in the code.
- The list of fields a worker's phone may receive is explicit. A field that is not in the list is not sent.
- Figures that reveal money are money too: the profit, the lowest price, the value of feed given.
- A worker sees that 400 birds left the batch as sold, because the live count needs it. Never to whom, never at what price.
- A family member can hold a private activity in the same farm (FR-117, [[FP-255]]). Its money is hidden from everybody else, the owner included, with the same rule on the server. The rule comes from the July 2026 architecture.
- Platform administrators and support agents have no access to a farm's money. A support agent needs the owner's consent, limited in time and logged.

## Consequences

- Good: the promise to the farmer is true even if a worker's phone is opened with special tools.
- Good: one model serves a family and a company.
- Bad: each new field must be classed as money or not. A test fails when somebody forgets.
- Bad: when a role changes, the phone downloads its data again, and a phone that is offline keeps the old data until its next contact.
- Bad: a worker who sells at the farm gate cannot record the price. The owner completes the sale. Ask the pilot farmers if this is a problem.
- Bad: before M3 there is only the owner. In the pilot, whoever uses the phone sees the money.

## Confirmation

- [[FP-184]] reads the database of a worker's phone and finds no amount.
- Tests cover every role against every permission, and run on each change.
- [[FP-194]] shows that support sees nothing without consent.

## Links

- [[FarmPulse - DD-007 Identity, Tenancy and Access|DD-007]] · [[FarmPulse - DD-003 Offline Sync|DD-003]] · [[FP-ADR-008 - PostgreSQL with row-level security per organization|ADR-008]] · [[FP-183]] · [[FP-186]] · [[FP-191]]
