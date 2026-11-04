---
type: feature
project: '[[Anti-Theft App]]'
id: I1
feature: Face detection
summary: Discard shots with no face
phase: P2
order: 68
area: AI
effort: M
impact: M
depends_on:
- '[[AT-E1|E1]]'
flags: []
status: Planned
created: 2026-10-29
tags:
- anti-theft
- feature
---

# I1 · Face detection

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P1a), option(P1b), option(P2), option(P3), option(P4), option(P5)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

Discard shots with no face

## Depends on

- [[AT-E1|E1]] Silent front-camera photo

## Unlocks

- [[AT-E5|E5]] Best-face picker
- [[AT-I2|I2]] Owner recognition
- [[AT-I9|I9]] Photo enhancement
- [[AT-L11|L11]] Shoulder-surf alert

## Notes

-
