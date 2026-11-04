---
type: standard
project: "[[QR Platform]]"
status: approved
version: 1.0
owner: Aniki
created: 2026-11-04
updated: 2026-11-04
tags: [qr-platform, engineering, testing]
---
# QR Platform - Test Strategy

| | |
| --- | --- |
| **Status** | Approved |
| **Owner** | Aniki |
| **Related** | [[QR Platform - Engineering Standards]] · [[QR Platform - SLOs and Error Budgets]] · [[QR Platform - Production Readiness Review]] |

## 1. What we optimize for

Confidence that (1) **printed codes keep working**, (2) **a generated code always scans**, (3) **no workspace sees another's data**, and (4) **no personal data leaks**, with a test suite one person can keep fast and trustworthy. These four properties get dedicated tests that are never skipped.

## 2. Test levels

| Level | Tools | Covers |
| --- | --- | --- |
| Unit | xUnit, Shouldly (FluentAssertions now needs a paid licence for commercial use), Vitest | Domain rules, rule evaluation, content builders |
| Integration | Testcontainers (PostgreSQL, Redis) | Endpoints, persistence, outbox, workspace isolation, account deletion end to end |
| Architecture | NetArchTest | Module boundaries ([[QR Platform - DD-001 System Architecture|DD-001]]) |
| Engine golden tests | Vitest + zxing-wasm | For every content type and design preset: render → decode → payload must match exactly |
| End to end | Playwright | P1 tools in both languages, sign-up, create dynamic code, scan via HTTP |
| Load | k6 | Redirect throughput and p95 before any release touching routing |
| Security | OWASP ZAP baseline, Dependabot | Weekly and per dependency update |

## 3. Critical-property suites

| Property | Suite | Runs |
| --- | --- | --- |
| Codes keep working | Redirect integration tests with Redis and PostgreSQL killed mid-test; canary probe in production | Every backend PR; continuously in production |
| Generated codes scan | Golden render → decode for every content type × design preset × error-correction level | Every frontend PR |
| Workspace isolation | Generated from the OpenAPI document: for every endpoint with an id, a second workspace's request must get 404 | Every backend PR |
| No personal data leaks | Log and table scan for IP patterns, emails in logs, tokens; privacy test in the redirect pipeline | Every backend PR |

## 4. Quality gates

| Gate | Backend pipeline | Frontend pipeline |
| --- | --- | --- |
| Pull request | Build, unit, integration (Testcontainers), architecture tests, critical-property suites, OpenAPI breaking-change check | Lint, typecheck, Vitest, golden tests, Playwright (Chromium + WebKit), Lighthouse budget, axe |
| Before deploy | Image scan for critical CVEs | Same |
| After deploy | Smoke: canary 302, `/health/ready`, sign-in round trip | Smoke: home and generator render, download works |
| Before milestone launch | k6 load test, failure-injection run, authenticated ZAP scan, restore drill | Real-device pass (2 mid-range Android, 1 iPhone), screen-reader pass, French review by a native speaker |

## 5. Non-functional testing

- **Load:** k6 scripts in the backend repository; baseline stored in the vault after each run; regression > 20% on p95 blocks a release touching the redirect host.
- **Failure injection (game days):** quarterly, in a maintenance window: stop Redis, stop PostgreSQL, stop the worker, fill the disk to the alert threshold, restore from backup. Each run tests a runbook and updates its "last tested" date.
- **Security:** weekly ZAP baseline; dependency and image scanning in CI; threat-model-driven abuse cases as integration tests.
- **Accessibility:** axe in CI on every public page and dashboard screen; manual keyboard and screen-reader (TalkBack, VoiceOver) pass before launches.

## 6. Test data and environments

- Seed data builders per module; no production data ever copied to development.
- Testcontainers images pinned to the production versions.
- Safe Browsing test URLs for safety tests; a sandbox SMTP (e.g. a local mail catcher) in development.

## 7. Coverage and flakiness

- Coverage is a signal, not a target: domain and application layers expected ≥ 80% line coverage; infrastructure covered by integration tests instead.
- A flaky test is fixed or quarantined within 2 days; quarantined tests are listed in the backlog and can't stay longer than a release.

## 8. Change log

| Version | Date | Change |
| --- | --- | --- |
| 1.0 | 2026-11-04 | From TAS §19 (archived); added critical properties, gates, game days |
