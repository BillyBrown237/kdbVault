---
type: adr
project: "[[Anti-Theft App]]"
adr: 007
status: accepted
date: 2026-10-29
tags: [anti-theft, adr]
---
# ADR-007 · No stealth features in the Play Store build

**Status:** accepted · **Date:** 2026-10-29

## Context

Hidden icons, hidden notifications and silent monitoring can make an app look like stalkerware under Play policy.

## Decision

The Play build always shows its icon and notification. Stealth features ([[AT-T8|T8]], [[AT-T9|T9]], [[AT-T10|T10]]) are only considered for a separate sideload build, if at all.

## Consequences

- Lower Play rejection risk and better trust.
- Some competitors' stealth features are not matched in the Play build.
