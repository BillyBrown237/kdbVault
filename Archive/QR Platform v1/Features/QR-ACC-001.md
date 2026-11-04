---
type: feature
project: '[[QR Platform]]'
id: ACC-001
feature: Registration and login
summary: Email and password accounts with confirmation, reset and cookie sessions
phase: P2
order: 1
area: Accounts
effort: L
impact: H
depends_on:
- '[[QR-FND-004|FND-004]]'
- '[[QR-FND-007|FND-007]]'
flags:
- Security
status: Planned
created: 2026-11-04
tags:
- qr-platform
- feature
---

# ACC-001 · Registration and login

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P0), option(P1), option(P2), option(P3), option(P4), option(P5), option(P6), option(P7), option(P8)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

Email and password accounts with confirmation, reset and cookie sessions

## Acceptance criteria

- Register, confirm email, log in, log out, forgot and reset password
- Session cookie is HttpOnly, Secure, SameSite=Lax; antiforgery header required on state changes
- Lockout after repeated failures; generic error messages that don't reveal whether an email exists

## Depends on

- [[QR-FND-004|FND-004]] Database schemas and migrator
- [[QR-FND-007|FND-007]] Backend CI/CD

## Unlocks

- [[QR-ACC-002|ACC-002]] Google sign-in
- [[QR-ACC-003|ACC-003]] Two-factor authentication
- [[QR-ACC-004|ACC-004]] Workspaces and access checks
- [[QR-DSH-001|DSH-001]] Dashboard shell

## Notes

- See [[QR Platform v1 - Technical Architecture Specification#11. Authentication and authorization|TAS §11]] · [[QR-ADR-016 - Cookie authentication with ASP.NET Core Identity|ADR-016]]
