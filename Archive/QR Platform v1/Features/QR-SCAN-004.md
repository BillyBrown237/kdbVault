---
type: feature
project: '[[QR Platform]]'
id: SCAN-004
feature: Scanner safety preview
summary: Scanner shows the destination and its reputation before opening
phase: P2
order: 22
area: Scanning
effort: S
impact: M
depends_on:
- '[[QR-SCAN-002|SCAN-002]]'
- '[[QR-SEC-001|SEC-001]]'
flags:
- Security
status: Planned
created: 2026-11-04
tags:
- qr-platform
- feature
---

# SCAN-004 · Scanner safety preview

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P0), option(P1), option(P2), option(P3), option(P4), option(P5), option(P6), option(P7), option(P8)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

Scanner shows the destination and its reputation before opening

## Acceptance criteria

- Scanned links are checked through the API before the open button is enabled
- Unsafe or unknown results are clearly labeled

## Depends on

- [[QR-SCAN-002|SCAN-002]] Scanner page
- [[QR-SEC-001|SEC-001]] URL reputation checks

## Unlocks

- Nothing yet

## Notes

- See [[QR Platform v1 - Specification#10. Analytics and privacy|Spec §10]]
