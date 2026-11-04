---
type: adr
project: "[[QR Platform]]"
adr: "013"
status: accepted
date: 2026-11-04
deciders: [Aniki]
tags: [qr-platform, adr]
---
# ADR-013 · Obsidian vault as project source of truth

**Status:** accepted · **Date:** 2026-11-04 · **Deciders:** Aniki · [[QR Platform - Decision Log|Decision log]]

## Context and problem

Where do project documents live?

## Decision drivers

- One place for all knowledge
- Linkable, versionable

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| Scattered chats and docs | No setup | Lost decisions |
| Obsidian vault | Linked notes, live views | Not shared with collaborators by default |

## Decision

**The kdb vault under `Projects/QR Platform/`**, structured per [[QR-ADR-020 - Documentation system|ADR-020]].

## Consequences

- Good: Single source of truth
- Bad: Must share explicitly when a collaborator joins

## Confirmation

Documents linked from the project home note.

## Links

—
