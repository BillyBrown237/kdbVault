---
type: feature
project: '[[QR Platform]]'
id: DES-007
feature: PNG and SVG export
summary: Download as PNG at chosen size, or SVG
phase: P1
order: 10
area: Design
effort: S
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

# DES-007 · PNG and SVG export

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P0), option(P1), option(P2), option(P3), option(P4), option(P5), option(P6), option(P7), option(P8)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

Download as PNG at chosen size, or SVG

## Acceptance criteria

- PNG at 256 to 4096 px; SVG unchanged from the renderer
- File names include the content type and date
- Works offline once the page has loaded

## Depends on

- [[QR-DES-001|DES-001]] SVG renderer and design document

## Unlocks

- [[QR-WEB-001|WEB-001]] Generator page

## Notes

- See [[QR Platform v1 - Technical Architecture Specification#9.2 QR engine package|TAS §9.2]]
