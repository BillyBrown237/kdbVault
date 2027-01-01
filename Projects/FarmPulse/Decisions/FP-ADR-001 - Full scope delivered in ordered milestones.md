---
type: adr
project: "[[FarmPulse]]"
adr: "001"
status: accepted
date: 2027-01-01
deciders: [Aniki]
tags: [farmpulse, adr]
---
# ADR-001 · Full scope delivered in ordered milestones

**Status:** accepted · **Date:** 2027-01-01 · **Deciders:** Aniki · [[FarmPulse - Decision Log|Decision log]]

## Context and problem

The two sets of documents from 2026 disagree about scope. February described three activities (broilers, piglets, sows) and pushed the rest to "version 2". July described every farm activity and about thirty modules. One person builds FarmPulse, with AI.

Claude suggested a smaller scope on 2027-01-01. Aniki refused, and gave these reasons, quoted exactly:

> "it's not an app i will build one time , and today we build api's with settings and configurations hence making the app somewhat expandable so the large scope is not limiting and with AI a single dev can do the work of a whole team"

> "for tests my dad and his farmer friends will be my first free demo testers, i'm not leaving anything for later thanks"

The question is how to keep the whole scope and still give farmers something useful soon.

## Decision drivers

- Nothing is dropped: this is settled, not open for discussion
- The first testers have a broiler farm and pigs today
- A farmer must be able to use each delivery, not wait for the end
- New activities and countries should come mostly from configuration
- One person cannot build or test everything at the same moment

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| **Full scope delivered in ordered milestones** | Keeps the whole vision. Each milestone ships something usable. What the first farmers say corrects the next milestone | Most of the scope arrives late. Every milestone adds something to maintain. The plan must be reread often |
| Small first version, the rest undecided (February 2026) | Least work before the first release. Easy to explain | "Version 2" has no order and no promise. The first design ignores what comes after and may have to be rebuilt. Aniki refused it |
| Everything built, then one release | One coherent launch | No farmer feedback for a very long time. Mistakes in the base are found at the end, when they cost the most |

## Decision

We choose **full scope delivered in ordered milestones**. Decided by Aniki on 2027-01-01.

- The order is M0 Foundations, M1 Broilers, M2 Pigs, M3 Farm team and business, M4 Cooperatives and channels, M5 Other farm activities, M6 Large farms and partners, M7 Insight, voice and new countries. Goals and exit criteria are in the [[FarmPulse - Roadmap]].
- The order itself was proposed by Claude. Aniki can change it without a new ADR, as long as nothing disappears.
- "Later" always means a named milestone. Every capability of the 2026 documents has a line in the [[FarmPulse - Capability Map]].
- The design of M0 makes room for everything ([[FP-ADR-004 - One production engine with activity packs|ADR-004]], [[FP-ADR-005 - Country packs and layered settings|ADR-005]]). The code of a module is written only when its milestone starts.
- M1 is not declared finished because its screens exist. It is finished when a real batch has been followed with farmers ([[FP-169]]).

## Consequences

- Good: no wall. A farm that adds an activity or grows does not have to change tools.
- Good: the first testers are close, honest and free, and two of their activities come first.
- Good: a pack or a setting can add a lot without new code.

**What this choice costs, stated plainly:**

- Bad: it is a lot of work. On 2027-01-01 the backlog holds 157 stories and 765 points. M0 and M1, which a broiler farmer needs, are 69 stories and 304 points, so about 40%. These are estimates, and no speed has been measured yet, so nobody can give an end date.
- Bad: M0 is heavier than a small app needs. The engine, packs and sync cost 30 stories before a farmer records a first death.
- Bad: every milestone stays alive after delivery. Fixes, tests, help texts, translations and support grow with each one, for the same person.
- Bad: AI makes writing code faster. It does not make a batch grow faster, answer for a farmer or a vet, obtain a legal authorisation, or sign with an operator, a lender or a certifier. M4, M6 and parts of M3 depend on other people.
- Bad: settings do not remove the work. Each new activity still needs a pack written with someone who practises it, and a few need new behaviour in the engine.
- Bad: the designs for M4 to M7 are sketches. They will be partly wrong and must be rewritten before their milestone.
- Bad: everything depends on one person. If Aniki stops for two months, everything stops.

**Rules that limit the cost:** no story of the next milestone starts while a Must story of the current one is open, except work that waits for other people. After each milestone, the remaining ones are read again: reorder, split, rewrite.

## Confirmation

- The Capability Map has no capability without a milestone, except the ideas that nobody has decided.
- At the end of M1, compare the points planned with the time really spent. This gives the first honest date for M2 and M3. If M1 takes far longer than Aniki can accept, the order is discussed again, not the scope.
- Review this ADR at the end of each milestone.

## Links

- [[FarmPulse - Roadmap]] · [[FarmPulse - Capability Map]] · [[FarmPulse - Backlog]] · [[FarmPulse - Risk Register]]
- [[FarmPulse - DD-001 System Architecture|DD-001]], the map of modules by milestone
