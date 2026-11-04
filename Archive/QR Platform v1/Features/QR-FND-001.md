---
type: feature
project: '[[QR Platform]]'
id: FND-001
feature: Backend repository and solution
summary: qr-platform-backend with hosts, building blocks, empty modules and architecture tests
phase: P0
order: 1
area: Foundations
effort: M
impact: H
depends_on: []
flags: []
status: Planned
created: 2026-11-04
tags:
- qr-platform
- feature
---

# FND-001 · Backend repository and solution

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P0), option(P1), option(P2), option(P3), option(P4), option(P5), option(P6), option(P7), option(P8)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

qr-platform-backend with hosts, building blocks, empty modules and architecture tests

## Acceptance criteria

- Solution builds with Api, Redirect, Worker and Migrator hosts, SharedKernel, Infrastructure, Rendering and the nine module folders
- Each module has Contracts, core and Infrastructure projects
- Architecture tests fail if a module references another module's internals
- `compose.dev.yaml` starts PostgreSQL and Redis locally with one command

## Depends on

- Nothing

## Unlocks

- [[QR-FND-004|FND-004]] Database schemas and migrator
- [[QR-FND-005|FND-005]] Logging, health checks and errors
- [[QR-FND-007|FND-007]] Backend CI/CD

## Notes

- See [[QR Platform v1 - Technical Architecture Specification#3.1 Backend repository|TAS §3.1]] · [[QR Platform v1 - Technical Architecture Specification#3.4 Inside a module|TAS §3.4]] · [[QR-ADR-019 - Separate repositories and Docker stacks for frontend and backend|ADR-019]]
