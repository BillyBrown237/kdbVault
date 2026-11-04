---
type: adr
project: "[[QR Platform]]"
adr: "017"
status: proposed
date: 2026-11-04
deciders: [Aniki]
tags: [qr-platform, adr]
---
# ADR-017 · PostgreSQL outbox and job queue

**Status:** proposed · **Date:** 2026-11-04 · **Deciders:** Aniki · [[QR Platform - Decision Log|Decision log]]

## Context and problem

How do modules exchange events and run background jobs?

## Decision drivers

- Memory budget
- Reliability
- Operational simplicity

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| RabbitMQ / Kafka | Mature messaging | Memory and operations |
| Hangfire | Scheduling UI, retries | Extra dependency; not needed yet |
| Outbox tables + SKIP LOCKED queue + Redis stream for scans | No new infrastructure | We maintain a small dispatcher |

## Decision

**Per-module outbox, a jobs table claimed with `FOR UPDATE SKIP LOCKED`, and a Redis stream for scan events.** No MediatR.

## Consequences

- Good: Zero extra containers
- Bad: Throughput ceiling far above our needs, but finite

## Confirmation

Outbox idempotency tests; stream lag SLO-6.

## Links

[[QR Platform - DD-001 System Architecture|DD-001 §7.1]]
