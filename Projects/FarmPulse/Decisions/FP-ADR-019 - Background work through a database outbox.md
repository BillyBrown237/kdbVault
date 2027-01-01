---
type: adr
project: "[[FarmPulse]]"
adr: "019"
status: proposed
date: 2027-01-01
deciders: [Aniki]
tags: [farmpulse, adr]
---
# ADR-019 · Background work through a database outbox

**Status:** proposed · **Date:** 2027-01-01 · **Deciders:** Aniki · [[FarmPulse - Decision Log|Decision log]]

## Context and problem

Some work must happen after a record is saved, but not while the farmer waits: send an SMS, prepare an export, ask the payment provider for a status, build a summary. If the server stops between saving and sending, nothing may be lost.

July 2026 planned MediatR for events and Hangfire for jobs. Neither fits the [[Engineering Standards]] any more:

- MediatR is named there as a library to avoid, because of its commercial licence.
- Hangfire.Core uses the LGPL v3, or a commercial licence ([Hangfire](https://www.hangfire.io/licenses.html), read 2027-01-01). Neither is in the allowed list.

## Decision drivers

- An event exists only if the record exists, and the other way round
- Nothing new to install, watch and back up
- Repeating a job must be harmless
- One person must be able to see what is stuck, and why

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| **Outbox and job tables in PostgreSQL, read by a worker** | Record and event are saved in the same transaction. No new server. Backed up with the data. Visible with a query | We write and test the small engine that runs the jobs. Uses the database a little |
| Hangfire on PostgreSQL | Ready-made, with retries and a screen | Needs an exception to the licence rule. The outbox is still needed beside it |
| Message broker such as RabbitMQ | Very high volume, several consumers | One more server to run. The outbox is still needed to avoid losing events |
| A timer inside the API (February 2026) | Very simple | No retry, no trace. Two API servers would do the work twice |

## Decision

Claude proposes **outbox and job tables in PostgreSQL, read by a worker**. It waits for Aniki's agreement.

- Saving a record and saving its events is one transaction.
- The worker turns each event into one job per reaction. A job is claimed by one worker at a time, with a row lock that other workers skip.
- A failed job is tried again after a growing delay. After the last try it stays visible as failed, and an alert is sent.
- Each job has a key, so that running it twice gives the same result.
- Jobs at a fixed hour, such as the daily summary, are rows in the same table.
- Every job carries its organization, and row-level security applies to it like to a request.
- Code that must be right immediately does not use events. The live count and the money of a sale are saved together, in the same transaction.

## Consequences

- Good: a crash delays the work and never loses it.
- Good: one backup holds the records and the work that is waiting.
- Good: if the volume grows one day, the outbox can feed a broker and the modules do not change.
- Bad: we maintain the job runner. It is small, but it must be tested with care: two workers, a crash in the middle, a slow job.
- Bad: no ready-made screen. A simple page in the web console shows waiting and failed jobs from M3; before that, a query does.
- Bad: a message to the outside, such as an SMS, can be sent twice if the worker stops at the wrong moment.

## Confirmation

- A test stops the worker in the middle of each kind of job, and checks that the result appears once.
- The age of the oldest waiting job is measured and triggers an alert ([[FP-105]]).
- Review if the oldest job is often more than 5 minutes late while the database is not busy.

**If Aniki prefers Hangfire:** refuse this ADR, and add an exception for the LGPL to a new one. The modules would not change, only the job runner.

## Links

- [[FarmPulse - DD-001 System Architecture|DD-001]] · [[FP-ADR-002 - Modular monolith on .NET 11|ADR-002]] · [[Engineering Standards]]
- The same idea in other projects: [[QR-ADR-017 - PostgreSQL outbox and job queue|QR-ADR-017]]
