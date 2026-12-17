---
type: adr
project: "[[Orbit]]"
adr: "001"
status: proposed
date: 2026-11-14
deciders: [Aniki]
tags: [orbit, adr]
---
# ADR-001 · Every feature free, no paid tiers, no ads

**Status:** proposed · **Date:** 2026-11-14 · **Deciders:** Aniki · [[Orbit - Decision Log|Decision log]]

## Context and problem

Products in this space keep a free plan and sell the rest (checked examples in [[Orbit - Brief Review]] §5). The brief states Aniki's philosophy: tools people can use without paying to unlock functionality, as with his QR code platform. How is Orbit priced?

## Decision drivers

- Aniki's stated philosophy: no paying to unlock functionality
- A local extension has no running cost
- Later capabilities (cloud sync, hosted archiving, AI services) do cost money

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| A. All features free, no Pro version, no ads | Matches the philosophy; simple; clear difference from competitors | No revenue; costly capabilities need another answer |
| B. Free core with paid extras | Funds hosted services | Contradicts the brief's first non-negotiable rule |
| C. Free, funded by advertising | Revenue without charging | Contradicts "no advertisements"; needs tracking |

## Decision

Proposed: **A. All features free, no Pro version, no ads.** It is the brief's first two non-negotiable rules. Capabilities with a running cost are designed so they do not create one for the project (local processing, the user's own storage or API keys), and no hosted service is added before its funding is decided in a new ADR.

## Consequences

- Good: no billing, licensing or plan logic anywhere in the product.
- Bad: the project earns nothing; hosted sync for the public has no funding answer yet ([[Orbit - Risk Register]] R6).

## Confirmation

Reviewed whenever a capability with a monthly cost is proposed. Waiting for Aniki to accept.

## Links

- [[Orbit - PRD]] G2 · [[Orbit - Brief Review]] §4.4
