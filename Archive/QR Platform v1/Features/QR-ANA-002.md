---
type: feature
project: '[[QR Platform]]'
id: ANA-002
feature: Code analytics dashboard
summary: Scans over time, daily uniques, country, device, OS, browser, CSV export
phase: P2
order: 13
area: Analytics
effort: M
impact: H
depends_on:
- '[[QR-ANA-001|ANA-001]]'
- '[[QR-DSH-001|DSH-001]]'
flags: []
status: Planned
created: 2026-11-04
tags:
- qr-platform
- feature
---

# ANA-002 · Code analytics dashboard

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P0), option(P1), option(P2), option(P3), option(P4), option(P5), option(P6), option(P7), option(P8)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

Scans over time, daily uniques, country, device, OS, browser, CSV export

## Acceptance criteria

- Charts by day, week and month for a chosen range
- Unique visitors labeled as daily counts or estimates
- CSV export of the aggregates

## Depends on

- [[QR-ANA-001|ANA-001]] Scan recording pipeline
- [[QR-DSH-001|DSH-001]] Dashboard shell

## Unlocks

- [[QR-ACC-005|ACC-005]] Data export

## Notes

- See [[QR Platform v1 - Technical Architecture Specification#7.2 Privacy mechanics|TAS §7.2]]
