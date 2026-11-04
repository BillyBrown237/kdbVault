---
type: feature
project: '[[QR Platform]]'
id: PAGE-002
feature: Page renderer
summary: Server-rendered pages on SHORT_DOMAIN with SEO tags
phase: P2
order: 16
area: Pages
effort: M
impact: H
depends_on:
- '[[QR-PAGE-001|PAGE-001]]'
- '[[QR-DYN-004|DYN-004]]'
flags:
- Security
status: Planned
created: 2026-11-04
tags:
- qr-platform
- feature
---

# PAGE-002 · Page renderer

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P0), option(P1), option(P2), option(P3), option(P4), option(P5), option(P6), option(P7), option(P8)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

Server-rendered pages on SHORT_DOMAIN with SEO tags

## Acceptance criteria

- Pages are plain HTML and CSS with no JavaScript by default
- Under 50 KB per page excluding images
- Strict CSP; user text is always escaped
- Editor preview and live page come from the same Razor components

## Depends on

- [[QR-PAGE-001|PAGE-001]] Link-in-bio editor
- [[QR-DYN-004|DYN-004]] Redirect service

## Unlocks

- [[QR-PAGE-003|PAGE-003]] Page click analytics
- [[QR-SEC-002|SEC-002]] Report link and admin queue

## Notes

- See [[QR Platform v1 - Technical Architecture Specification#6.4 Endpoint|TAS §6.4]] · [[QR-ADR-015 - Separate short domain for redirects and user content|ADR-015]]
