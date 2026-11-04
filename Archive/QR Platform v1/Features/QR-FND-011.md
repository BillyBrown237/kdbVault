---
type: feature
project: '[[QR Platform]]'
id: FND-011
feature: English and French setup
summary: next-intl with localized routes and message files
phase: P0
order: 11
area: Localization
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

# FND-011 · English and French setup

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P0), option(P1), option(P2), option(P3), option(P4), option(P5), option(P6), option(P7), option(P8)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

next-intl with localized routes and message files

## Acceptance criteria

- Every page is reachable under `/en/` and `/fr/` with localized slugs
- Missing translations fail the build
- Language switcher keeps the current page

## Depends on

- [[QR-FND-002|FND-002]] Frontend repository and workspace

## Unlocks

- [[QR-SCAN-002|SCAN-002]] Scanner page
- [[QR-WEB-001|WEB-001]] Generator page
- [[QR-WEB-003|WEB-003]] Home and about pages

## Notes

- See [[QR Platform v1 - Technical Architecture Specification#9.1 Next.js application|TAS §9.1]]
