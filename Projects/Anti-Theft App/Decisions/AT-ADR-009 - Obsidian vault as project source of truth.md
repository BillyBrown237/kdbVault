---
type: adr
project: "[[Anti-Theft App]]"
adr: 009
status: accepted
date: 2026-10-29
tags: [anti-theft, adr]
---
# ADR-009 · Obsidian vault as project source of truth

**Status:** accepted · **Date:** 2026-10-29

## Context

Planning started in a Claude doc; notes now live in the Obsidian vault.

## Decision

The vault is the single source of truth: one note per feature in `Features/`, backlog views built with Bases, decisions as ADR notes.

## Consequences

- The earlier Claude doc is no longer updated.
- Conventions are recorded in `CLAUDE.md` at the vault root.
