---
type: adr
project: "[[Anti-Theft App]]"
adr: 001
status: accepted
date: 2026-10-29
tags: [anti-theft, adr]
---
# ADR-001 · Native Android app in Kotlin + Compose

**Status:** accepted · **Date:** 2026-10-29

## Context

The app's launch-critical parts (failed-unlock detection, silent capture over the lock screen, boot re-arming, background upload) are Android platform code. The alternative was a Capacitor UI (reusing Angular skills) with a native plugin.

## Decision

Build the Android app natively in Kotlin with Jetpack Compose (single activity, MVVM, Hilt, coroutines).

## Consequences

- No bridge in front of the riskiest code; direct access to DeviceAdminReceiver, CameraX, WorkManager.
- Kotlin and Compose must be learned (prep task for November–December).
- iOS is out of scope anyway (no protection possible), so cross-platform brings little.
