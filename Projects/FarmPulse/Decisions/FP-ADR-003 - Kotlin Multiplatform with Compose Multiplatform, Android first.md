---
type: adr
project: "[[FarmPulse]]"
adr: "003"
status: accepted
date: 2027-01-01
deciders: [Aniki]
tags: [farmpulse, adr]
---
# ADR-003 · Kotlin Multiplatform with Compose Multiplatform, Android first

**Status:** accepted · **Date:** 2027-01-01 · **Deciders:** Aniki · [[FarmPulse - Decision Log|Decision log]]

## Context and problem

The same person builds and maintains the whole product, and the phone app is its largest part. It must run on low-end Android phones, work for weeks without internet, and reach iPhones without being written twice.

The documents named three different tools: React Native with Expo (February 2026), Flutter (July 2026), then Kotlin Multiplatform. One choice is needed before any code.

**Where the decision comes from.** Aniki, on 2027-01-01: "we will use kotlin multi platform i prefer that". Shared screens with Compose Multiplatform follow Aniki's own Kotlin Multiplatform conventions. Android first comes from the July 2026 architecture, which calls Android dominant in Cameroon.

## Decision drivers

- Aniki already knows the language and has written conventions for it
- One set of rules, screens and tests for both phones
- Full access to the phone: key store, alarms, background work
- Opens in under 3 seconds on Android 8 with 1 GB of memory (NFR-001, NFR-018)
- No paid library, and only licences allowed by the [[Engineering Standards]]

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| **Kotlin Multiplatform with Compose Multiplatform** | Aniki's choice and skills. One code for rules and screens. Direct access to Android. JetBrains declares Compose for iPhone stable since version 1.8.0 (May 2025) | Fewer ready-made libraries for iPhone. Size and speed on low-end phones not proven |
| Kotlin Multiplatform with native screens (Compose and SwiftUI) | The best feeling on iPhone. Shared rules | Every screen is built and tested twice |
| Flutter | One code. Named in the July architecture | Another language (Dart). Aniki prefers Kotlin |
| React Native with Expo | One code. Named in February | The app depends on many bridges for encryption, alarms and background work. Aniki prefers Kotlin |

## Decision

We choose **Kotlin Multiplatform with Compose Multiplatform** because Aniki prefers it and knows it, and because one person can then write each rule and each screen once.

**Android first** means:

- farmers of the pilot receive the Android app;
- the iPhone app is built and tested on the simulator at every change from M0;
- when the two need different work, Android is done first;
- the date of the iPhone publication is open ([[FarmPulse - DD-008 Mobile App and User Experience|DD-008]], question 1).

## Consequences

- Good: one language from the database to the screen on the phone, and one team convention.
- Good: the app can use Android's own tools directly, which matters for reminders and encryption.
- Bad: the calculation rules exist in Kotlin and in C#. They are kept equal by shared cases ([[FP-ADR-021 - One set of calculation cases for Kotlin and C Sharp|ADR-021]]).
- Bad: some libraries work on Android only or support iPhone late. Encryption of the database is the first example ([[FP-ADR-006 - Room as the encrypted database on the phone|ADR-006]]).
- Bad: the limit of 40 MB (NFR-018) is not proven with Compose.

## Confirmation

- [[FP-102]]: the app opens on an Android 8 emulator with 1 GB of memory and on the iPhone simulator, and its size is measured.
- [[FP-167]]: opening time, lists and battery measured on the farmers' weakest phone.
- **Look at this decision again** if the app cannot be brought under 40 MB or 3 seconds, or if encryption fails on iPhone with both libraries of ADR-006.

## Links

- Design: [[FarmPulse - DD-008 Mobile App and User Experience|DD-008]]
- Requirements: NFR-001, NFR-018, NFR-020 in the [[FarmPulse - PRD]]
- [Stable on iPhone since 1.8.0](https://blog.jetbrains.com/kotlin/2025/05/compose-multiplatform-1-8-0-released-compose-multiplatform-for-ios-is-stable-and-production-ready/), JetBrains, read on 2027-01-01
- [Supported platforms](https://kotlinlang.org/docs/multiplatform/supported-platforms.html) and [versions](https://kotlinlang.org/docs/multiplatform/compose-compatibility-and-versioning.html): 1.13.0, Android API 21 and iOS 14 at the lowest, read on 2027-01-01
