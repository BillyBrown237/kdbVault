---
type: feature
project: '[[QR Platform]]'
id: DYN-005
feature: Pause, schedule and expire
summary: Pause and resume, scheduled start, expiry date and owner scan limit
phase: P2
order: 10
area: Dynamic QR
effort: M
impact: M
depends_on:
- '[[QR-DYN-002|DYN-002]]'
- '[[QR-DYN-004|DYN-004]]'
flags: []
status: Planned
created: 2026-11-04
tags:
- qr-platform
- feature
---

# DYN-005 · Pause, schedule and expire

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P0), option(P1), option(P2), option(P3), option(P4), option(P5), option(P6), option(P7), option(P8)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

Pause and resume, scheduled start, expiry date and owner scan limit

## Acceptance criteria

- Pause and resume take effect immediately
- Scheduled start and expiry apply within one minute
- Owner-set scan limit ends the code and shows the expiry page
- Optional custom fallback page for paused or expired codes

## Depends on

- [[QR-DYN-002|DYN-002]] Dynamic codes
- [[QR-DYN-004|DYN-004]] Redirect service

## Unlocks

- Nothing yet

## Notes

- See [[QR Platform v1 - Technical Architecture Specification#8. Background processing|TAS §8]]
