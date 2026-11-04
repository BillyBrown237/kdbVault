---
type: feature
project: '[[QR Platform]]'
id: DES-005
feature: Frames with call-to-action
summary: Frames around the code with editable text such as Scan me or Menu
phase: P1
order: 8
area: Design
effort: M
impact: M
depends_on:
- '[[QR-DES-001|DES-001]]'
flags: []
status: Planned
created: 2026-11-04
tags:
- qr-platform
- feature
---

# DES-005 · Frames with call-to-action

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P0), option(P1), option(P2), option(P3), option(P4), option(P5), option(P6), option(P7), option(P8)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

Frames around the code with editable text such as Scan me or Menu

## Acceptance criteria

- At least 6 frame styles
- Text is editable, localized by default, and limited so it never overlaps the code

## Depends on

- [[QR-DES-001|DES-001]] SVG renderer and design document

## Unlocks

- [[QR-WEB-001|WEB-001]] Generator page

## Notes

- See [[QR Platform v1 - Technical Architecture Specification#9.2 QR engine package|TAS §9.2]]
