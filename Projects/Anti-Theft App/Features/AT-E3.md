---
type: feature
project: '[[Anti-Theft App]]'
id: E3
feature: Event metadata
summary: Attempt count, battery, Wi‑Fi SSID, cell ID, network type
phase: P1b
order: 18
area: Evidence
effort: S
impact: M
depends_on:
- '[[AT-E2|E2]]'
flags: []
status: Planned
created: 2026-10-29
tags:
- anti-theft
- feature
---

# E3 · Event metadata

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P1a), option(P1b), option(P2), option(P3), option(P4), option(P5)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

Attempt count, battery, Wi‑Fi SSID, cell ID, network type

## Depends on

- [[AT-E2|E2]] GPS + timestamp on every event

## Unlocks

- [[AT-E16|E16]] Nearby devices snapshot

## Notes

-
