---
type: adr
project: "[[Anti-Theft App]]"
adr: 004
status: accepted
date: 2026-10-29
tags: [anti-theft, adr]
---
# ADR-004 · Firebase for app tooling only

**Status:** accepted · **Date:** 2026-10-29

## Context

Firebase offers no-cost tools that suit mobile apps. The backend is .NET, so Firebase's data products would duplicate it.

## Decision

Use Firebase only for Crashlytics, App Check, Remote Config, Analytics, Performance Monitoring, App Distribution and Test Lab from P1a; Cloud Messaging, A/B Testing and In-App Messaging from P2. Do not use Firebase Auth, Firestore, Storage, Functions or Hosting.

## Consequences

- Free at any scale for the services used; Spark plan until P2.
- The .NET API verifies App Check tokens itself.
- Analytics and Crashlytics data must be declared in the privacy policy and Data safety form.
