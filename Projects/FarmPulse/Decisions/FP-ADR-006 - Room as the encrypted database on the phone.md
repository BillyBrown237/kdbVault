---
type: adr
project: "[[FarmPulse]]"
adr: "006"
status: proposed
date: 2027-01-01
deciders: [Aniki]
tags: [farmpulse, adr]
---
# ADR-006 · Room as the encrypted database on the phone

**Status:** proposed · **Date:** 2027-01-01 · **Deciders:** Aniki · [[FarmPulse - Decision Log|Decision log]]

## Context and problem

All daily work happens on the phone's database, and it must be encrypted (FR-059, NFR-010), because phones are lost, stolen and borrowed. The library must work on Android and iPhone from the same Kotlin code ([[FP-ADR-003 - Kotlin Multiplatform with Compose Multiplatform, Android first|ADR-003]]).

Room is the library Aniki already uses in the Kotlin Multiplatform conventions. SQLCipher is the usual way to encrypt an SQLite file. **The two together are proven on Android, not on iPhone.**

**Where the decision comes from.** Proposed by Claude on 2027-01-01. **It waits for two things:** the result of [[FP-123]], then Aniki's yes or no.

## Decision drivers

- The file must be unreadable without its key, on both platforms
- A record and its line in the change log are saved in one transaction ([[FP-ADR-007 - Sync by change log and movements, never totals|ADR-007]])
- Updates of the structure must never lose a record
- Lists in under 1 second with 10,000 records (NFR-002, NFR-005)
- A library that is maintained, free, and known to Aniki

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| **Room with SQLCipher** | Aniki's convention. Queries checked at build time. Maintained by Google for Android and iPhone. SQLCipher documents its use with Room 2 and Room 3 on Android | No official support on iPhone found. One developer saw the iPhone file stay readable |
| SQLDelight with SQLCipher | Encryption on both platforms is documented by Touchlab | New to Aniki. Queries and changes of structure are written in SQL files |
| Room, and encryption of only the sensitive fields | No SQLCipher needed | Names, counts and dates stay readable. Encrypted fields cannot be searched or added up |
| Room without encryption, trusting the phone's own encryption | Nothing to build | Does not meet NFR-010 |

## Decision

We choose **Room with SQLCipher** because it fits Aniki's conventions and is documented on Android, **on condition that [[FP-123]] proves it on a real iPhone**. If it does not within the time limit of that story (3 working days proposed), we use *SQLDelight with SQLCipher* on both platforms, and this ADR is replaced.

What FP-123 must settle:

1. **Android:** Room 3 with the `SQLCipherDriver` of SQLCipher for Android.
2. **iPhone:** two ways to try. A driver linked with SQLCipher, or the community driver Sealite, which covers both platforms but is very young (3 stars, 25 commits on the day it was read) and says that its library for real iPhones has been built but not run.
3. **Which Room:** Google's multiplatform guide now describes Room 3, published on 2026-07-01, with new package names. Aniki's conventions still use the names of Room 2. Proposed: start with Room 3, because a later move would touch every table.

## Consequences

- Good: one library and one set of tables for both platforms.
- Good: the choice is made by a test on real files, before any feature depends on it.
- Bad: on iPhone we would rely on a young driver, or on one we maintain.
- Bad: Room 3 works only through its new driver interface, so older examples and libraries do not apply.
- Bad: SQLCipher adds to the size of the app and to the time of each query. Both are measured in FP-123.
- SQLCipher's free edition asks for its notice to be shown in the app. Its licence is of the BSD family, which is allowed.

## Confirmation

- FP-123: a known word is saved, the file is copied to the Mac, the word cannot be found in it, and an ordinary SQLite tool cannot open it. On an Android phone **and on a real iPhone**, not only on the simulator.
- The same check stays in the automatic build for [[FP-124]].
- Aniki writes *accepted* here, with the date and the versions, or refuses.

## Links

- Design: [[FarmPulse - DD-008 Mobile App and User Experience|DD-008]], section 4.3 · [[FarmPulse - Threat Model|Threat Model]], T4 and T5
- Sources, all read on 2027-01-01:
  - [Room for Kotlin Multiplatform](https://developer.android.com/kotlin/multiplatform/room) and [Room 3 releases](https://developer.android.com/jetpack/androidx/releases/room3): latest stable 3.0.3 of 2026-09-09
  - [SQLCipher for Android](https://github.com/sqlcipher/sqlcipher-android): Room 2 and Room 3, Android API 23 and later
  - Zetetic, 2025-03-24: "SQLCipher does not currently support iOS through Kotlin Multi Platform" ([forum](https://discuss.zetetic.net/t/sqlcipher-encryption-not-applied-to-room-database-for-ios/6875)). No newer official answer was found for Room 3 on iPhone ([forum](https://discuss.zetetic.net/t/support-for-room-3-0/7183))
  - [Sealite](https://github.com/pasichdev/sealite), version 1.0.2, Apache-2.0
  - [SQLDelight with SQLCipher](https://touchlab.co/multiplatform-encryption-with-sqldelight-and-sqlcipher), Touchlab
  - [SQLCipher licence](https://www.zetetic.net/sqlcipher/license/)
