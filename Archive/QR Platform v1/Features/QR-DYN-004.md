---
type: feature
project: '[[QR Platform]]'
id: DYN-004
feature: Redirect service
summary: Separate redirect host with cache fallback chain and system pages
phase: P2
order: 8
area: Dynamic QR
effort: L
impact: H
depends_on:
- '[[QR-DYN-003|DYN-003]]'
- '[[QR-FND-003|FND-003]]'
flags:
- Reliability
status: Planned
created: 2026-11-04
tags:
- qr-platform
- feature
---

# DYN-004 · Redirect service

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P0), option(P1), option(P2), option(P3), option(P4), option(P5), option(P6), option(P7), option(P8)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

Separate redirect host with cache fallback chain and system pages

## Acceptance criteria

- 302 redirect with `Cache-Control: private, no-store`; never 301
- Keeps redirecting recently scanned codes when Redis or PostgreSQL is down
- Paused, expired, blocked, deleted and unknown codes show the correct system page and status code
- p95 under 20 ms at the origin on a cache hit

## Depends on

- [[QR-DYN-003|DYN-003]] Short ID registry and route projection
- [[QR-FND-003|FND-003]] Infra repository and edge stack

## Unlocks

- [[QR-DYN-005|DYN-005]] Pause, schedule and expire
- [[QR-ANA-001|ANA-001]] Scan recording pipeline
- [[QR-PAGE-002|PAGE-002]] Page renderer
- [[QR-SEC-002|SEC-002]] Report link and admin queue
- [[QR-SEC-004|SEC-004]] Redirect load test

## Notes

- See [[QR Platform v1 - Technical Architecture Specification#6. Redirect service|TAS §6]] · [[QR-ADR-006 - Limits on creation never on scans|ADR-006]]
