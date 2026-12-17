---
type: adr
project: "[[Orbit]]"
adr: "005"
status: accepted
date: 2026-11-14
deciders: [Aniki]
tags: [orbit, adr]
---
# ADR-005 · Three container levels - Space, Collection, Item

**Status:** accepted · **Date:** 2026-11-14 · **Deciders:** Aniki (delegated the choice to Claude's recommendation on 2026-11-14) · [[Orbit - Decision Log|Decision log]]

## Context and problem

The brief lists five levels (Workspace → Space → Collection or Stack → Folder → Item) and says Workspace and Space need not be two levels in the final interface. The hierarchy is the core of the data model and must be fixed before the first schema.

## Decision drivers

- Fewer concepts to learn, name and build
- Saving a page must not require choosing among five levels
- The model must still allow deep organization where a user wants it
- The first user is one person with a handful of projects

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| A. Five levels as in the brief | Maximum structure | Two near-identical top levels; five things to pick when saving; five entity types to build |
| B. **Space → Collection → Item**, where a collection may contain collections | Three concepts; nesting gives the brief's "Folder" without a new entity; matches how browsers already nest bookmark folders, so import is direct | The top level cannot itself be grouped |
| C. Flat list with tags only | Simplest storage | No place to "open a project"; sessions and dashboards have nothing to attach to |

## Decision

**B.** One top-level container called **Space** (the brief's Workspace and Space merged). A space holds **Collections**. A collection holds **Items** and may hold other collections (the brief's Folder). Items are resources of any type. The maximum nesting depth is set in the spike ([[ORB-102]]).

## Consequences

- Good: three words in the interface, the glossary and the code; Chrome bookmark folders import one-to-one.
- Bad: if grouping of spaces is ever needed (for example Personal and Work each holding several spaces), it needs a new ADR; a "space group" can be added above without changing the levels below.

## Confirmation

The spike ([[ORB-102]]) models Aniki's real bookmarks this way. If it does not fit, a new ADR supersedes this one.

## Links

- [[Orbit - Glossary]] · [[Orbit - Brief Review]] §3.6
