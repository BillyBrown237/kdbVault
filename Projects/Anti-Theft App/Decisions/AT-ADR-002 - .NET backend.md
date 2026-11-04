---
type: adr
project: "[[Anti-Theft App]]"
adr: 002
status: accepted
date: 2026-10-29
tags: [anti-theft, adr]
---
# ADR-002 · .NET backend

**Status:** accepted · **Date:** 2026-10-29

## Context

The app needs an API for accounts, event upload, history and email alerts. Options were Firebase (Auth, Firestore, Storage, Functions) or an own API.

## Decision

Build the backend as an ASP.NET Core Web API with EF Core and PostgreSQL.

## Consequences

- Full control over data, costs and hosting; skills reused across personal projects.
- Auth, storage, email and hosting must be set up and run by us (see [[AT-ADR-010 - Photo storage]], [[AT-ADR-011 - Hosting]]).
