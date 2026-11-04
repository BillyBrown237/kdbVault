---
type: feature
project: '[[QR Platform]]'
id: WEB-002
feature: Tool pages per type
summary: Statically generated, localized landing page per content type
phase: P1
order: 15
area: Website
effort: M
impact: H
depends_on:
- '[[QR-WEB-001|WEB-001]]'
flags:
- SEO
status: Planned
created: 2026-11-04
tags:
- qr-platform
- feature
---

# WEB-002 · Tool pages per type

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P0), option(P1), option(P2), option(P3), option(P4), option(P5), option(P6), option(P7), option(P8)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

Statically generated, localized landing page per content type

## Acceptance criteria

- One page per P1 type in English and French with the generator preset to that type
- Unique titles, descriptions, Open Graph tags and a sitemap
- Lighthouse performance and accessibility scores at least 90 on mobile

## Depends on

- [[QR-WEB-001|WEB-001]] Generator page

## Unlocks

- Nothing yet

## Notes

- See [[QR Platform v1 - Technical Architecture Specification#9.1 Next.js application|TAS §9.1]]
