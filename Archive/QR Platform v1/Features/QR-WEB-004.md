---
type: feature
project: '[[QR Platform]]'
id: WEB-004
feature: Privacy policy and terms
summary: Privacy policy and terms of use covering tools, accounts, deletion and opt-in tracking
phase: P1
order: 17
area: Website
effort: S
impact: H
depends_on:
- '[[QR-WEB-003|WEB-003]]'
flags:
- Legal
- Privacy
status: Planned
created: 2026-11-04
tags:
- qr-platform
- feature
---

# WEB-004 · Privacy policy and terms

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P0), option(P1), option(P2), option(P3), option(P4), option(P5), option(P6), option(P7), option(P8)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

Privacy policy and terms of use covering tools, accounts, deletion and opt-in tracking

## Acceptance criteria

- Explains what is and isn't collected in plain English and French
- Terms state that deleting an account stops its dynamic codes and shows a neutral page
- Terms state owner responsibilities for opt-in tracking

## Depends on

- [[QR-WEB-003|WEB-003]] Home and about pages

## Unlocks

- Nothing yet

## Notes

- See [[QR-ADR-008 - Account deletion clears everything|ADR-008]] · [[QR-ADR-009 - Privacy-first analytics with opt-in tracking|ADR-009]]
