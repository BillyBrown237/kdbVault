---
type: feature
project: '[[QR Platform]]'
id: ACC-005
feature: Data export
summary: Export codes, pages and analytics as a ZIP
phase: P2
order: 23
area: Accounts
effort: M
impact: H
depends_on:
- '[[QR-ACC-004|ACC-004]]'
- '[[QR-DYN-002|DYN-002]]'
- '[[QR-PAGE-001|PAGE-001]]'
- '[[QR-ANA-002|ANA-002]]'
flags:
- Privacy
status: Planned
created: 2026-11-04
tags:
- qr-platform
- feature
---

# ACC-005 · Data export

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P0), option(P1), option(P2), option(P3), option(P4), option(P5), option(P6), option(P7), option(P8)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

Export codes, pages and analytics as a ZIP

## Acceptance criteria

- ZIP with JSON and CSV for codes, destination history, pages and analytics, plus SVG files
- Prepared as a background job; download link valid 24 hours

## Depends on

- [[QR-ACC-004|ACC-004]] Workspaces and access checks
- [[QR-DYN-002|DYN-002]] Dynamic codes
- [[QR-PAGE-001|PAGE-001]] Link-in-bio editor
- [[QR-ANA-002|ANA-002]] Code analytics dashboard

## Unlocks

- [[QR-ACC-006|ACC-006]] Account deletion

## Notes

- See [[QR Platform v1 - Specification#4.4 Data portability (new in 2.3)|Spec §4.4]]
