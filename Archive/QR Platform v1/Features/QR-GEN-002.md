---
type: feature
project: '[[QR Platform]]'
id: GEN-002
feature: Encoder and error correction
summary: Encoding with automatic version choice and error correction raised for logos
phase: P1
order: 2
area: Generation
effort: S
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

# GEN-002 · Encoder and error correction

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P0), option(P1), option(P2), option(P3), option(P4), option(P5), option(P6), option(P7), option(P8)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

Encoding with automatic version choice and error correction raised for logos

## Acceptance criteria

- Wraps a maintained open-source encoder behind the engine's own interface
- Error correction defaults to M and is raised to H when a logo is present
- Payloads too long for a QR code return a clear error, not a broken code

## Depends on

- [[QR-FND-002|FND-002]] Frontend repository and workspace

## Unlocks

- [[QR-DES-001|DES-001]] SVG renderer and design document

## Notes

- See [[QR Platform v1 - Technical Architecture Specification#9.2 QR engine package|TAS §9.2]]
