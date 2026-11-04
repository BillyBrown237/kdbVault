---
type: adr
project: "[[Anti-Theft App]]"
adr: 003
status: accepted
date: 2026-10-29
tags: [anti-theft, adr]
---
# ADR-003 · Next.js web dashboard

**Status:** accepted · **Date:** 2026-10-29

## Context

The P2 web dashboard ([[AT-A9|A9]]) lets owners see events, maps and send remote commands from any browser.

## Decision

Build the dashboard in Next.js (React), calling the same .NET API.

## Consequences

- Matches the standard stack for personal projects (.NET + React/Next.js).
- No Next.js work before P2.
