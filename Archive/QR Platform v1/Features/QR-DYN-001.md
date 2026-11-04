---
type: feature
project: '[[QR Platform]]'
id: DYN-001
feature: Code library and folders
summary: Save codes with their design, organize in folders, search and filter
phase: P2
order: 6
area: Dynamic QR
effort: M
impact: H
depends_on:
- '[[QR-ACC-004|ACC-004]]'
- '[[QR-DSH-001|DSH-001]]'
- '[[QR-DES-001|DES-001]]'
flags: []
status: Planned
created: 2026-11-04
tags:
- qr-platform
- feature
---

# DYN-001 · Code library and folders

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P0), option(P1), option(P2), option(P3), option(P4), option(P5), option(P6), option(P7), option(P8)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

Save codes with their design, organize in folders, search and filter

## Acceptance criteria

- Save static and dynamic codes with name, notes and design
- Create, rename and delete folders; move codes between them
- Search by name and filter by type, status and folder

## Depends on

- [[QR-ACC-004|ACC-004]] Workspaces and access checks
- [[QR-DSH-001|DSH-001]] Dashboard shell
- [[QR-DES-001|DES-001]] SVG renderer and design document

## Unlocks

- [[QR-DYN-002|DYN-002]] Dynamic codes
- [[QR-DYN-006|DYN-006]] Edit design of a saved code

## Notes

- See [[QR Platform v1 - Specification#9. Dynamic QR policy|Spec §9]]
