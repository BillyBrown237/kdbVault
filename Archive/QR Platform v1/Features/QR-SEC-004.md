---
type: feature
project: '[[QR Platform]]'
id: SEC-004
feature: Redirect load test
summary: k6 load test on the VPS; set fair-use numbers from results
phase: P2
order: 21
area: Security
effort: S
impact: H
depends_on:
- '[[QR-DYN-004|DYN-004]]'
- '[[QR-SEC-003|SEC-003]]'
flags:
- Reliability
status: Planned
created: 2026-11-04
tags:
- qr-platform
- feature
---

# SEC-004 · Redirect load test

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P0), option(P1), option(P2), option(P3), option(P4), option(P5), option(P6), option(P7), option(P8)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

k6 load test on the VPS; set fair-use numbers from results

## Acceptance criteria

- Sustains at least 1,000 redirects per second with p95 under 20 ms at the origin
- Results and chosen limits recorded in the vault

## Depends on

- [[QR-DYN-004|DYN-004]] Redirect service
- [[QR-SEC-003|SEC-003]] Fair-use counters and auto-flags

## Unlocks

- Nothing yet

## Notes

- See [[QR Platform v1 - Technical Architecture Specification#1. Goals and constraints|TAS §1]]
