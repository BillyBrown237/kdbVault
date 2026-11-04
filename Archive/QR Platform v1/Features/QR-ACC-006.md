---
type: feature
project: '[[QR Platform]]'
id: ACC-006
feature: Account deletion
summary: Warning with active code count, export, full deletion, tombstones, neutral page
phase: P2
order: 24
area: Accounts
effort: M
impact: H
depends_on:
- '[[QR-ACC-004|ACC-004]]'
- '[[QR-DYN-003|DYN-003]]'
- '[[QR-ACC-005|ACC-005]]'
flags:
- Privacy
status: Planned
created: 2026-11-04
tags:
- qr-platform
- feature
---

# ACC-006 · Account deletion

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P0), option(P1), option(P2), option(P3), option(P4), option(P5), option(P6), option(P7), option(P8)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

Warning with active code count, export, full deletion, tombstones, neutral page

## Acceptance criteria

- Warning shows how many active codes and pages will stop and offers the export
- All user data is deleted; short IDs become tombstones with no personal data
- Former codes show the neutral 410 page
- A nightly check confirms nothing remains for deleted users

## Depends on

- [[QR-ACC-004|ACC-004]] Workspaces and access checks
- [[QR-DYN-003|DYN-003]] Short ID registry and route projection
- [[QR-ACC-005|ACC-005]] Data export

## Unlocks

- Nothing yet

## Notes

- See [[QR Platform v1 - Technical Architecture Specification#5.4 Account deletion|TAS §5.4]] · [[QR-ADR-008 - Account deletion clears everything|ADR-008]]
