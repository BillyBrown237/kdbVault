---
type: adr
project: "[[QR Platform]]"
adr: "005"
status: accepted
date: 2026-11-04
deciders: [Aniki]
tags: [qr-platform, adr]
---
# ADR-005 · Accounts for persistence, not access

**Status:** accepted · **Date:** 2026-11-04 · **Deciders:** Aniki · [[QR Platform - Decision Log|Decision log]]

## Context and problem

When should people need an account?

## Decision drivers

- Low friction for first use
- Ownership of persistent resources
- Abuse control

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| Account for everything | Simple model | Kills first-use conversion; competitors' worst habit |
| Account only for persistence | Tools free and instant; ownership where needed | Two user modes to design |

## Decision

**No account for public tools; an account for anything saved, owned or managed later.**

## Consequences

- Good: Instant value for visitors
- Bad: Anonymous usage can't be attributed (by design)

## Confirmation

J1 works end to end without any server call except anonymous counters.

## Links

[[QR Platform - PRD|PRD §5]] · [[QR Platform - DD-005 Identity and Access|DD-005]]
