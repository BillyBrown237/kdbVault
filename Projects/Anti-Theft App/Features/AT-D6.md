---
type: feature
project: '[[Anti-Theft App]]'
id: D6
feature: Power-off attempt detection
summary: Detect power menu while locked; capture first
phase: P2
order: 42
area: Detection
effort: L
impact: M
depends_on:
- '[[AT-D1|D1]]'
flags:
- Policy
status: Planned
created: 2026-10-29
tags:
- anti-theft
- feature
---

# D6 · Power-off attempt detection

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P1a), option(P1b), option(P2), option(P3), option(P4), option(P5)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

Detect power menu while locked; capture first

## Depends on

- [[AT-D1|D1]] Failed PIN/pattern/password

## Unlocks

- [[AT-T12|T12]] Fake shutdown

## Notes

-
