---
type: feature
project: '[[QR Platform]]'
id: SCAN-001
feature: Decoder
summary: zxing-wasm wrapper in a Web Worker, decoding QR codes from images
phase: P1
order: 3
area: Scanning
effort: M
impact: H
depends_on:
- '[[QR-FND-002|FND-002]]'
flags: []
status: Planned
created: 2026-11-04
tags:
- qr-platform
- feature
---

# SCAN-001 · Decoder

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P0), option(P1), option(P2), option(P3), option(P4), option(P5), option(P6), option(P7), option(P8)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

zxing-wasm wrapper in a Web Worker, decoding QR codes from images

## Acceptance criteria

- Decodes QR codes from PNG, JPG and WebP files
- Runs in a Web Worker so the UI never freezes
- The WebAssembly file loads only on pages that need it

## Depends on

- [[QR-FND-002|FND-002]] Frontend repository and workspace

## Unlocks

- [[QR-DES-006|DES-006]] Scannability check
- [[QR-DES-008|DES-008]] Engine golden tests
- [[QR-SCAN-002|SCAN-002]] Scanner page
- [[QR-SCAN-003|SCAN-003]] Validator

## Notes

- See [[QR Platform v1 - Technical Architecture Specification#9.2 QR engine package|TAS §9.2]]
