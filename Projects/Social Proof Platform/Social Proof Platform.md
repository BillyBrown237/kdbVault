---
type: project
status: planning
project_key: SPP
adr_prefix: SPP-ADR
tier: L
language: en
standard_version: 1.3
personal_data: true
public_service: true
uptime_promise: true
public_api: true
owner: Aniki
created: 2026-11-04
updated: 2026-12-31
tags: [project, social-proof-platform]
---
# Social Proof Platform

A testimonial and social-proof platform, built in Africa for businesses worldwide, that helps them collect, manage and display proof that they can be trusted.

**Tier:** L · **Key:** SPP · **Language:** en · Documented per the [[Project Documentation Standard]].

## Document index

| Area | Document | Status |
| --- | --- | --- |
| Strategy | [[Social Proof Platform - PRFAQ\|PRFAQ]] | **Blank template** |
| Strategy | [[Social Proof Platform - Competitor Research\|Competitor Research]] (**the list of 211 items**, with sources) | Draft |
| Product | [[Social Proof Platform - PRD\|PRD]] (goals, users, journeys, FR and NFR requirements, metrics) | Draft, to review, v0.15 |
| Product | [[Social Proof Platform - Capability Map\|Capability Map]] (**the same 211 items sorted** into M1, M2, M3, later or no) | Draft, to review |
| Product | [[Social Proof Platform - Glossary\|Glossary]] | Draft, to review |
| Design | [[Social Proof Platform - DD-001 System Architecture\|DD-001 System Architecture]] | Draft, to review |
| Decisions | [[Social Proof Platform - Decision Log\|Decision Log]] (11 decisions) | All accepted |
| | [[SPP-ADR-001 - Modular monolith with ASP.NET Core and Next.js\|ADR-001]] API and web app · [[SPP-ADR-002 - Shared PostgreSQL database with row-level security\|ADR-002]] database isolation · [[SPP-ADR-003 - Widgets read a static snapshot and render in a shadow root\|ADR-003]] widgets · [[SPP-ADR-004 - Cloudflare R2 for media and snapshots\|ADR-004]] storage · [[SPP-ADR-005 - WhatsApp by share link first, API later\|ADR-005]] WhatsApp · [[SPP-ADR-006 - Text first, voice second, video third\|ADR-006]] text, voice, video · [[SPP-ADR-007 - Consent as a versioned record that the author controls\|ADR-007]] permission · [[SPP-ADR-008 - Background work through a database outbox\|ADR-008]] background jobs · [[SPP-ADR-009 - One server in the EU for the beta\|ADR-009]] hosting for the beta · [[SPP-ADR-010 - Billing as prepaid periods, with Mobile Money and cards\|ADR-010]] billing · [[SPP-ADR-011 - Use .NET 11\|ADR-011]] .NET 11 | Accepted |
| Reliability | [[Social Proof Platform - SLOs and Error Budgets\|SLOs and Error Budgets]] | **Blank template** |
| Reliability | [[Social Proof Platform - Capacity Plan\|Capacity Plan]] | **Blank template** |
| Security | [[Social Proof Platform - Threat Model\|Threat Model]] | Draft, to review |
| Security | [[Social Proof Platform - Data Protection Impact Assessment\|Data Protection Impact Assessment]] | Draft, to review; needs a lawyer |
| Operations | [[Social Proof Platform - Incident Response\|Incident Response]] | **Blank template** |
| Operations | [[Social Proof Platform - Postmortem Template\|Postmortem Template]] | Template, copied for each incident |
| Engineering | [[Social Proof Platform - Engineering Notes\|Engineering Notes]] | Draft, to review |
| Engineering | [[Social Proof Platform - API Style Guide\|API Style Guide]] | Draft, to review |
| Engineering | [[Social Proof Platform - Test Strategy\|Test Strategy]] | Draft, to review |
| Delivery | [[Social Proof Platform - Roadmap\|Roadmap]] | Draft, to review |
| Delivery | [[Social Proof Platform - Risk Register\|Risk Register]] (12 risks) | Draft, to review |
| Delivery | [[Social Proof Platform - Backlog\|Backlog]] (9 epics, 48 stories, 242 points) | Live |
| | [[SPP-E01\|E01]] Foundations · [[SPP-E02\|E02]] Accounts and workspace · [[SPP-E03\|E03]] Collection · [[SPP-E04\|E04]] Requests and onboarding · [[SPP-E05\|E05]] Review · [[SPP-E06\|E06]] Display · [[SPP-E07\|E07]] Privacy and safety · [[SPP-E08\|E08]] Beta readiness · [[SPP-E09\|E09]] Plans and payments | In progress |
| Launch | [[Social Proof Platform - Production Readiness Review\|Production Readiness Review]] (2026-12-31) | Draft; result: not ready for real customers |
| Launch | [[Social Proof Platform - Launch Plan\|Launch Plan]] | **Blank template** |

**Drafted on 2026-12-29 and waiting for review:** Capability Map, Glossary, PRD, DD-001, Threat Model, DPIA, Engineering Notes, API Style Guide, Test Strategy, Roadmap, Risk Register and Backlog. **Still blank templates:** PRFAQ, SLOs, Capacity Plan, Incident Response, Launch Plan.

## Tasks

### Competitor research (logged-in screens)

- [ ] Sign up to Senja's free plan and screen-record the first 10 minutes after sign-up
- [ ] Sign up to Testimonial.to's free plan and screen-record the first 10 minutes
- [ ] Sign up to Shapo's free plan and screen-record the first 10 minutes
- [ ] Note how each one gets a new user to the first testimonial (checklists, sample data, step order)
- [ ] List the "plumbing" features they don't advertise: roles and permissions, notification settings, bulk actions, account deletion, data retention, empty states

### Feature list

- [ ] Check that items 159-161 (recommendations, references, endorsements) match what I meant
- [x] Sort the 204 features into MVP / v2 / later (draft, 2026-12-29, to review)

### Growth accelerators

- [ ] G1 - Define our unique selling points and validate them with real users
- [ ] G2 - Design a first-class onboarding (first testimonial within minutes of sign-up)
- [ ] G3 - Plan the first acquisition channel experiments and how to measure each

### Technical groundwork

- [ ] Start Meta Business verification for the WhatsApp Cloud API (it takes time)
- [ ] Compare Mobile Money providers for Cameroon: CinetPay, Notch Pay, Flutterwave (fees of Notch Pay, Fapshi, Tranzak and pawaPay are in [[SPP-036]]; CinetPay's and Flutterwave's are still missing)
- [ ] Decide the plans and prices, then open an account with a Mobile Money provider ([[SPP-036]])
- [ ] Test Whisper transcription on French, English and Pidgin voice notes
- [ ] Choose whether and with whom to turn voice notes into text, after a test on real French, English and Pidgin samples (options and prices: [[SPP-030|SPP-030 Leave a voice testimonial]])
- [x] Draft the solution structure (ASP.NET Core + Next.js: projects, layers, main entities) (draft, 2026-12-29, to review)

### Documentation

- [x] Write the PRD from what is known; put unknowns in Open questions (draft, 2026-12-29, to review)
- [x] Record the first decisions as ADRs (draft, 2026-12-29, to review)
- [x] Create epics and stories for the first milestone (draft, 2026-12-29, to review)
- [x] Run the validator (passes, 2026-12-31): `python3 "Standards/Project Documentation Standard/scripts/validate_project.py" --project "Social Proof Platform"`
