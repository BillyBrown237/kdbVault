---
type: adr
project: "[[Anti-Theft App]]"
adr: 012
status: accepted
date: 2026-10-29
tags: [anti-theft, adr]
---
# ADR-012 · Minimum Android 8.1 (API 27)

**Status:** accepted · **Date:** 2026-10-29

## Context

Showing a screen over the lock screen has clean dedicated APIs (`setShowWhenLocked`, `setTurnScreenOn`) from Android 8.1. Older versions need deprecated window flags that behave inconsistently across manufacturers.

## Decision

The app supports Android 8.1 (API 27) and newer.

## Consequences

- One capture code path instead of two.
- Covers Android Go phones (Itel, Tecno entry models); excludes a small share of very old phones.
- RAM floor (2 GB proposed) still to validate in the prototype.
