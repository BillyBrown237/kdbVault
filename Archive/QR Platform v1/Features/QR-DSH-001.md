---
type: feature
project: '[[QR Platform]]'
id: DSH-001
feature: Dashboard shell
summary: Signed-in layout, navigation, empty states
phase: P2
order: 5
area: Dashboard
effort: M
impact: H
depends_on:
- '[[QR-ACC-001|ACC-001]]'
- '[[QR-FND-010|FND-010]]'
flags: []
status: Planned
created: 2026-11-04
tags:
- qr-platform
- feature
---

# DSH-001 · Dashboard shell

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P0), option(P1), option(P2), option(P3), option(P4), option(P5), option(P6), option(P7), option(P8)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

Signed-in layout, navigation, empty states

## Acceptance criteria

- Navigation to codes, pages, analytics and account
- Helpful empty states that link to creating a first code or page
- Works on phone and desktop

## Depends on

- [[QR-ACC-001|ACC-001]] Registration and login
- [[QR-FND-010|FND-010]] Design system foundations

## Unlocks

- [[QR-DYN-001|DYN-001]] Code library and folders
- [[QR-ANA-002|ANA-002]] Code analytics dashboard
- [[QR-PAGE-001|PAGE-001]] Link-in-bio editor

## Notes

- See [[QR Platform v1 - Technical Architecture Specification#9.1 Next.js application|TAS §9.1]]
