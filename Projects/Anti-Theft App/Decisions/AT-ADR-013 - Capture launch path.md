---
type: adr
project: "[[Anti-Theft App]]"
adr: 013
status: accepted
date: 2026-10-29
tags: [anti-theft, adr]
---
# ADR-013 · Capture launch path

**Status:** accepted · **Date:** 2026-10-29

## Context

When a wrong PIN is entered, `DeviceAdminReceiver` is notified in the background. Since Android 10, background apps cannot open screens, and camera/location access is limited to apps in use. Options: (1) lock-screen activity launched with the "display over other apps" permission; (2) full-screen intent notification; (3) always-on camera foreground service.

## Decision

Primary path: the receiver opens a transparent activity over the lock screen (`setShowWhenLocked`, `setTurnScreenOn`); the "display over other apps" (`SYSTEM_ALERT_WINDOW`) permission allows this background launch. Camera and location are used while that activity is visible. Fallback: a full-screen intent notification that opens the same activity. The always-on camera service is a last resort only if both fail on a key brand.

## Consequences

- Only foreground camera and location permissions are needed in P1a: no background location declaration.
- Onboarding gains one permission step (display over other apps), shown in the health check.
- Full-screen intents are granted by default only to calling/alarm apps since Android 14, so the fallback needs the user to enable it.
- Both paths are verified on real phones in the [[Anti-Theft App - Capture Prototype Plan|capture prototype]] before building on them.
