---
type: feature
project: '[[QR Platform]]'
id: SCAN-002
feature: Scanner page
summary: Camera and image-upload scanning in the browser
phase: P1
order: 12
area: Scanning
effort: M
impact: H
depends_on:
- '[[QR-SCAN-001|SCAN-001]]'
- '[[QR-FND-011|FND-011]]'
flags: []
status: Planned
created: 2026-11-04
tags:
- qr-platform
- feature
---

# SCAN-002 · Scanner page

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P0), option(P1), option(P2), option(P3), option(P4), option(P5), option(P6), option(P7), option(P8)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

Camera and image-upload scanning in the browser

## Acceptance criteria

- Camera scanning works on recent Android Chrome and iOS Safari
- Image upload and drag-and-drop decode the same way
- Results show the content type and, for links, the full URL before opening

## Depends on

- [[QR-SCAN-001|SCAN-001]] Decoder
- [[QR-FND-011|FND-011]] English and French setup

## Unlocks

- [[QR-SCAN-004|SCAN-004]] Scanner safety preview

## Notes

- See [[QR Platform v1 - Specification#17. Priorities|Spec §17]]
