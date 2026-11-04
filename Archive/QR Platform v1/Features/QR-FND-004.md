---
type: feature
project: '[[QR Platform]]'
id: FND-004
feature: Database schemas and migrator
summary: One schema per module, EF Core migrations as a bundle, outbox and inbox tables
phase: P0
order: 4
area: Foundations
effort: M
impact: H
depends_on:
- '[[QR-FND-001|FND-001]]'
flags: []
status: Planned
created: 2026-11-04
tags:
- qr-platform
- feature
---

# FND-004 · Database schemas and migrator

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P0), option(P1), option(P2), option(P3), option(P4), option(P5), option(P6), option(P7), option(P8)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

One schema per module, EF Core migrations as a bundle, outbox and inbox tables

## Acceptance criteria

- Each module owns a DbContext mapped to its own schema
- The migrator container applies pending migrations and exits non-zero on failure
- Every module has `outbox_messages` and `inbox_messages`; the worker's dispatcher delivers a test event exactly once to an idempotent handler
- UUID v7 keys and snake_case naming are configured by default

## Depends on

- [[QR-FND-001|FND-001]] Backend repository and solution

## Unlocks

- [[QR-FND-007|FND-007]] Backend CI/CD
- [[QR-FND-009|FND-009]] Backups and restore drill
- [[QR-PLT-001|PLT-001]] Usage beacons
- [[QR-ACC-001|ACC-001]] Registration and login
- [[QR-DYN-003|DYN-003]] Short ID registry and route projection
- [[QR-ANA-001|ANA-001]] Scan recording pipeline

## Notes

- See [[QR Platform v1 - Technical Architecture Specification#5. Data model|TAS §5]] · [[QR Platform v1 - Technical Architecture Specification#8. Background processing|TAS §8]] · [[QR-ADR-017 - PostgreSQL outbox and job queue|ADR-017]]
