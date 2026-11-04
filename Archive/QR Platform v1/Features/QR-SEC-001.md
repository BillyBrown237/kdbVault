---
type: feature
project: '[[QR Platform]]'
id: SEC-001
feature: URL reputation checks
summary: Check destinations on save and periodically; warning page for unsafe ones
phase: P2
order: 18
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

# SEC-001 · URL reputation checks

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P0), option(P1), option(P2), option(P3), option(P4), option(P5), option(P6), option(P7), option(P8)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

Check destinations on save and periodically; warning page for unsafe ones

## Acceptance criteria

- Checked on save with a 2-second timeout; queued if the checker is down
- Re-checked every 7 days and on scan spikes
- Unsafe destinations switch the code to the warning page
- Provider behind `IUrlReputationService`; Safe Browsing terms confirmed

## Depends on

- [[QR-DYN-002|DYN-002]] Dynamic codes

## Unlocks

- [[QR-SCAN-004|SCAN-004]] Scanner safety preview

## Notes

- See [[QR Platform v1 - Technical Architecture Specification#13. Fair use and abuse prevention|TAS §13]]
