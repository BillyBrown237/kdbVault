---
type: adr
project: "[[FarmPulse]]"
adr: "002"
status: accepted
date: 2027-01-01
deciders: [Aniki]
tags: [farmpulse, adr]
---
# ADR-002 · Modular monolith on .NET 11

**Status:** accepted · **Date:** 2027-01-01 · **Deciders:** Aniki · [[FarmPulse - Decision Log|Decision log]]

## Context and problem

The backend will hold every rule of the platform: about thirty modules by M7, built by one person. Two things must be chosen: how the backend is cut into pieces, and on which version of .NET it runs.

Both 2026 documents chose .NET 8. Support for .NET 8 ended on 2026-11-10 ([.NET blog](https://devblogs.microsoft.com/dotnet/dotnet-8-9-end-of-support/), read 2027-01-01).

## Decision drivers

- One person deploys, watches and repairs everything
- Modules arrive over years, so their borders must hold without anybody remembering them
- A sale touches the animal count and the money at the same moment: both are saved, or neither
- It must be possible to take one module out later if it needs its own server

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| **Modular monolith on .NET 11** | One application to deploy. One database transaction can cover two modules. Borders checked by the build. A module can become a service later | Borders need discipline. A serious fault in one module can stop all of them |
| Modular monolith on .NET 10 | Same, on the version marked as long-term support | Aniki chose 11. Support ends in the same month as .NET 11, so nothing is gained |
| One layered application: controllers, services, repositories (February 2026) | Quickest start, known pattern | No borders. With thirty areas, everything ends up calling everything |
| Microservices | Each part deployed and scaled alone | Many applications to run, network failures between them, no common transaction. Far too much for one person |

## Decision

We choose a **modular monolith on .NET 11**.

- **.NET 11** was decided by Aniki on 2027-01-01: "and .net11 is what we will use".
- **The modular monolith** comes from Aniki's July 2026 architecture, which is kept on this point.

Rules:

- One solution. Each module has two projects: its implementation, which is internal, and its contract, which others may use.
- Each module owns one PostgreSQL schema and one EF Core context. No module reads another module's tables.
- Modules talk through contracts, or through saved events ([[FP-ADR-019 - Background work through a database outbox|ADR-019]]).
- An operation that must be all or nothing, such as a sale, may use one database transaction across two modules. Each module still writes only its own tables.
- Two programs run from the same code: the API and the worker for background jobs.
- No MediatR, no AutoMapper: the [[Engineering Standards]] exclude them. July had planned MediatR.

## Consequences

- Good: one thing to deploy and one thing to put back when a release fails.
- Good: sync and the phone can rely on real transactions.
- Good: a module that needs its own server can leave, because its contract and its events already exist.
- Bad: .NET 11 is supported for two years, until November 2028 ([.NET blog](https://devblogs.microsoft.com/dotnet/?p=61205), read 2027-01-01). An upgrade must be planned before that date, and .NET 10 would have had the same limit.
- Bad: two projects per module is more files at the start.
- Bad: a memory leak or an endless loop in one module affects all. Limits per container and a separate worker reduce this.

## Confirmation

- Architecture tests fail the build when a module uses the inside of another ([[FP-101]], [[FP-103]], NFR-026).
- Before November 2028: move to the next supported version. Put it in the [[FarmPulse - Roadmap]] when its dates are known.
- Reconsider the single application when one module alone needs more machines than the others together. The order of extraction is in [[FarmPulse - DD-001 System Architecture|DD-001]].

## Links

- [[FarmPulse - DD-001 System Architecture|DD-001]] · [[FP-ADR-008 - PostgreSQL with row-level security per organization|ADR-008]] · [[FP-ADR-019 - Background work through a database outbox|ADR-019]] · [[FarmPulse - Engineering Notes]]
- The same choice in another project: [[QR-ADR-002 - Modular monolith on ASP.NET Core|QR-ADR-002]]
