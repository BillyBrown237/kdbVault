---
type: adr
project: "[[QR Platform]]"
adr: "011"
status: accepted
date: 2026-11-04
deciders: [Aniki]
tags: [qr-platform, adr]
---
# ADR-011 · Automatic abuse thresholds

**Status:** accepted · **Date:** 2026-11-04 · **Deciders:** Aniki · [[QR Platform - Decision Log|Decision log]]

## Context and problem

How is abuse handled with one operator?

## Decision drivers

- Speed of response
- Operator time
- Fairness

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| Manual review of accounts | Accurate | Doesn't scale; slow |
| Rule-based scoring, enforcement ladder, appeal queue | Fast and scalable | Rules need tuning |

## Decision

**Rule-based detection and enforcement with an operator queue and appeals.**

## Consequences

- Good: Minutes to block, not days
- Bad: False positives possible; appeals mitigate

## Confirmation

Red-team exercise before M2; weekly abuse metrics.

## Links

[[QR Platform - DD-007 Trust and Safety|DD-007]]
