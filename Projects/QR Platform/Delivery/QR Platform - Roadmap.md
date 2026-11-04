---
type: roadmap
project: "[[QR Platform]]"
status: in-review
version: 1.0
owner: Aniki
created: 2026-11-04
updated: 2026-11-04
tags: [qr-platform, delivery, roadmap]
---
# QR Platform - Roadmap

| | |
| --- | --- |
| **Status** | In review; dates set once weekly capacity is known (PRD Q5) |
| **Owner** | Aniki |
| **Upstream** | [[QR Platform - PRD]] · [[QR Platform - Capability Map]] |
| **Work items** | [[QR Platform - Backlog]] |

## 1. Milestones

```mermaid
flowchart LR
  M0["M0 Foundations<br/>46 pts"] --> M1["M1 Public tools<br/>73 pts"]
  M1 --> M2["M2 Dynamic codes and pages<br/>149 pts"]
  M2 --> M3[M3 Professional tools]
  M3 --> M4[M4 Barcodes]
  M3 --> M5[M5 Developer platform]
  M4 --> M6[M6 Business solutions]
  M5 --> M6
  M6 --> M7[M7 Extended technologies]
  M2 -.-> M8[M8 Scale]
```

Each milestone ends with a release, a review against its exit criteria, and an update of this document. A milestone is never declared done by date, only by exit criteria.

### M0 · Foundations

**Goal:** prove the delivery machine before building features: three repositories, three stacks, pipelines, backups and monitoring, all working end to end with empty applications.

**Epics:** [[QRP-E01|E01 Backend foundation]] · [[QRP-E02|E02 Frontend foundation]] · [[QRP-E03|E03 Edge and server]] · [[QRP-E04|E04 Delivery pipelines]] · [[QRP-E05|E05 Backups and observability]]

**Exit criteria**
- [ ] Every stack deploys from `main` and rolls back automatically on a failed smoke test (demonstrated once on purpose).
- [ ] Stopping the frontend stack leaves a test short link resolving.
- [ ] A restore drill from off-site backups succeeds; the time is recorded.
- [ ] Each alert has fired once in a test and links to a runbook.
- [ ] Architecture tests and contract checks run in CI.

### M1 · Public tools

**Goal:** the first public release, useful without an account: create, design, download and scan codes, in English and French, fast on a mid-range phone, with Support, costs and legal pages from day one. Covers FR-001–FR-016, journeys J1–J2.

**Epics:** [[QRP-E06|E06 QR engine]] · [[QRP-E07|E07 Generator experience]] · [[QRP-E08|E08 Scanner]] · [[QRP-E09|E09 Public website and SEO]] · [[QRP-E10|E10 Sustainability and legal]]

**Exit criteria**
- [ ] J1 and J2 completed by 5 people who aren't developers, on their own phones, without help (at least 2 in French).
- [ ] Golden tests cover every content type and design preset; zero known non-scanning designs.
- [ ] Generator page: ≤ 200 KB JavaScript, LCP ≤ 2.5 s on a mid-range Android over 4G; Lighthouse ≥ 90 on tool pages.
- [ ] [[QR Platform - Production Readiness Review]] (M1 scope) signed off.
- [ ] Brand and domains chosen; donation payouts to Cameroon confirmed.

**Rollout:** soft launch to friends and 10–20 local businesses for two weeks, then public. Baselines for PRD metrics measured over the first 4 weeks.

### M2 · Dynamic codes and link-in-bio

**Goal:** fix the problem that started the project: free dynamic codes and link-in-bio pages that never stop working, with analytics, trust and safety, and data rights. Covers FR-020–FR-081, journeys J3–J7.

**Epics:** [[QRP-E11|E11 Identity and workspaces]] · [[QRP-E12|E12 Code library]] · [[QRP-E13|E13 Dynamic codes and routing]] · [[QRP-E14|E14 Redirect service]] · [[QRP-E15|E15 Scan analytics]] · [[QRP-E16|E16 Link-in-bio pages]] · [[QRP-E17|E17 Trust and safety]] · [[QRP-E18|E18 Data rights]] · [[QRP-E19|E19 M2 launch readiness]]

**Exit criteria**
- [ ] Load test: ≥ 1,000 redirects/s with p95 < 20 ms at the origin; results stored.
- [ ] Failure-injection results match [[QR Platform - DD-002 Redirect Service#5. Failure modes|DD-002 §5]].
- [ ] Red-team abuse exercise: every test phishing code caught within the target time; ZAP authenticated scan with no high findings.
- [ ] Private beta of 4 weeks with 20–50 owners: SLO-1 and SLO-2 met, abuse rate < 0.5%, no SEV-1.
- [ ] DPIA legal review done; privacy policy and terms final.
- [ ] Production readiness review (M2 scope) signed off.
- [ ] Numeric M2 targets for the north star and input metrics recorded here, from M1 baselines.

**Rollout:** private beta (invited small businesses in Douala and creators), then public with dynamic codes behind a feature flag that can be closed to new sign-ups without affecting existing codes.

### Later milestones (outline)

| Milestone | Theme | Highlights (from the capability map) | Gate to start |
| --- | --- | --- | --- |
| M3 | Professional tools | Bulk creation, templates and brand kits, smart redirect rules, landing pages, forms, opt-in tracking, teams | M2 stable for 2 months; error budget healthy |
| M4 | Barcodes | EAN, UPC, Code 128/39, Data Matrix, PDF417, Aztec | M3 core done |
| M5 | Developer platform | Public API, keys, webhooks, SDKs, render sidecar | API contract stable for 3 months |
| M6 | Business solutions | Menus, events and ticketing, inventory and assets, wallet passes | Demand evidence from M3–M5 users |
| M7 | Extended technologies | NFC, credentials, payment QR integrations, AI assistance | Individually justified by PR/FAQ |
| M8 | Scale | Migration stages 3–4, edge redirects, mobile apps | Capacity triggers in [[QR Platform - Capacity Plan]] |

## 2. Sizing and calendar

Story points from the backlog, converted with **1 point ≈ 3 focused hours** (implementation, tests and documentation), plus **20% contingency**. The conversion is an assumption until two weeks of real work calibrate it.

| Milestone | Points (all) | Points (Must only) | Hours with contingency | Weeks at 10 h/week | Weeks at 20 h/week |
| --- | --- | --- | --- | --- | --- |
| M0 | 46 | 39 | ≈ 165 | ≈ 17 | ≈ 8 |
| M1 | 73 | 63 | ≈ 263 | ≈ 26 | ≈ 13 |
| M2 | 149 | 126 | ≈ 536 | ≈ 54 | ≈ 27 |
| **Total** | **268** | **228** | **≈ 964** | **≈ 97** | **≈ 48** |

**What this means:** at 10 hours a week, M2 (the founding promise) is about two years away; at 20 hours, about one year. Options to bring it closer, in order of preference:
1. Ship Must stories only per milestone, Should/Could in follow-up releases (saves ≈ 15%).
2. Start M2's identity and routing epics in parallel with M1's website epic once the engine is done; they don't depend on each other.
3. Find a second contributor for the frontend or for operations.
Cutting trust and safety or readiness work is not an option: they protect every printed code.

## 3. Change log

| Version | Date | Change |
| --- | --- | --- |
| 1.0 | 2026-11-04 | First roadmap from the epic and story backlog |
