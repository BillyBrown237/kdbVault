---
type: adr
project: "[[Anti-Theft App]]"
adr: 005
status: accepted
date: 2026-10-29
tags: [anti-theft, adr]
---
# ADR-005 · Google sign-in with API-issued tokens

**Status:** accepted · **Date:** 2026-10-29

## Context

Evidence must belong to an account so it survives reinstall ([[AT-A19|A19]]).

## Decision

The phone signs in with Google; the .NET API validates the Google ID token and issues its own JWT. Every app request also carries an App Check token.

## Consequences

- No passwords to store.
- Users without a Google account cannot use the app (acceptable on Android).
