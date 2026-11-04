---
type: feature
project: '[[QR Platform]]'
id: DES-006
feature: Scannability check
summary: Contrast, logo coverage and a render-then-decode round trip with a live score
phase: P1
order: 9
area: Design
effort: M
impact: H
depends_on:
- '[[QR-DES-001|DES-001]]'
- '[[QR-SCAN-001|SCAN-001]]'
flags: []
status: Planned
created: 2026-11-04
tags:
- qr-platform
- feature
---

# DES-006 · Scannability check

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P0), option(P1), option(P2), option(P3), option(P4), option(P5), option(P6), option(P7), option(P8)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

Contrast, logo coverage and a render-then-decode round trip with a live score

## Acceptance criteria

- Warns when contrast is too low or colors are inverted
- Warns when the logo covers more than the error correction can recover
- Round-trip decode runs in a Web Worker after each change (debounced) and shows pass or fail

## Depends on

- [[QR-DES-001|DES-001]] SVG renderer and design document
- [[QR-SCAN-001|SCAN-001]] Decoder

## Unlocks

- [[QR-WEB-001|WEB-001]] Generator page

## Notes

- See [[QR Platform v1 - Technical Architecture Specification#9.2 QR engine package|TAS §9.2]]
