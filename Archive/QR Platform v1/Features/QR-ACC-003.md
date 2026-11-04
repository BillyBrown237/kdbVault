---
type: feature
project: '[[QR Platform]]'
id: ACC-003
feature: Two-factor authentication
summary: TOTP two-factor with recovery codes
phase: P2
order: 3
area: Accounts
effort: M
impact: M
depends_on:
- '[[QR-ACC-001|ACC-001]]'
flags:
- Security
status: Planned
created: 2026-11-04
tags:
- qr-platform
- feature
---

# ACC-003 · Two-factor authentication

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P0), option(P1), option(P2), option(P3), option(P4), option(P5), option(P6), option(P7), option(P8)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

TOTP two-factor with recovery codes

## Acceptance criteria

- Enable and disable TOTP with an authenticator app
- 10 one-time recovery codes shown once

## Depends on

- [[QR-ACC-001|ACC-001]] Registration and login

## Unlocks

- Nothing yet

## Notes

- See [[QR Platform v1 - Technical Architecture Specification#11. Authentication and authorization|TAS §11]]
