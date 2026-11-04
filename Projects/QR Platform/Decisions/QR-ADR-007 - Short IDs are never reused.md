---
type: adr
project: "[[QR Platform]]"
adr: "007"
status: accepted
date: 2026-11-04
deciders: [Aniki]
tags: [qr-platform, adr]
---
# ADR-007 · Short IDs are never reused

**Status:** accepted · **Date:** 2026-11-04 · **Deciders:** Aniki · [[QR Platform - Decision Log|Decision log]]

## Context and problem

What happens to a short ID when its code or account is deleted?

## Decision drivers

- Printed material outlives accounts
- No personal data retained

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| Free the ID for reuse | Slightly fewer IDs used | Someone else's content appears on old printed codes |
| Tombstone forever | Old prints never point elsewhere | A tiny row per deleted ID |

## Decision

**Tombstone forever**, holding only the ID and dates.

## Consequences

- Good: Safety for old prints
- Bad: Negligible storage

## Confirmation

Allocation test: tombstoned IDs are never returned.

## Links

[[QR Platform - DD-002 Redirect Service|DD-002 §4.5]]
