---
type: adr
project: "[[Mboa Safe]]"
adr: "005"
status: accepted
date: 2026-11-13
deciders: [Aniki]
tags: [mboa-safe, adr]
---
# ADR-005 · A content module and a UI module with feature packages

**Status:** accepted · **Date:** 2026-11-13 · **Deciders:** Aniki · [[Mboa Safe - Decision Log|Decision log]]

## Context and problem
How is the Kotlin Multiplatform project organised? Boreas splits every feature into three Gradle modules (domain, data, presentation) with no compile-time dependency between features. Is that worth it for Mboa Safe, which has seven screens, bundled content, no database and one developer? Aniki called this a simple project; his standing preferences are a clean separation of concerns, explicit access modifiers and named constants.

**Revision 2026-11-13:** redone for Kotlin Multiplatform after Aniki chose the stack; the earlier text compared folder layouts of a React Native app. File renamed.

## Decision drivers
- Tier S, one developer: structure must cost less than it saves (build time, Gradle files, ceremony per story)
- Clean separation of concerns: content logic (model, loading, validation, search) must not know about the UI, and the UI must not know about Firebase
- Boundaries enforced by the compiler are better than boundaries kept by discipline
- Each story should touch one obvious place
- Explicit visibility everywhere; `internal` by default so features cannot reach into each other
- The structure should not block growth (more entries, a third language, a new feature)

## Considered options
| Option | Pros | Cons |
| --- | --- | --- |
| Per-feature domain, data and presentation Gradle modules, as in Boreas | Hardest boundaries; features cannot depend on each other at compile time; scales to many features | Around twenty Gradle modules for seven screens; a "data" layer that would wrap a bundled file; slower builds and much boilerplate for one developer |
| One shared module with feature packages | Fewest files; fastest to start; one Gradle module to configure for both platforms | Separation rests on discipline and `internal` visibility, which does not stop packages of the same module from using each other; content logic can leak into the UI |
| A few modules: a pure-Kotlin `content` module (model, loading, validation, search), a `telemetry` module (our own interface to analytics, crash reporting and remote flags), and one shared UI module with one package per feature; thin `androidApp` and `iosApp` shells | The two boundaries that matter are enforced by the compiler: content logic has no UI dependency and is unit-tested alone; the UI sees Firebase only through our interface; still only three shared modules | Features inside the UI module are separated by packages and `internal` visibility only; slightly more Gradle setup than one module |

## Decision
We choose **A few modules: a pure-Kotlin `content` module (model, loading, validation, search), a `telemetry` module (our own interface to analytics, crash reporting and remote flags), and one shared UI module with one package per feature; thin `androidApp` and `iosApp` shells**. Feature packages in the UI module: home, guide, numbers, search, settings, about, onboarding. Inside a feature package, the screen (Compose) and its state holder are separate files; a feature never imports another feature's internals. Conventions for all shared code: Kotlin explicit API mode, `internal` unless a declaration must be public, `const val` or typed configuration objects for every size, limit and key, and regions in the order of the Engineering Standards where a file is long enough to need them.

The Boreas layering is not adopted in full: with bundled content, no database and one developer, most of its modules would be empty shells. If the app gains a real data layer or a second developer, a new ADR revisits this.

**Accepted by Aniki on 2026-11-13.**

## Consequences
- Good: Content rules and search are testable without a device or Compose
- Good: Replacing or removing Firebase touches one module
- Good: Little structure to maintain; stories map to a module and a package
- Bad: Feature-to-feature isolation inside the UI module is by convention and a static-analysis rule, not by the compiler
- Bad: Differs from Boreas, so its module graph cannot be copied as is

## Confirmation
Story [[MBS-102]] sets up the modules, explicit API mode and the static-analysis rule on feature imports. Review when the app first exceeds about ten screens or gains a database or a backend.

## Links
- [[Engineering Standards#3.3 Kotlin (Android)|Engineering Standards §3.3]]
- [[Mboa Safe - Competitor Research#A. The model: Boreas (Poland)|Competitor Research §A]]
- [[MBS-ADR-008 - Firebase behind our own interface, official SDKs per platform|MBS-ADR-008]]
