---
type: feature
project: '[[QR Platform]]'
id: PLT-003
feature: Costs page
summary: Simple monthly costs and donations page
phase: P1
order: 20
area: Funding
effort: S
impact: M
depends_on:
- '[[QR-PLT-002|PLT-002]]'
flags:
- Finance
status: Planned
created: 2026-11-04
tags:
- qr-platform
- feature
---

# PLT-003 · Costs page

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P0), option(P1), option(P2), option(P3), option(P4), option(P5), option(P6), option(P7), option(P8)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

Simple monthly costs and donations page

## Acceptance criteria

- Shows monthly hosting and domain costs and donations received, marked verified or estimated
- Updated from `platform.ledger_entries` or a static data file

## Depends on

- [[QR-PLT-002|PLT-002]] Support page

## Unlocks

- Nothing yet

## Notes

- See [[QR-ADR-010 - External donations, transparency from launch|ADR-010]] · [[QR Platform v1 - Specification#13. Funding and transparency|Spec §13]]
