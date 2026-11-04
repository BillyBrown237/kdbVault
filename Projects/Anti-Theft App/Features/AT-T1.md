---
type: feature
project: '[[Anti-Theft App]]'
id: T1
feature: Uninstall protection
summary: PIN required to deactivate Device Admin
phase: P1a
order: 10
area: Anti-tamper
effort: S
impact: H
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

# T1 · Uninstall protection

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P1a), option(P1b), option(P2), option(P3), option(P4), option(P5)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

PIN required to deactivate Device Admin

## Depends on

- [[AT-D1|D1]] Failed PIN/pattern/password

## Unlocks

- [[AT-R4|R4]] Remote lock
- [[AT-R7|R7]] Remote wipe

## Notes

-
