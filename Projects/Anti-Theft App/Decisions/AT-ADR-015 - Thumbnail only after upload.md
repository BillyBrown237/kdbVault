---
type: adr
project: "[[Anti-Theft App]]"
adr: 015
status: accepted
date: 2026-10-29
tags: [anti-theft, adr]
---
# ADR-015 · Thumbnail only after upload

**Status:** accepted · **Date:** 2026-10-29

## Context

Budget phones have little storage, and full photos left on a stolen phone are a privacy risk. The in-app intruder log ([[AT-E19|E19]]) still needs something to show.

## Decision

After an event uploads successfully, its full photos are deleted from the phone. An encrypted thumbnail stays for the intruder log; opening an event loads the full photos from the server.

## Consequences

- Small storage footprint; less evidence exposed on the device.
- Viewing full photos needs network.
- Events not yet uploaded keep their full photos (encrypted) until upload succeeds.
