---
type: adr
project: "[[Mboa Safe]]"
adr: "002"
status: accepted
date: 2026-11-13
deciders: [Aniki]
tags: [mboa-safe, adr]
---
# ADR-002 · One shared UI for both platforms

**Status:** accepted · **Date:** 2026-11-13 · **Deciders:** Aniki · [[Mboa Safe - Decision Log|Decision log]]

## Context and problem
Is the user interface written once and shared by Android and iOS, or written separately for each platform (Jetpack Compose on Android, SwiftUI on iOS) on top of shared Kotlin logic? Kotlin Multiplatform allows both. Boreas shares logic and UI and keeps thin native shells. The design brief ([[Mboa Safe - Brief#6. Design brief|Brief §6]]) describes simple screens with the same layout on both platforms.

**Revision 2026-11-13:** reworded for Compose Multiplatform after Aniki chose the stack; the decision itself is unchanged and matches his choice ("Kotlin Multiplatform with Compose").

## Decision drivers
- One developer; every screen written twice is double the work and double the review of safety-critical text layout
- The screens are lists and text; neither platform's special components are needed
- Users must find the same thing in the same place whichever phone they borrow in an emergency (NFR-007)
- Swift and SwiftUI are not among Aniki's skills
- Platform conventions that users rely on (back gesture, status bar, safe areas, the dialer) must still feel right

## Considered options
| Option | Pros | Cons |
| --- | --- | --- |
| One shared UI in Compose Multiplatform, platform differences only where a convention requires it | One implementation of each screen; identical guide layout on both platforms; no SwiftUI to learn; the Boreas approach | Looks slightly less native on iOS; a few platform-specific pieces remain (safe areas, status bar, back gesture, dialer hand-off) |
| Shared Kotlin logic, native UI per platform (Jetpack Compose and SwiftUI) | Each app follows its platform's look exactly | Two UIs to build, test and keep in step; SwiftUI is a new skill; no benefit for text screens |
| Shared Compose UI with native iOS screens mixed in where wanted | Flexibility later | Two UI toolkits in one app with no present need |

## Decision
We choose **One shared UI in Compose Multiplatform, platform differences only where a convention requires it**: the same screens, typography and colours on Android and iOS, with platform behaviour kept for back navigation, status bar, safe areas, system font scaling, the screen reader and the hand-off to the dialer. The Android shell is one Activity; the iOS shell is the app entry point and one root view controller hosting the Compose UI.

**Decided by Aniki on 2026-11-13** (his words, relayed after he read the planning report).

## Consequences
- Good: One design brief, one set of components, one place to fix a readability problem
- Good: The same manual test script runs on both platforms (NFR-007)
- Bad: Accessibility on iOS (VoiceOver with Compose) must be verified on a real device, not assumed (story [[MBS-130]])
- Bad: The visual style is the app's own, so it must be good enough to be trusted without borrowing the platform's look

## Confirmation
The manual test script of story [[MBS-130]] passes unchanged on iOS after passing on Android. Platform-specific code stays limited to the cases named in the decision; reviewed when story [[MBS-129]] is done.

## Links
- [[Mboa Safe - Brief#6. Design brief|Brief §6]]
- [[MBS-ADR-001 - Kotlin Multiplatform with Compose Multiplatform as the tech stack|MBS-ADR-001]]
