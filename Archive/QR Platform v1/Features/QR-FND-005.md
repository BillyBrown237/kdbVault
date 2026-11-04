---
type: feature
project: '[[QR Platform]]'
id: FND-005
feature: Logging, health checks and errors
summary: Serilog JSON logs, correlation ids, /health endpoints, RFC 9457 problem details
phase: P0
order: 5
area: Foundations
effort: S
impact: M
depends_on:
- '[[QR-FND-001|FND-001]]'
flags: []
status: Planned
created: 2026-11-04
tags:
- qr-platform
- feature
---

# FND-005 · Logging, health checks and errors

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P0), option(P1), option(P2), option(P3), option(P4), option(P5), option(P6), option(P7), option(P8)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

Serilog JSON logs, correlation ids, /health endpoints, RFC 9457 problem details

## Acceptance criteria

- Api, Redirect and Worker log structured JSON to stdout with a correlation id
- `/health/live` and `/health/ready` report database and Redis status
- Unhandled errors return `application/problem+json` with a stable `code`, never a stack trace

## Depends on

- [[QR-FND-001|FND-001]] Backend repository and solution

## Unlocks

- [[QR-PLT-001|PLT-001]] Usage beacons

## Notes

- See [[QR Platform v1 - Technical Architecture Specification#17. Observability|TAS §17]] · [[QR Platform v1 - Technical Architecture Specification#10. API conventions|TAS §10]]
