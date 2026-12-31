---
type: adr
project: "[[Social Proof Platform]]"
adr: "SPP-ADR-008"
status: accepted
owner: Aniki
created: 2026-12-29
updated: 2026-12-29
tags: [social-proof-platform, adr]
---
# SPP-ADR-008: Background work through a database outbox

**Status:** Accepted 2026-12-29 · Back to [[Social Proof Platform - Decision Log|Decision Log]]

## Context
Approving a testimonial must reliably update snapshots and send email, even if a process crashes in between.

## Options considered

| Option | For | Against |
| --- | --- | --- |
| A. Outbox table in PostgreSQL read by a worker | Saved in the same transaction as the change; nothing new to run | Throughput limited by the database, which is ample here |
| B. A message broker | Scales further | Another system to run and secure |
| C. Do it inside the request | Simplest | A crash or slow supplier loses or blocks work |

## Decision
**A.** Jobs may run twice, so every handler must be safe to repeat. A periodic check rebuilds any snapshot that is out of date.

## Consequences
- Failed jobs retry with growing delays, then raise an alert
- Move to a broker only if measured load requires it
