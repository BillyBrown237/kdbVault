---
type: feature
project: '[[Anti-Theft App]]'
id: A2
feature: Offline queue with retry
summary: Stores and resends when network returns
phase: P1a
order: 6
area: Alerts
effort: M
impact: H
depends_on:
- '[[AT-A1|A1]]'
flags:
- Local
status: Planned
created: 2026-10-29
tags:
- anti-theft
- feature
---

# A2 · Offline queue with retry

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P1a), option(P1b), option(P2), option(P3), option(P4), option(P5)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

Stores and resends when network returns

## Depends on

- [[AT-A1|A1]] Instant cloud upload

## Unlocks

- [[AT-D12|D12]] Wi‑Fi / data off while locked

## Notes

-
