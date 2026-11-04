---
type: feature
project: '[[QR Platform]]'
id: PAGE-003
feature: Page click analytics
summary: Views and clicks per link on link-in-bio pages
phase: P2
order: 17
area: Pages
effort: S
impact: M
depends_on:
- '[[QR-PAGE-002|PAGE-002]]'
- '[[QR-ANA-001|ANA-001]]'
flags:
- Privacy
status: Planned
created: 2026-11-04
tags:
- qr-platform
- feature
---

# PAGE-003 · Page click analytics

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P0), option(P1), option(P2), option(P3), option(P4), option(P5), option(P6), option(P7), option(P8)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

Views and clicks per link on link-in-bio pages

## Acceptance criteria

- Counts page views and clicks per link with the same privacy rules as scans
- Shown in the page's analytics tab

## Depends on

- [[QR-PAGE-002|PAGE-002]] Page renderer
- [[QR-ANA-001|ANA-001]] Scan recording pipeline

## Unlocks

- Nothing yet

## Notes

- See [[QR Platform v1 - Technical Architecture Specification#7. Analytics pipeline|TAS §7]]
