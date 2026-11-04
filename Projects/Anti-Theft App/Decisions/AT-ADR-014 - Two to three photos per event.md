---
type: adr
project: "[[Anti-Theft App]]"
adr: 014
status: accepted
date: 2026-10-29
tags: [anti-theft, adr]
---
# ADR-014 · Two to three photos per event

**Status:** accepted · **Date:** 2026-10-29

## Context

A single frame often catches someone looking down, mid-blink or blurred, because the phone is moving in their hand.

## Decision

Each event attempts 3 front-camera photos about 0.5 s apart and uploads all that succeed (normally 2–3 usable). This is a light version of [[AT-E4|E4]] burst mode pulled into P1a; picking the best photo ([[AT-E5|E5]]) stays in P2.

## Consequences

- Much higher chance of a usable face for little extra data.
- Event model holds several photos instead of one.
