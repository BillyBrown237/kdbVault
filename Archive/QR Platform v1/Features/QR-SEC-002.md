---
type: feature
project: '[[QR Platform]]'
id: SEC-002
feature: Report link and admin queue
summary: Report button on system and page views; operator review and takedown
phase: P2
order: 19
area: Security
effort: M
impact: H
depends_on:
- '[[QR-DYN-004|DYN-004]]'
- '[[QR-PAGE-002|PAGE-002]]'
flags:
- Security
status: Planned
created: 2026-11-04
tags:
- qr-platform
- feature
---

# SEC-002 · Report link and admin queue

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P0), option(P1), option(P2), option(P3), option(P4), option(P5), option(P6), option(P7), option(P8)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

Report button on system and page views; operator review and takedown

## Acceptance criteria

- Every page and interstitial has a report link with CAPTCHA
- Operators see reports grouped by code and can block or clear
- Blocking takes effect within one minute

## Depends on

- [[QR-DYN-004|DYN-004]] Redirect service
- [[QR-PAGE-002|PAGE-002]] Page renderer

## Unlocks

- Nothing yet

## Notes

- See [[QR Platform v1 - Technical Architecture Specification#13. Fair use and abuse prevention|TAS §13]] · [[QR-ADR-011 - Automatic abuse thresholds|ADR-011]]
