---
type: adr
project: "[[QR Platform]]"
adr: "001"
status: accepted
date: 2026-11-04
deciders: [Aniki]
tags: [qr-platform, adr]
---
# ADR-001 · Proprietary, free-to-use platform

**Status:** accepted · **Date:** 2026-11-04 · **Deciders:** Aniki · [[QR Platform - Decision Log|Decision log]]

## Context and problem

The platform is free for everyone. Should the code also be open source?

## Decision drivers

- Trust that the free promise is real
- Protection against a paid clone built on our work
- Security exposure
- Maintenance load for one person

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| Open source (AGPL) | Strongest proof of permanence; community contributions | Clones possible; attackers read the code; issue and PR load |
| Proprietary, free to use | Control over quality and direction; no clone risk | Trust must come from other commitments |
| Open-source only the QR engine | Visibility and goodwill without exposing the platform | Some maintenance of a public package |

## Decision

**Proprietary, free to use**, with publishing the QR engine as a later option. Trust comes from public commitments: codes never break because of plans, full export, own domains, published finances.

## Consequences

- Good: Full control of security and direction
- Good: No funding a competitor
- Bad: Less community help
- Bad: Must earn trust through behavior

## Confirmation

Revisit after M2 has users; the PR/FAQ's trust assumption is tested by M1→M2 conversion.

## Links

[[QR Platform - PRFAQ|PR/FAQ]]
