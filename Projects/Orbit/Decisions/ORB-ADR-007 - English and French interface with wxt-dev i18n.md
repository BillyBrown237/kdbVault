---
type: adr
project: "[[Orbit]]"
adr: "007"
status: accepted
date: 2026-11-14
deciders: [Aniki]
tags: [orbit, adr]
---
# ADR-007 · English and French interface with wxt-dev i18n

**Status:** accepted · **Date:** 2026-11-14 · **Deciders:** Aniki · [[Orbit - Decision Log|Decision log]]

## Context and problem

On 2026-11-14 Aniki stated that the product must be in both English and French ([[Orbit - PRD|PRD]] NFR-008). The Engineering Standards already forbid user-facing strings outside message files. Which mechanism holds and serves the translations, starting with the manifest's name and description in [[ORB-101]]?

## Decision drivers

- Every user-facing string, including the manifest's name and description, in English and French
- No code or file fetched from outside the package ([[ORB-ADR-006 - Design for Chrome Web Store publication from the start|ADR-006]])
- Type-checked message keys, so a missing translation fails the build or a test, not the user
- Few dependencies; Firefox later ([[ORB-ADR-003 - Desktop browser extension, Chrome first, no mobile apps|ADR-003]])

## Considered options

Sources read on 2026-11-14: WXT guide *I18n* (wxt.dev/guide/essentials/i18n) and the `@wxt-dev/i18n` page (wxt.dev/i18n).

| Option | Pros | Cons |
| --- | --- | --- |
| A. The browser's own `i18n` API with `_locales/<lang>/messages.json` | No dependency; localizes the manifest and CSS; loaded synchronously | Verbose JSON format; no type safety for keys; no plurals |
| B. **`@wxt-dev/i18n`** (version 0.2.8, MIT, released 2026-10) | A typed wrapper over option A: same browser mechanism, so it also localizes the manifest; YAML message files; plural forms; message keys type-checked; a WXT module from the same maintainers | One small dependency, pre-1.0; like option A, the language follows the browser and cannot be switched inside the extension |
| C. A general library such as i18next | Language switch inside the extension; rich formatting | Cannot localize the manifest; translations bundled into every entrypoint; a larger dependency |

## Decision

**B. `@wxt-dev/i18n`**, chosen by Aniki on 2026-11-14. Messages live in `src/locales/en.yml` and `src/locales/fr.yml`; English is the default locale (`default_locale: en`). Interface code reads them only through the platform layer (`src/platform/i18n.ts`).

## Consequences

- Good: the manifest, interface and later CSS share one set of message files; a missing key is a type error; no extra bundle per entrypoint.
- Good: the extension follows the browser's language, which is what Chrome users expect.
- Bad: a user cannot pick French inside Ndabo while Chrome is in English. If that becomes a need, a new ADR is required.
- Bad: one more pre-1.0 dependency to upgrade deliberately; its version is pinned.
- French copy is written by Claude and reviewed by Aniki.

## Confirmation

A unit test fails if `fr.yml` and `en.yml` do not have the same keys or contain an empty message; an end-to-end test opens the popup with Chrome in French and checks the French text ([[ORB-101]]).

## Links

- [[Orbit - PRD]] NFR-008 · [[ORB-ADR-004 - WXT, React and TypeScript with Dexie on IndexedDB|ADR-004]]
- WXT guide *I18n*: https://wxt.dev/guide/essentials/i18n · `@wxt-dev/i18n`: https://wxt.dev/i18n
