---
type: feature
project: '[[QR Platform]]'
id: FND-010
feature: Design system foundations
summary: Design tokens, Tailwind setup, core components, light and dark themes
phase: P0
order: 10
area: Foundations
effort: M
impact: M
depends_on:
- '[[QR-FND-002|FND-002]]'
flags: []
status: Planned
created: 2026-11-04
tags:
- qr-platform
- feature
---

# FND-010 · Design system foundations

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P0), option(P1), option(P2), option(P3), option(P4), option(P5), option(P6), option(P7), option(P8)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

Design tokens, Tailwind setup, core components, light and dark themes

## Acceptance criteria

- Color, spacing and type tokens live in `packages/ui`
- Button, input, select, card, dialog, toast and layout components exist with keyboard and screen-reader support
- Light and dark themes follow the system setting

## Depends on

- [[QR-FND-002|FND-002]] Frontend repository and workspace

## Unlocks

- [[QR-WEB-001|WEB-001]] Generator page
- [[QR-WEB-003|WEB-003]] Home and about pages
- [[QR-DSH-001|DSH-001]] Dashboard shell

## Notes

- See [[QR Platform v1 - Technical Architecture Specification#9.1 Next.js application|TAS §9.1]]
