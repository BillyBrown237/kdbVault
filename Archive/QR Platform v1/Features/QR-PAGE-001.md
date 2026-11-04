---
type: feature
project: '[[QR Platform]]'
id: PAGE-001
feature: Link-in-bio editor
summary: Build a link-in-bio page: profile, links, social icons, theme; draft and publish
phase: P2
order: 15
area: Pages
effort: L
impact: H
depends_on:
- '[[QR-ACC-004|ACC-004]]'
- '[[QR-DSH-001|DSH-001]]'
- '[[QR-DYN-003|DYN-003]]'
flags: []
status: Planned
created: 2026-11-04
tags:
- qr-platform
- feature
---

# PAGE-001 · Link-in-bio editor

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P0), option(P1), option(P2), option(P3), option(P4), option(P5), option(P6), option(P7), option(P8)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

Build a link-in-bio page: profile, links, social icons, theme; draft and publish

## Acceptance criteria

- Add, reorder and remove links and social icons
- Choose from at least 6 themes; set photo, title and bio
- Draft changes stay private until published
- Each page gets a short link and a QR code using the generator's design tools

## Depends on

- [[QR-ACC-004|ACC-004]] Workspaces and access checks
- [[QR-DSH-001|DSH-001]] Dashboard shell
- [[QR-DYN-003|DYN-003]] Short ID registry and route projection

## Unlocks

- [[QR-PAGE-002|PAGE-002]] Page renderer
- [[QR-ACC-005|ACC-005]] Data export

## Notes

- See [[QR-ADR-012 - Link-in-bio pages in the first account release|ADR-012]]
