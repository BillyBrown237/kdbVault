---
type: feature
project: '[[Anti-Theft App]]'
id: T6
feature: Watchdog
summary: Detects if the service was killed and restarts it
phase: P2
order: 37
area: Anti-tamper
effort: M
impact: H
depends_on:
- '[[AT-T2|T2]]'
flags: []
status: Planned
created: 2026-10-29
tags:
- anti-theft
- feature
---

# T6 · Watchdog

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P1a), option(P1b), option(P2), option(P3), option(P4), option(P5)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

Detects if the service was killed and restarts it

## Depends on

- [[AT-T2|T2]] Auto-start on boot

## Unlocks

- Nothing yet

## Notes

-
