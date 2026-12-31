---
type: roadmap
project: "[[Social Proof Platform]]"
status: draft
version: 0.2
owner: Aniki
created: 2026-11-04
updated: 2026-12-29
tags: [social-proof-platform, roadmap]
---
# Social Proof Platform - Roadmap

| | |
| --- | --- |
| **Status** | Draft, for review |
| **Owner** | Aniki |
| **Upstream** | [[Social Proof Platform - PRD]] |
| **Work items** | [[Social Proof Platform - Backlog]] |

## 1. Milestones

### Before M0 · Confirm the direction
**Goal:** avoid building the wrong thing.

- [x] The main customer is chosen: small service businesses in Cameroon (2026-12-29)
- [ ] The owner confirms or corrects the M1 scope
- [ ] 5 to 10 target businesses are interviewed; at least 3 agree to join the beta
- [ ] A lawyer has the questions from the DPIA
- [ ] ADR-001 to ADR-004 and ADR-007 to ADR-009 are accepted or changed

### M0 · Foundations
**Goal:** a deployed skeleton with sign-in, isolation, jobs and monitoring.

**Epics:** [[SPP-E01|E01 Foundations]]

**Exit criteria**
- [ ] A person can sign up and sign in on production
- [ ] The isolation suite passes and runs on every pull request
- [ ] Rollback has been tried and a backup exists
- [ ] The product's name and domain are decided

**Rollout:** team only.

### M1 · First version
**Goal:** collect, approve, embed, in a free closed beta.

**Epics:** [[SPP-E02|E02 Accounts and workspace]] · [[SPP-E03|E03 Collection]] · [[SPP-E04|E04 Requests and onboarding]] · [[SPP-E05|E05 Review]] · [[SPP-E06|E06 Display]] · [[SPP-E07|E07 Privacy and safety]] · [[SPP-E08|E08 Beta readiness]]

**Exit criteria**
- [ ] Journeys J1 to J6 work in French and English
- [ ] At least 5 businesses show a real testimonial on a live page
- [ ] Legal questions are answered and the readiness review is passed
- [ ] Beta interviews say whether to build voice or billing first

**Rollout:** our own site, then 3 businesses, then the rest of the group.

**In parallel, because they take time:** start Meta Business verification; collect French, English and Pidgin voice samples and test transcription.

### M2 · Paid launch
**Goal:** the first paying customers. Voice notes with transcription, reminders, tags, plans, Mobile Money and cards. Stories are written after the beta.

### M3 · Reach
**Goal:** more ways in and larger customers. WhatsApp inbound, video, imports, teams and a public API. Not designed yet.

## 2. Sizing and calendar

Assumes **3 hours per point** plus **30% contingency**. This is a guess with no history behind it: replace it after the first five stories.

| Milestone | Points | Hours with contingency | Weeks at 10 h/week | Weeks at 20 h/week | Weeks at 35 h/week |
| --- | --- | --- | --- | --- | --- |
| M0 | 23 | 90 | 9 | 5 | 3 |
| M1 | 83 | 324 | 33 | 17 | 10 |
| **Total** | **106** | **414** | **42** | **21** | **12** |

Interviews, legal review and the beta itself are not included.

## Change log

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-11-04 | First draft (template) |
| 0.2 | 2026-12-29 | First full draft, written for the owner's review |
