---
type: adr
project: "[[QR Platform]]"
adr: "020"
status: accepted
date: 2026-11-04
deciders: [Aniki]
tags: [qr-platform, adr]
---
# ADR-020 · Documentation system

**Status:** accepted · **Date:** 2026-11-04 · **Deciders:** Aniki · [[QR Platform - Decision Log|Decision log]]

## Context and problem

How should project knowledge be organized so it stays rigorous as the project grows?

## Decision drivers

- Decisions traceable from vision to code
- Each document has one job
- Works for one person now, a team later

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| One large specification | Single file | Mixes why, what and how; hard to review or keep current |
| Purpose-specific documents with traceability | Reviewable units; clear ownership | More files to maintain |

## Decision

**A document system:** PR/FAQ (why) → PRD with requirement IDs (what) → design docs with alternatives (how) → ADRs (decisions) → SLOs, threat model, DPIA (quality) → runbooks and postmortems (operations) → epics and stories with Given/When/Then traced to requirements (delivery). Rules in [[QR Platform - Engineering Standards#2. Documentation system|Engineering Standards §2]].

## Consequences

- Good: Every story traces to a requirement and a design
- Good: Reviews are focused
- Bad: Discipline to keep documents current

## Confirmation

Traceability script: every requirement has a story; every link resolves.

## Links

[[QR Platform - Engineering Standards|Engineering Standards]]
