---
type: adr
project: "[[Mboa Safe]]"
adr: "001"
status: accepted
date: 2026-11-13
deciders: [Aniki]
tags: [mboa-safe, adr]
---
# ADR-001 · Kotlin Multiplatform with Compose Multiplatform as the tech stack

**Status:** accepted · **Date:** 2026-11-13 · **Deciders:** Aniki · [[Mboa Safe - Decision Log|Decision log]]

## Context and problem
Mboa Safe is an offline, text-heavy guide for Android and iOS, built by one developer. Which technology is the app built with? The choice is hard to undo: it fixes the language, the tooling and how iOS work is done. Aniki works on Windows today and gets a MacBook later. Boreas, the model, uses Kotlin Multiplatform with Compose Multiplatform.

**Revision 2026-11-13:** the first version of this ADR proposed React Native with Expo. Aniki read it and chose Kotlin Multiplatform with Compose Multiplatform instead. The ADR was still `proposed`, so it was rewritten in place and its file renamed; React Native stays below as a considered option.

## Decision drivers
- Aniki's preference, stated on 2026-11-13: Kotlin Multiplatform with Compose
- Aniki's skills: Kotlin, React Native and TypeScript; he lists neither Flutter nor Swift
- One developer: one codebase and little platform-specific code
- The app is simple: bundled content, lists and text, a dialer link, two languages
- iOS: building for iOS needs a Mac with Xcode (JetBrains quickstart, read 2026-11-13)
- Low-end Android phones: start-up time and download size matter (NFR-005)
- Boreas proves this stack for this kind of app, built by one developer

## Considered options
| Option | Pros | Cons |
| --- | --- | --- |
| Kotlin Multiplatform + Compose Multiplatform (as in Boreas) | Aniki's choice; proven for this kind of app by Boreas; on Android the result is a native Compose app, which suits low-end phones; Compose Multiplatform for iOS is declared stable since version 1.8.0 (source in §F); Kotlin is one of Aniki's languages and the Engineering Standards have a Kotlin section (§3.3) | Aniki has not shipped Compose Multiplatform on iOS; the Boreas author reports that iOS (status bar, Xcode build phases) was where he needed the most help; Firebase has no official Kotlin Multiplatform SDK (see MBS-ADR-008); all iOS work waits for the Mac |
| React Native with Expo (TypeScript) | Aniki's daily mobile skill at work; cloud builds for iOS (Expo free plan, source in §F); large ecosystem | Not his preference for this project; a JavaScript runtime ships in the app, with size and cold-start cost to measure on low-end phones; differs from the model |
| Flutter | One codebase, own rendering | Dart and Flutter are not among Aniki's listed skills; no section in the Engineering Standards |
| Two native apps (Kotlin + Swift) | Best platform fit | Two codebases and two UIs for one developer; Swift is not among Aniki's skills |

## Decision
We choose **Kotlin Multiplatform + Compose Multiplatform (as in Boreas)**: business logic and UI are shared, with a thin Android shell and a thin iOS shell.

**Decided by Aniki on 2026-11-13** (his words, relayed after he read the planning report).

## Consequences
- Good: Follows the model app closely, so its structure and lessons apply
- Good: Native Compose on Android, the platform most users have
- Good: On Windows, today, the Android target can already be created, built and run: the JetBrains quickstart ties only iOS to macOS (read 2026-11-13). Whether to start Android work before the MacBook is Aniki's call; the plan still assumes implementation starts with the MacBook
- Bad: The iOS target, Xcode, signing, TestFlight and every iOS story wait for the MacBook
- Bad: Aniki's first Compose Multiplatform iOS app: expect learning time in the iOS group (epic MBS-E07)
- Bad: Firebase needs a deliberate integration approach on iOS (MBS-ADR-008), including extra work for readable Kotlin crash reports
- Note: the Engineering Standards §3.3 covers Kotlin for Android only; the same rules (explicit visibility, `const val`, structured concurrency) are applied to shared code

## Confirmation
Story [[MBS-101]] proves the project builds and runs on Android. Story [[MBS-128]] proves the iOS build on the MacBook. Story [[MBS-116]] measures cold start and size on the reference low-end phone; a missed target leads to optimisation work, not to a change of stack.

## Links
- [[Mboa Safe - Brief#4. Constraints and assumptions|Brief §4]]
- [[Mboa Safe - Competitor Research#A. The model: Boreas (Poland)|Competitor Research §A]] and [[Mboa Safe - Competitor Research#F. Store accounts and tooling facts|Competitor Research §F]]
- [[Engineering Standards#3.3 Kotlin (Android)|Engineering Standards §3.3]]
- [JetBrains: Kotlin Multiplatform quickstart](https://kotlinlang.org/docs/multiplatform/quickstart.html) (read 2026-11-13)
