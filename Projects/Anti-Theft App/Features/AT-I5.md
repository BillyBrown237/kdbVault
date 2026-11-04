---
type: feature
project: '[[Anti-Theft App]]'
id: I5
feature: Risk score per event
summary: Time, place, attempts, movement into low/high
phase: P3
order: 104
area: AI
effort: M
impact: M
depends_on:
- '[[AT-D2|D2]]'
flags: []
status: Planned
created: 2026-10-29
tags:
- anti-theft
- feature
---

# I5 · Risk score per event

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P1a), option(P1b), option(P2), option(P3), option(P4), option(P5)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

Time, place, attempts, movement into low/high

## Depends on

- [[AT-D2|D2]] Threshold per trigger

## Unlocks

- [[AT-I6|I6]] Theft vs. snoop classifier
- [[AT-I11|I11]] Anomaly learning

## Notes

-
