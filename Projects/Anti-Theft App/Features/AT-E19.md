---
type: feature
project: '[[Anti-Theft App]]'
id: E19
feature: In-app intruder log
summary: 'List and detail of events on the phone: photo, time, map, upload status'
phase: P1a
order: 8
area: Evidence
effort: M
impact: H
depends_on:
- '[[AT-E1|E1]]'
- '[[AT-E2|E2]]'
flags: []
status: Planned
created: '2026-10-29'
tags:
- anti-theft
- feature
---

# E19 · In-app intruder log

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P1a), option(P1b), option(P2), option(P3), option(P4), option(P5)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

List and detail of events on the phone: photo, time, map, upload status

## Depends on

- [[AT-E1|E1]] Silent front-camera photo
- [[AT-E2|E2]] GPS + timestamp on every event

## Unlocks

- Nothing yet

## Notes

- Shows encrypted thumbnails; full photos load from the server ([[AT-ADR-015 - Thumbnail only after upload|ADR-015]]).
