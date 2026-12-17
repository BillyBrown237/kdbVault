---
type: adr
project: "[[Orbit]]"
adr: "003"
status: proposed
date: 2026-11-14
deciders: [Aniki]
tags: [orbit, adr]
---
# ADR-003 · Desktop browser extension, Chrome first, no mobile apps

**Status:** proposed · **Date:** 2026-11-14 · **Deciders:** Aniki · [[Orbit - Decision Log|Decision log]]

## Context and problem

On which platforms does Orbit exist, and in what order?

## Decision drivers

- The product organizes the desktop browser itself (tabs, sessions, new tab)
- Aniki can build a Chrome extension now, on the computer he already has
- One developer

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| A. Desktop extension only: Chrome first, then Brave, Edge and Firefox; mobile never on the roadmap | Smallest surface; no extra hardware; matches the brief | Saved items are not reachable from a phone |
| B. Extension plus mobile companion apps | Bookmarks everywhere | Requires sync, accounts and two more codebases |
| C. Web application plus a thin extension | Any device with a browser | Requires a server and accounts; weak tab control |

## Decision

Proposed: **A.** The interface lives on three surfaces: new-tab dashboard, toolbar popup and side panel. Browser-specific APIs sit behind one abstraction layer so other browsers can follow.

## Consequences

- Good: buildable today; no mobile work, ever.
- Bad: no phone access; three surfaces in one extension is a store-policy question if Orbit is published ([[Orbit - Brief Review]] §3.1).

## Confirmation

Revisit when PRD open question 1 (publish or personal) is answered. Waiting for Aniki to accept.

## Links

- [[Orbit - PRD]] non-goals, NFR-006
