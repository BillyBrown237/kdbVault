---
type: feature
project: '[[QR Platform]]'
id: ANA-003
feature: Analytics retention
summary: Drop raw scan partitions after the retention window
phase: P2
order: 14
area: Analytics
effort: S
impact: H
depends_on:
- '[[QR-ANA-001|ANA-001]]'
flags:
- Privacy
status: Planned
created: 2026-11-04
tags:
- qr-platform
- feature
---

# ANA-003 · Analytics retention

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P0), option(P1), option(P2), option(P3), option(P4), option(P5), option(P6), option(P7), option(P8)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

Drop raw scan partitions after the retention window

## Acceptance criteria

- Raw events older than the configured window (default 30 days) are dropped nightly
- Aggregates for deleted codes are removed with them

## Depends on

- [[QR-ANA-001|ANA-001]] Scan recording pipeline

## Unlocks

- Nothing yet

## Notes

- See [[QR Platform v1 - Technical Architecture Specification#7.2 Privacy mechanics|TAS §7.2]]
