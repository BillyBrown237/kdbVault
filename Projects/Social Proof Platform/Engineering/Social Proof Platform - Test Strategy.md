---
type: standard
project: "[[Social Proof Platform]]"
status: draft
version: 0.2
owner: Aniki
created: 2026-11-04
updated: 2026-12-29
tags: [social-proof-platform, standard]
---
# Social Proof Platform - Test Strategy

| | |
| --- | --- |
| **Status** | Draft, for review |
| **Owner** | Aniki |
| **Related** | [[Engineering Standards]] · [[Social Proof Platform - Threat Model]] |

## 1. What we optimize for

1. A workspace never sees another workspace's data.
2. Nothing is public without approval and active consent.
3. An author's submission is never lost or duplicated.
4. A widget never harms the site that hosts it.

## 2. Test levels

| Level | Tools | Covers |
| --- | --- | --- |
| Unit | xUnit, Vitest | State machine, publication rule, form validation, widget rendering |
| Integration | xUnit with a real PostgreSQL in a container | Endpoints, row policies, outbox, migrations |
| End to end | Playwright | Journeys J1 to J6 in French and English, on phone and desktop sizes |
| Load | k6 | Submission bursts; the CDN itself is not load tested |
| Security | Dependency and secret scanning, hostile-content set | T1, T2, T5, T10 |
| Accessibility | axe with Playwright, plus a manual pass | NFR-008 |

## 3. Critical-property suites

| Property | Suite | Runs |
| --- | --- | --- |
| Isolation | Two workspaces; every endpoint and table tried with the wrong one | Every pull request |
| Publication | Every state and consent combination against the wall and snapshots | Every pull request |
| Submission | Lost replies, double sends, worker crash between steps | Every pull request |
| Widget safety | Hostile text, missing files, host page with aggressive styles, size limit | Every pull request |
| Real site builders | WordPress, Shopify and plain HTML test pages | Before each widget release |

## 4. Quality gates

| Gate | Checks |
| --- | --- |
| Pull request | Build, unit, integration, critical suites, size limit, API compatibility |
| After deploy | Smoke test: submit, approve, see it in the test widget, withdraw, see it disappear |
| Before launch | Full end-to-end run, load test, restore exercise, application-down test, accessibility pass |

## 5. Test data and environments

Local (containers), staging and production. Only invented people and photos are used outside production, and production data is never copied.

## 6. Coverage and flakiness

No global coverage target. Every branch of the state machine and publication rule must be covered. A flaky test is fixed or removed within a week, never ignored.

## Change log

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-11-04 | First draft (template) |
| 0.2 | 2026-12-29 | First full draft, written for the owner's review |
