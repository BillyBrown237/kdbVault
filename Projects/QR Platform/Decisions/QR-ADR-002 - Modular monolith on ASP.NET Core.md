---
type: adr
project: "[[QR Platform]]"
adr: "002"
status: accepted
date: 2026-11-04
deciders: [Aniki]
tags: [qr-platform, adr]
---
# ADR-002 · Modular monolith on ASP.NET Core

**Status:** accepted · **Date:** 2026-11-04 · **Deciders:** Aniki · [[QR Platform - Decision Log|Decision log]]

## Context and problem

How should the backend be structured for one developer on one server, with hundreds of future features?

## Decision drivers

- Operational simplicity
- Memory on 8 GB
- Clear boundaries for long-term growth
- Independent failure of the redirect path

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| Microservices | Independent deploys and scaling | Network failure modes, many containers, high operational cost |
| Layered monolith | Simplest start | Boundaries erode; hard to split later |
| Modular monolith + separate redirect host | Simple deploys, enforced boundaries, redirect isolated | Requires discipline and architecture tests |

## Decision

**Modular monolith** with one schema and DbContext per module, communication through contracts and outbox events, and the redirect host as a separate process from the same solution.

## Consequences

- Good: One deploy for management features
- Good: Modules can be extracted later
- Bad: Boundary discipline needed

## Confirmation

Architecture tests (NetArchTest) fail the build on boundary violations.

## Links

[[QR Platform - DD-001 System Architecture|DD-001]]
