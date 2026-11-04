---
type: feature
project: '[[QR Platform]]'
id: DYN-003
feature: Short ID registry and route projection
summary: Routing module: permanent short IDs, tombstones, route table and Redis cache
phase: P2
order: 7
area: Dynamic QR
effort: L
impact: H
depends_on:
- '[[QR-FND-004|FND-004]]'
flags:
- Reliability
status: Planned
created: 2026-11-04
tags:
- qr-platform
- feature
---

# DYN-003 · Short ID registry and route projection

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P0), option(P1), option(P2), option(P3), option(P4), option(P5), option(P6), option(P7), option(P8)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

Routing module: permanent short IDs, tombstones, route table and Redis cache

## Acceptance criteria

- 7-character random IDs; inserts never reuse a live or tombstoned ID
- Every route change increments its version, updates Redis and publishes an invalidation
- Custom slugs are validated against reserved words

## Depends on

- [[QR-FND-004|FND-004]] Database schemas and migrator

## Unlocks

- [[QR-DYN-004|DYN-004]] Redirect service
- [[QR-DYN-002|DYN-002]] Dynamic codes
- [[QR-PAGE-001|PAGE-001]] Link-in-bio editor
- [[QR-ACC-006|ACC-006]] Account deletion

## Notes

- See [[QR Platform v1 - Technical Architecture Specification#5.3 Short ID generation|TAS §5.3]] · [[QR Platform v1 - Technical Architecture Specification#12. Redis usage|TAS §12]] · [[QR-ADR-007 - Short IDs are never reused|ADR-007]]
