---
type: adr
project: "[[Orbit]]"
adr: "008"
status: accepted
date: 2026-11-15
deciders: [Aniki]
tags: [orbit, adr]
---
# ADR-008 · Bundle OFL-licensed fonts for the Graphite design

**Status:** accepted · **Date:** 2026-11-15 · **Deciders:** Aniki · [[Orbit - Decision Log|Decision log]]

## Context and problem

On 2026-11-15 Aniki chose the *Graphite* visual direction for Ndabo ([[ORB-122]]). It uses two typefaces: **Schibsted Grotesk** for the interface and **JetBrains Mono** for addresses, counts and keyboard hints. Ndabo works offline and loads nothing from outside its package (NFR-001, NFR-002, [[ORB-ADR-006 - Design for Chrome Web Store publication from the start|ADR-006]]), so the font files must ship inside the extension. Both fonts are licensed under the SIL Open Font License 1.1, which is not on the Engineering Standards' allowed list (MIT, Apache-2.0, BSD, ISC, MPL-2.0); the standards require an ADR for any other licence. Aniki chose Graphite after being told it would need this exception.

## Decision drivers

- The chosen design depends on these two typefaces
- No network request at run time; fonts packaged with the extension
- Licence obligations must be clear and easy to meet
- Few, maintained dependencies

## Considered options

Facts checked on 2026-11-15: Google Fonts metadata (`google/fonts`, files `ofl/schibstedgrotesk/METADATA.pb` and `ofl/jetbrainsmono/METADATA.pb`: licence "OFL"); npm registry for the Fontsource packages (licence OFL-1.1, version 5.3.0, last published 2026-07-19).

| Option | Pros | Cons |
| --- | --- | --- |
| A. **Fontsource variable packages** `@fontsource-variable/schibsted-grotesk` and `@fontsource-variable/jetbrains-mono`, pinned | One variable file per family; versioned and updatable like any dependency; licence text shipped in the package; WOFF2 files bundled by Vite | Two more dependencies; OFL-1.1 needs this exception |
| B. Copy the font files from the designers' repositories into the project | No package dependency | Manual updates; licence file to copy and keep by hand; easy to drift |
| C. System font only (the *Quiet Desk* direction) | No font files, no exception | Not the design Aniki chose |

## Decision

**A. Fontsource variable packages, pinned to exact versions.** The exception to the allowed licence list covers **font files under OFL-1.1 only**; it does not extend to code. Fonts are bundled into the extension package and never loaded from a network.

## Consequences

- Good: the chosen design ships as designed, offline, with no request to a font service.
- Good: OFL-1.1 allows bundling and redistribution with software; its conditions include keeping the copyright and licence notices with the fonts and not selling the fonts on their own. The packages carry the licence file; the extension's third-party notices list both fonts.
- Bad: two more dependencies to keep up to date; the extension grows by the size of the WOFF2 files (measured when they are added).
- Bad: a precedent for a licence outside the list; any further font needs its own decision.

## Confirmation

[[ORB-122]]: the built extension contains both fonts, interface text renders in Schibsted Grotesk with no network request (end-to-end test), and a third-party notices file lists both fonts with their licence.

## Links

- [[Engineering Standards#6. Dependencies|Engineering Standards §6]] · [[ORB-122]] · [[ORB-ADR-004 - WXT, React and TypeScript with Dexie on IndexedDB|ADR-004]]
- SIL Open Font License 1.1: https://openfontlicense.org
