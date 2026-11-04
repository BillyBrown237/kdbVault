---
type: feature
project: '[[QR Platform]]'
id: DES-004
feature: Logo insertion
summary: Upload a logo into the center with size, padding and background
phase: P1
order: 7
area: Design
effort: M
impact: H
depends_on:
- '[[QR-DES-001|DES-001]]'
flags: []
status: Planned
created: 2026-11-04
tags:
- qr-platform
- feature
---

# DES-004 · Logo insertion

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P0), option(P1), option(P2), option(P3), option(P4), option(P5), option(P6), option(P7), option(P8)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

Upload a logo into the center with size, padding and background

## Acceptance criteria

- Logo stays in the browser; nothing is uploaded in P1
- Logo size is capped by what the error correction level can recover
- Padding and background behind the logo are adjustable

## Depends on

- [[QR-DES-001|DES-001]] SVG renderer and design document

## Unlocks

- [[QR-WEB-001|WEB-001]] Generator page

## Notes

- See [[QR Platform v1 - Technical Architecture Specification#9.2 QR engine package|TAS §9.2]] · [[QR Platform v1 - Specification#17. Priorities|Spec §17]]
