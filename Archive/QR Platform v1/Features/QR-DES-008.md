---
type: feature
project: '[[QR Platform]]'
id: DES-008
feature: Engine golden tests
summary: Render then decode every type and design preset and compare payloads
phase: P1
order: 11
area: Quality
effort: M
impact: H
depends_on:
- '[[QR-DES-001|DES-001]]'
- '[[QR-SCAN-001|SCAN-001]]'
- '[[QR-GEN-001|GEN-001]]'
flags: []
status: Planned
created: 2026-11-04
tags:
- qr-platform
- feature
---

# DES-008 · Engine golden tests

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P0), option(P1), option(P2), option(P3), option(P4), option(P5), option(P6), option(P7), option(P8)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

Render then decode every type and design preset and compare payloads

## Acceptance criteria

- For every content type and design preset, the decoded text equals the input exactly
- Runs in the frontend CI on every pull request
- A failing shape or color combination blocks the merge

## Depends on

- [[QR-DES-001|DES-001]] SVG renderer and design document
- [[QR-SCAN-001|SCAN-001]] Decoder
- [[QR-GEN-001|GEN-001]] Content builders and validation

## Unlocks

- Nothing yet

## Notes

- See [[QR Platform v1 - Technical Architecture Specification#19. Testing strategy|TAS §19]]
