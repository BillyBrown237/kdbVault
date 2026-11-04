---
type: adr
project: "[[QR Platform]]"
adr: "008"
status: accepted
date: 2026-11-04
deciders: [Aniki]
tags: [qr-platform, adr]
---
# ADR-008 · Account deletion clears everything

**Status:** accepted · **Date:** 2026-11-04 · **Deciders:** Aniki · [[QR Platform - Decision Log|Decision log]]

## Context and problem

What should deleting an account do to its data and printed codes?

## Decision drivers

- Privacy promise
- Predictability for scanners

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| Soft delete with grace period | Undo possible | Data kept after the user asked to leave |
| Keep codes redirecting after deletion | Prints keep working | Data kept; nobody can maintain or stop them |
| Delete everything; neutral page; tombstones | Clean exit; safe prints | Prints stop working (user is warned) |

## Decision

**Delete everything immediately after re-authentication**, show a neutral 410 page for former codes, offer export first and show how many active codes will stop.

## Consequences

- Good: Honest, simple promise
- Bad: Users who delete by mistake lose data

## Confirmation

Nightly verification that no rows remain for deleted users.

## Links

[[QR Platform - DD-005 Identity and Access|DD-005 §3.5]]
