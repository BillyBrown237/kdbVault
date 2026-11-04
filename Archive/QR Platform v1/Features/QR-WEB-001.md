---
type: feature
project: '[[QR Platform]]'
id: WEB-001
feature: Generator page
summary: The main generator UI combining content, design and export
phase: P1
order: 14
area: Website
effort: L
impact: H
depends_on:
- '[[QR-GEN-001|GEN-001]]'
- '[[QR-DES-002|DES-002]]'
- '[[QR-DES-003|DES-003]]'
- '[[QR-DES-004|DES-004]]'
- '[[QR-DES-005|DES-005]]'
- '[[QR-DES-006|DES-006]]'
- '[[QR-DES-007|DES-007]]'
- '[[QR-FND-010|FND-010]]'
- '[[QR-FND-011|FND-011]]'
flags: []
status: Planned
created: 2026-11-04
tags:
- qr-platform
- feature
---

# WEB-001 · Generator page

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P0), option(P1), option(P2), option(P3), option(P4), option(P5), option(P6), option(P7), option(P8)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

The main generator UI combining content, design and export

## Acceptance criteria

- Live preview updates as the user types and designs
- Usable on a 360 px wide phone
- Under 200 KB of JavaScript on first load
- No account and no server call needed to generate and download

## Depends on

- [[QR-GEN-001|GEN-001]] Content builders and validation
- [[QR-DES-002|DES-002]] Colors and gradients
- [[QR-DES-003|DES-003]] Module and eye shapes
- [[QR-DES-004|DES-004]] Logo insertion
- [[QR-DES-005|DES-005]] Frames with call-to-action
- [[QR-DES-006|DES-006]] Scannability check
- [[QR-DES-007|DES-007]] PNG and SVG export
- [[QR-FND-010|FND-010]] Design system foundations
- [[QR-FND-011|FND-011]] English and French setup

## Unlocks

- [[QR-WEB-002|WEB-002]] Tool pages per type

## Notes

- See [[QR Platform v1 - Technical Architecture Specification#9.1 Next.js application|TAS §9.1]] · [[QR Platform v1 - Technical Architecture Specification#1. Goals and constraints|TAS §1]]
