---
type: adr
project: "[[Orbit]]"
adr: "004"
status: accepted
date: 2026-11-14
deciders: [Aniki]
tags: [orbit, adr]
---
# ADR-004 · WXT, React and TypeScript with Dexie on IndexedDB

**Status:** accepted · **Date:** 2026-11-14 · **Deciders:** Aniki · [[Orbit - Decision Log|Decision log]]

## Context and problem

Orbit is a Manifest V3 extension with three interfaces (new tab, popup, side panel), a background worker and a local database, with no server ([[ORB-ADR-002 - Local-first storage, no account for local use|ADR-002]]). Aniki's default for personal projects is ASP.NET for the backend and React/Next.js for the frontend. Which tools fit a project built in sessions of 30 minutes to 8 hours, by one developer, that must later run on Firefox?

## Decision drivers

- No backend exists before sync, so ASP.NET has nothing to do here
- Extension pages are static files in the package: no server rendering or routing
- Sessions can be as short as 30 minutes: setup and reload time must be near zero
- Chrome first, then Brave, Edge and Firefox ([[ORB-ADR-003 - Desktop browser extension, Chrome first, no mobile apps|ADR-003]])
- Aniki already works in React and TypeScript

## Considered options

Research read on 2026-11-14; sources under *Links*.

| Option | Pros | Cons |
| --- | --- | --- |
| A. **WXT + React + TypeScript**, Dexie for IndexedDB | Built on Vite with hot reload; entrypoints are files (`newtab`, `popup`, `sidepanel`, `background`) and the manifest is generated; one codebase builds for Chrome, Firefox, Edge and Safari and maps Chrome's side panel to Firefox's sidebar; official React module; released regularly in 2026; recommended as the default for new projects by every 2026 comparison read | Still versioned 0.x (0.20.24 on npm): breaking changes between minor versions are possible |
| B. Plasmo + React | React-first; many tutorials | Built on the Parcel bundler; the comparisons read report slow releases and long-open bugs; they advise it mainly for existing Plasmo projects |
| C. CRXJS (Vite plugin) + React, manifest by hand | Least abstraction, most control | A bundler plugin, not a framework: cross-browser builds, storage helpers and packaging are your own work |
| D. Next.js | Aniki's usual frontend | Designed around a server; an extension has none. Not a fit |
| E. Angular | Aniki's daily framework at work | WXT's framework modules cover React, Vue, Svelte and Solid, not Angular |

For the database: **Dexie** (version 4.4.x, released through 2026) wraps IndexedDB with declared schema versions and upgrade functions (the migrations ADR-002 needs), a React hook (`useLiveQuery`) that re-renders a component when the data it reads changes, including changes made from the background worker or another tab, and an export/import add-on. The alternative, raw IndexedDB or a thinner wrapper, means writing migrations, typing and change notification by hand.

## Decision

Proposed: **A. WXT + React + TypeScript, with Dexie on IndexedDB.**

| Layer | Choice | Status |
| --- | --- | --- |
| Extension framework and build | WXT (Vite) | Chosen |
| Interface | React + TypeScript (`strict`) | Chosen |
| Local database | Dexie on IndexedDB, behind the repository layer | Chosen |
| Reactive data in components | `dexie-react-hooks` (`useLiveQuery`); add a state library only if a real need appears | Chosen |
| Styling | Tailwind CSS with shadcn/ui components (a common pairing with WXT in the material read) | Proposed, confirm in ORB-101 |
| Tests | Vitest for units; Playwright loading the built extension for end-to-end | Proposed, confirm in ORB-101 |
| Package manager | pnpm | Proposed |
| Search library, drag-and-drop library | Not chosen: decide in the spike ([[ORB-102]]) and in [[ORB-108]], with a check of maintenance and licence per the Engineering Standards | Open |
| Backend | None before sync. If a sync server is built later, ASP.NET per Aniki's default, in a new ADR | Deferred |

## Consequences

- Good: a new entrypoint is one file; hot reload suits short sessions; Firefox later is a build target, not a rewrite; migrations and live queries come with the database library.
- Bad: WXT is pre-1.0, so pin its version and upgrade deliberately; Dexie becomes a dependency of the data layer (kept behind the repository layer so it can be replaced).
- Licences to confirm against the Engineering Standards' allowed list when each package is added in ORB-101.

## Confirmation

ORB-101 builds and loads in Chrome with these tools; ORB-102 confirms Dexie handles the real data set. Waiting for Aniki to accept.

## Links

- WXT documentation: entrypoints (wxt.dev/guide/essentials/entrypoints), comparison page (wxt.dev/guide/resources/compare), npm package `wxt` 0.20.24
- Comparisons: merginit.com "Plasmo vs WXT vs CRXJS vs Extension.js" (research dated 23 Aug 2026); dev.to "Plasmo vs CRXJS vs WXT: Which Chrome Extension Framework Should You Use in 2026?"; samy-portfolio.pages.dev "Browser extensions: Plasmo Has 12k Stars. I'm Still Recommending WXT" (2026). These are blog posts, not official sources
- Dexie: dexie.org `useLiveQuery()` documentation; npm package `dexie` 4.4.x
- [[Orbit - Brief Review]] §4.3
