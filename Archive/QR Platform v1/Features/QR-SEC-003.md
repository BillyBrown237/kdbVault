---
type: feature
project: '[[QR Platform]]'
id: SEC-003
feature: Fair-use counters and auto-flags
summary: Creation limits by account age and automatic abuse rules
phase: P2
order: 20
area: Security
effort: M
impact: H
depends_on:
- '[[QR-DYN-002|DYN-002]]'
flags:
- Security
status: Planned
created: 2026-11-04
tags:
- qr-platform
- feature
---

# SEC-003 · Fair-use counters and auto-flags

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P0), option(P1), option(P2), option(P3), option(P4), option(P5), option(P6), option(P7), option(P8)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

Creation limits by account age and automatic abuse rules

## Acceptance criteria

- Limits from the `FairUse` configuration, never hard-coded
- An account at a limit can still manage existing codes and sees a clear message
- Scans are never limited per code
- Auto-flag rules pause creation and queue the account for review

## Depends on

- [[QR-DYN-002|DYN-002]] Dynamic codes

## Unlocks

- [[QR-SEC-004|SEC-004]] Redirect load test

## Notes

- See [[QR Platform v1 - Technical Architecture Specification#13. Fair use and abuse prevention|TAS §13]] · [[QR-ADR-006 - Limits on creation never on scans|ADR-006]]
