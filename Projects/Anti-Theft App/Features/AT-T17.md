---
type: feature
project: '[[Anti-Theft App]]'
id: T17
feature: Onboarding and permissions flow
summary: Step-by-step activation of Device Admin, camera, location and battery exemption, with plain-language reasons; blocks 'Armed' until checks are green
phase: P1a
order: 14
area: Anti-tamper
effort: M
impact: H
depends_on:
- '[[AT-A19|A19]]'
- '[[AT-T3|T3]]'
- '[[AT-T4|T4]]'
flags:
- Policy
status: Planned
created: '2026-10-29'
tags:
- anti-theft
- feature
---

# T17 · Onboarding and permissions flow

**Status** `INPUT[inlineSelect(option(Planned), option(In progress), option(Shipped), option(Dropped)):status]` · **Phase** `INPUT[inlineSelect(option(P1a), option(P1b), option(P2), option(P3), option(P4), option(P5)):phase]` · **Effort** `INPUT[inlineSelect(option(S), option(M), option(L)):effort]` · **Impact** `INPUT[inlineSelect(option(H), option(M), option(L)):impact]`

Step-by-step activation of Device Admin, camera, location and battery exemption, with plain-language reasons; blocks 'Armed' until checks are green

## Depends on

- [[AT-A19|A19]] Account and sign-in
- [[AT-T3|T3]] Battery-optimization guide
- [[AT-T4|T4]] Health check screen

## Unlocks

- [[AT-M12|M12]] Onboarding + tutorials

## Notes

- Onboarding includes the "display over other apps" permission step.
