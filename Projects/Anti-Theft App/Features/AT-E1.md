---
type: feature
project: '[[Anti-Theft App]]'
id: E1
feature: Silent front-camera photo
summary: No shutter sound, no flash, no preview, works over the lock screen
phase: P1a
order: 2
area: Evidence
effort: L
impact: H
depends_on:
- '[[AT-D1|D1]]'
flags: []
status: Planned
created: 2026-10-29
tags:
- anti-theft
- feature
---

# E1 · Silent front-camera photo

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P1a), option(P1b), option(P2), option(P3), option(P4), option(P5)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

No shutter sound, no flash, no preview, works over the lock screen

## Depends on

- [[AT-D1|D1]] Failed PIN/pattern/password

## Unlocks

- [[AT-A1|A1]] Instant cloud upload
- [[AT-E19|E19]] In-app intruder log
- [[AT-E14|E14]] Encrypted local vault
- [[AT-E4|E4]] Burst mode
- [[AT-E6|E6]] Rear camera shot
- [[AT-E7|E7]] Short video clip
- [[AT-I1|I1]] Face detection
- [[AT-E8|E8]] Audio clip
- [[AT-E9|E9]] Low-light enhancement

## Notes

- Capture design decided 2026-10-29: 3 photos attempted ([[AT-ADR-014 - Two to three photos per event|ADR-014]]), lock-screen activity via display over other apps with full-screen fallback ([[AT-ADR-013 - Capture launch path|ADR-013]]), Android 8.1+ ([[AT-ADR-012 - Minimum Android 8.1|ADR-012]]).
- Full design: [[Anti-Theft App - Capture Core Spec]].
