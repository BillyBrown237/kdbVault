---
type: feature
project: '[[Anti-Theft App]]'
id: D1
feature: Failed PIN/pattern/password
summary: Fires after N wrong attempts (configurable 1 to 5)
phase: P1a
order: 1
area: Detection
effort: L
impact: H
depends_on: []
flags:
- Policy
status: Planned
created: 2026-10-29
tags:
- anti-theft
- feature
---

# D1 · Failed PIN/pattern/password

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P1a), option(P1b), option(P2), option(P3), option(P4), option(P5)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

Fires after N wrong attempts (configurable 1 to 5)

## Depends on

- Nothing

## Unlocks

- [[AT-E1|E1]] Silent front-camera photo
- [[AT-T1|T1]] Uninstall protection
- [[AT-T18|T18]] Arm / disarm and settings
- [[AT-T5|T5]] Self-test button
- [[AT-D17|D17]] Owner mistake filter
- [[AT-D2|D2]] Threshold per trigger
- [[AT-D6|D6]] Power-off attempt detection
- [[AT-D3|D3]] Failed biometric detection
- [[AT-D19|D19]] Duress PIN
- [[AT-E12|E12]] Typed-PIN capture

## Notes

- Default threshold: 2 failed attempts (adjustable 1–5).
