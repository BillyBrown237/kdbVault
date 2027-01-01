---
type: adr
project: "[[FarmPulse]]"
adr: "004"
status: accepted
date: 2027-01-01
deciders: [Aniki]
tags: [farmpulse, adr]
---
# ADR-004 · One production engine with activity packs

**Status:** accepted · **Date:** 2027-01-01 · **Deciders:** Aniki · [[FarmPulse - Decision Log|Decision log]]

## Context and problem

The full scope covers broilers, pigs, layers, hatcheries, cattle, fish, crops, trees, bees, processing and more. One developer builds it. Should each activity have its own tables and code, or should all of them share one engine?

**Where the decision comes from.** It is settled in Aniki's own July 2026 architecture (principle P3 and section 7), which made one engine and its activity packs the heart of the product. Aniki confirmed the direction on 2027-01-01: full scope, made expandable by settings and configuration.

## Decision drivers

- Full scope, delivered by one person working with AI ([[FP-ADR-001 - Full scope delivered in ordered milestones|ADR-001]])
- The same rules for counts, costs, waiting periods and sales everywhere
- A new activity should not need a new release when the engine already knows its behaviours (NFR-021)
- Counts and money must stay provable

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| **One engine with activity packs** | Counts, costs, alerts, sync and sales are written and tested once. A new activity reuses them. A mixed farm adds up naturally | The model is more abstract. Packs need a schema, checks and versions. The first activity of a new kind still needs code |
| One module per activity | Each one is simple to read and fits its activity exactly | The same rules written many times and drifting apart. Each activity needs its own sync, screens and tests |
| Free-form records (JSON defined by each farm) | Very flexible, no model to design | The engine cannot protect a count, calculate a cost or compare two batches |

## Decision

We choose **One engine with activity packs** because almost all farm work is the same few things: a place, a run with a start and an end, movements, dated facts, treatments, outputs and money.

- Five shapes of cycle exist: group, single, litter, area, run. A sow is a cycle of one animal.
- A pack chooses behaviours that exist in code and gives them their values. **It cannot add a behaviour.** Money, permissions, sync, land and traceability are never in a pack.
- Details, examples and limits: [[FarmPulse - DD-002 Production Engine and Packs|DD-002]].

## Consequences

- Good: pigs reuse what is built for broilers, and M5 reuses both.
- Good: one place to fix a rule.
- Bad: the engine must be right before the first broiler screen. Three packs of different kinds are tried in M0.
- Bad: "no code for a new activity" is only true for behaviours that exist. DD-002 lists them honestly, with the new code each M5 activity needs.
- Bad: a screen made for every activity can feel generic. Broilers and pigs get screens in their own words.

## Confirmation

- [[FP-114]] replays a broiler batch, a pig litter and a fish pond on the same model. If one of them needs a special table for counts or costs, this decision is reviewed.
- In M5, the number of activities added with a pack only is compared with the table of DD-002.

## Links

- Design: [[FarmPulse - DD-002 Production Engine and Packs|DD-002]]
- [[FP-ADR-005 - Country packs and layered settings|ADR-005]] · [[FP-ADR-010 - Animal counts come from movements|ADR-010]]
- Stories: [[FP-108]], [[FP-109]], [[FP-114]]
