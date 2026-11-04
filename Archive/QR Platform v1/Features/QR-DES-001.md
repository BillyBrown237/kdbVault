---
type: feature
project: '[[QR Platform]]'
id: DES-001
feature: SVG renderer and design document
summary: Own SVG renderer driven by the versioned design document
phase: P1
order: 4
area: Design
effort: L
impact: H
depends_on:
- '[[QR-GEN-002|GEN-002]]'
flags:
- Contract
status: Planned
created: 2026-11-04
tags:
- qr-platform
- feature
---

# DES-001 · SVG renderer and design document

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P0), option(P1), option(P2), option(P3), option(P4), option(P5), option(P6), option(P7), option(P8)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

Own SVG renderer driven by the versioned design document

## Acceptance criteria

- Renders any encoded matrix to SVG from a design document v1
- Design document has a zod schema exported as JSON Schema
- Quiet zone is configurable and never below 2 modules
- Same input always gives byte-identical SVG

## Depends on

- [[QR-GEN-002|GEN-002]] Encoder and error correction

## Unlocks

- [[QR-DES-002|DES-002]] Colors and gradients
- [[QR-DES-003|DES-003]] Module and eye shapes
- [[QR-DES-004|DES-004]] Logo insertion
- [[QR-DES-005|DES-005]] Frames with call-to-action
- [[QR-DES-006|DES-006]] Scannability check
- [[QR-DES-007|DES-007]] PNG and SVG export
- [[QR-DES-008|DES-008]] Engine golden tests
- [[QR-DYN-001|DYN-001]] Code library and folders

## Notes

- See [[QR Platform v1 - Technical Architecture Specification#9.2 QR engine package|TAS §9.2]]
