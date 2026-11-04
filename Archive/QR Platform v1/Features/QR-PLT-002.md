---
type: feature
project: '[[QR Platform]]'
id: PLT-002
feature: Support page
summary: Why support matters, with Buy Me a Coffee and Selar links
phase: P1
order: 19
area: Funding
effort: S
impact: H
depends_on:
- '[[QR-WEB-003|WEB-003]]'
flags:
- Finance
status: Planned
created: 2026-11-04
tags:
- qr-platform
- feature
---

# PLT-002 · Support page

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P0), option(P1), option(P2), option(P3), option(P4), option(P5), option(P6), option(P7), option(P8)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

Why support matters, with Buy Me a Coffee and Selar links

## Acceptance criteria

- Lists external donation links; the platform never handles payments
- States that donations never unlock features

## Depends on

- [[QR-WEB-003|WEB-003]] Home and about pages

## Unlocks

- [[QR-PLT-003|PLT-003]] Costs page

## Notes

- See [[QR-ADR-010 - External donations, transparency from launch|ADR-010]]
