---
type: adr
project: "[[QR Platform]]"
adr: "018"
status: superseded
date: 2026-11-04
deciders: [Aniki]
tags: [qr-platform, adr]
---
# ADR-018 · Single monorepo

**Status:** superseded · **Date:** 2026-11-04 · **Deciders:** Aniki · Superseded by [[QR-ADR-019 - Separate repositories and Docker stacks for frontend and backend|ADR-019]] · [[QR Platform - Decision Log|Decision log]]

## Context and problem

One repository for backend, frontend and deployment?

## Decision drivers

- Change coordination
- Isolation

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| Monorepo | Atomic cross-cutting changes | Coupled deploys and failures |
| Separate repositories | Isolation | Contracts needed |

## Decision

Proposed a monorepo; **superseded by [[QR-ADR-019 - Separate repositories and Docker stacks for frontend and backend|ADR-019]]**.

## Consequences




## Confirmation

—

## Links

—
