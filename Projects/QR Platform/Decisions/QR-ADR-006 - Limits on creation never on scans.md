---
type: adr
project: "[[QR Platform]]"
adr: "006"
status: accepted
date: 2026-11-04
deciders: [Aniki]
tags: [qr-platform, adr]
---
# ADR-006 · Limits on creation never on scans

**Status:** accepted · **Date:** 2026-11-04 · **Deciders:** Aniki · [[QR Platform - Decision Log|Decision log]]

## Context and problem

How do we protect the platform without breaking printed codes?

## Decision drivers

- Codes never break (G1)
- Abuse and cost control

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| Scan or redirect caps per code or account | Bounds cost | Breaks printed codes; the exact problem this project fixes |
| Limits on creation and edits only; scans throttled only for attack patterns per IP | Protects platform; printed codes safe | Popular codes cost more to serve (acceptable) |

## Decision

**Fair-use limits apply to creating and editing only.** Scans of valid codes are never capped; throttling only targets abusive traffic per IP or network.

## Consequences

- Good: The founding promise holds
- Bad: Cost scales with popularity; capacity plan watches it

## Confirmation

Integration test: an account at its limit still has working codes; no per-code limit exists in configuration.

## Links

[[QR Platform - DD-007 Trust and Safety|DD-007]] · [[QR Platform - DD-002 Redirect Service|DD-002]]
