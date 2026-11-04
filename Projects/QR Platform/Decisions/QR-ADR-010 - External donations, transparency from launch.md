---
type: adr
project: "[[QR Platform]]"
adr: "010"
status: accepted
date: 2026-11-04
deciders: [Aniki]
tags: [qr-platform, adr]
---
# ADR-010 · External donations, transparency from launch

**Status:** accepted · **Date:** 2026-11-04 · **Deciders:** Aniki · [[QR Platform - Decision Log|Decision log]]

## Context and problem

How is the platform funded, and when do funding pages ship?

## Decision drivers

- No payment handling on the platform
- Early sustainability signal

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| Process donations in-platform | Integrated experience | PCI scope, fraud, legal work |
| External services, pages from M1 | No payment data; early signal | Payout support from Cameroon to confirm |

## Decision

**External donation services (Buy Me a Coffee, Selar); Support and costs pages ship in M1.** Donations never unlock features.

## Consequences

- Good: Zero payment risk
- Bad: Dependence on third-party payout support

## Confirmation

Payout test before M1 launch (PRD Q2).

## Links

[[QR Platform - PRD|PRD FR-013, FR-014]]
