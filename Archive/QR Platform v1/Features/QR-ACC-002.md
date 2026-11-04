---
type: feature
project: '[[QR Platform]]'
id: ACC-002
feature: Google sign-in
summary: Sign in with Google, linked to existing email accounts safely
phase: P2
order: 2
area: Accounts
effort: S
impact: M
depends_on:
- '[[QR-ACC-001|ACC-001]]'
flags: []
status: Planned
created: 2026-11-04
tags:
- qr-platform
- feature
---

# ACC-002 · Google sign-in

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P0), option(P1), option(P2), option(P3), option(P4), option(P5), option(P6), option(P7), option(P8)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

Sign in with Google, linked to existing email accounts safely

## Acceptance criteria

- New users can register with Google
- An existing email account links only after the user proves ownership

## Depends on

- [[QR-ACC-001|ACC-001]] Registration and login

## Unlocks

- Nothing yet

## Notes

- See [[QR Platform v1 - Technical Architecture Specification#11. Authentication and authorization|TAS §11]]
