---
type: feature
project: '[[QR Platform]]'
id: SCAN-003
feature: Validator
summary: Check codes made elsewhere: content type, errors, readability
phase: P1
order: 13
area: Scanning
effort: S
impact: M
depends_on:
- '[[QR-SCAN-001|SCAN-001]]'
- '[[QR-GEN-001|GEN-001]]'
flags: []
status: Planned
created: 2026-11-04
tags:
- qr-platform
- feature
---

# SCAN-003 · Validator

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P0), option(P1), option(P2), option(P3), option(P4), option(P5), option(P6), option(P7), option(P8)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

Check codes made elsewhere: content type, errors, readability

## Acceptance criteria

- Reports detected type, version, error correction level and parsed fields
- Flags malformed Wi-Fi and vCard payloads

## Depends on

- [[QR-SCAN-001|SCAN-001]] Decoder
- [[QR-GEN-001|GEN-001]] Content builders and validation

## Unlocks

- Nothing yet

## Notes

- See [[QR Platform v1 - Specification#17. Priorities|Spec §17]]
