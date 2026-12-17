---
type: adr
project: "[[Orbit]]"
adr: "006"
status: proposed
date: 2026-11-14
deciders: [Aniki]
tags: [orbit, adr]
---
# ADR-006 · Design for Chrome Web Store publication from the start

**Status:** proposed · **Date:** 2026-11-14 · **Deciders:** Aniki · [[Orbit - Decision Log|Decision log]]

## Context and problem

Is Orbit a personal tool or a product to publish? On 2026-11-14 Aniki asked for an original public name, which implies publication; he did not state it outright, so this ADR stays proposed until he confirms. The answer decides whether the store's rules ([[Orbit - Brief Review]] §3.1 to §3.3) constrain the design now.

## Decision drivers

- The brief's future audience is "anyone who needs a better browser workspace"
- Store rules are cheap to respect from the first line and expensive to retrofit
- Until publication, Aniki is the only user

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| A. Personal only, ignore store rules | Total freedom | A later publication means redesigning search, widgets and permissions |
| B. **Build for yourself, within store rules from day one** | Nothing to undo later; the rules also push toward a tighter product | Some brief capabilities are ruled out or need redesign |
| C. Publish early | Early feedback | Review, support and onboarding work before the product is good for one user |

## Decision

Proposed: **B.** Concretely: one stated purpose that every feature serves; web search on the new tab only through the Chrome Search API; no code executed that is not in the package; each permission requested only when its feature is switched on. Publication itself is not scheduled.

## Consequences

- Good: no policy debt.
- Bad: the plugin system, script-capable custom widgets and the search-engine selector cannot be built as the brief describes them.

## Confirmation

Checked at each milestone's readiness review. Waiting for Aniki to confirm the intent to publish.

## Links

- [[Orbit - Brief Review]] §3.1 to §3.3 · [[Orbit - Risk Register]] R3, R4, R5
