---
type: adr
project: "[[Anti-Theft App]]"
adr: 006
status: accepted
date: 2026-10-29
tags: [anti-theft, adr]
---
# ADR-006 · Phone-generated event IDs

**Status:** accepted · **Date:** 2026-10-29

## Context

Events are queued offline and retried ([[AT-A2|A2]]); retries must not create duplicates.

## Decision

The phone generates a unique id for each event; the API treats create and upload as idempotent on that id.

## Consequences

- Safe retries from WorkManager.
- IDs must be globally unique (UUID).
