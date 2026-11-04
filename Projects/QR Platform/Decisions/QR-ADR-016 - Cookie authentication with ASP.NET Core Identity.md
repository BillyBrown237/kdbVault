---
type: adr
project: "[[QR Platform]]"
adr: "016"
status: proposed
date: 2026-11-04
deciders: [Aniki]
tags: [qr-platform, adr]
---
# ADR-016 · Cookie authentication with ASP.NET Core Identity

**Status:** proposed · **Date:** 2026-11-04 · **Deciders:** Aniki · [[QR Platform - Decision Log|Decision log]]

## Context and problem

How do users authenticate between the Next.js app and the API?

## Decision drivers

- XSS resistance
- Simplicity
- No per-user vendor cost

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| Hosted IdP (Auth0, Clerk) | Features out of the box | Cost per user; data elsewhere |
| Keycloak | Full IdP | ~1 GB RAM |
| Auth.js in Next.js | Frontend-native | Identity in the frontend, against ADR-019 |
| ASP.NET Core Identity + HttpOnly cookies | Simple, secure, free | We maintain flows |

## Decision

**ASP.NET Core Identity with HttpOnly SameSite=Lax cookies**, antiforgery headers, Google sign-in, TOTP 2FA; workspaces own resources.

## Consequences

- Good: No tokens in JavaScript
- Bad: App and API must share a registrable domain

## Confirmation

Auth integration tests; ZAP authenticated scan.

## Links

[[QR Platform - DD-005 Identity and Access|DD-005]]
