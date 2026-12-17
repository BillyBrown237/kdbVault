---
type: adr
project: "[[Orbit]]"
adr: "002"
status: proposed
date: 2026-11-14
deciders: [Aniki]
tags: [orbit, adr]
---
# ADR-002 · Local-first storage, no account for local use

**Status:** proposed · **Date:** 2026-11-14 · **Deciders:** Aniki · [[Orbit - Decision Log|Decision log]]

## Context and problem

Where does the user's data live, and does using Orbit require an account?

## Decision drivers

- Users own their data and are never trapped (brief)
- Works offline wherever technically possible
- No server to build or pay for at the start; the first user is Aniki alone
- Synchronization must remain possible later

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| A. Local database in the browser (IndexedDB preferred) as the source of truth; sync a separate, optional capability later | No server, no account, offline, private | Data is lost if the extension is removed; no multi-device use until sync exists |
| B. Cloud backend with accounts from the start | Multi-device, backup for free | Needs a server, identity and funding before any value; contradicts "no mandatory account" |
| C. Browser's built-in extension sync storage | No server | About 100 KB in total per Chrome's documentation (read 2026-11-14): far too small |

## Decision

Proposed: **A.** Local storage is the primary source of truth; cloud synchronization is a separate capability the application does not depend on, as the brief states.

## Consequences

- Good: zero running cost; full offline use; nothing leaves the device.
- Bad: backup becomes the product's responsibility. Removing the extension clears its data, so automatic backup to a file is needed early ([[Orbit - Risk Register]] R2, [[Orbit - Brief Review]] §3.4).

## Confirmation

Export → wipe → import round-trip test (PRD NFR-003). Waiting for Aniki to accept.

## Links

- [[Orbit - PRD]] G3, FR-003, FR-010
