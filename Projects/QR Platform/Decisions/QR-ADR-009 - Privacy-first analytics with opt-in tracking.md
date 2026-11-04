---
type: adr
project: "[[QR Platform]]"
adr: "009"
status: accepted
date: 2026-11-04
deciders: [Aniki]
tags: [qr-platform, adr]
---
# ADR-009 · Privacy-first analytics with opt-in tracking

**Status:** accepted · **Date:** 2026-11-04 · **Deciders:** Aniki · [[QR Platform - Decision Log|Decision log]]

## Context and problem

What can owners learn about scans, and what must never be possible?

## Decision drivers

- Owner usefulness
- Scanner privacy (no consent relationship)
- Legal exposure

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| Full tracking (IP, cookies, fingerprints) | Rich data | Invasive; legal risk; against principles |
| Aggregates with daily-salted hashes; opt-in for precise location and pixels | Useful and private | No exact long-period uniques |

## Decision

**Aggregates by default; no raw IP stored; daily-salted per-code hashes; precise location and third-party pixels only per code, opt-in, with scanner consent.**

## Consequences

- Good: Strong privacy story
- Bad: Less data than competitors offer

## Confirmation

CI privacy scan for IP patterns; DPIA review.

## Links

[[QR Platform - DD-004 Scan Analytics and Privacy|DD-004]] · [[QR Platform - Data Protection Impact Assessment|DPIA]]
