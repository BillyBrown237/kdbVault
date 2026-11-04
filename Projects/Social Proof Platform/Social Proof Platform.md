---
type: project
status: planning
project_key: SPP
adr_prefix: SPP-ADR
tier: L
language: en
standard_version: 1.0
personal_data: true
public_service: true
uptime_promise: true
public_api: true
owner: Aniki
created: 2026-11-04
updated: 2026-11-04
tags: [project, social-proof-platform]
---
# Social Proof Platform

A testimonial and social-proof platform, built in Africa for businesses worldwide, that helps them collect, manage and display proof that they can be trusted.

**Tier:** L · **Key:** SPP · **Language:** en · Documented per the [[Project Documentation Standard]].

## Document index

| Area | Document | Status |
| --- | --- | --- |
| Strategy | [[Social Proof Platform - PRFAQ\|PRFAQ]] | Draft |
| Strategy | [[Social Proof Platform - Competitor Research\|Competitor Research]] | Draft |
| Product | [[Social Proof Platform - PRD\|PRD]] | Draft |
| Product | [[Social Proof Platform - Capability Map\|Capability Map]] | Draft |
| Product | [[Social Proof Platform - Glossary\|Glossary]] | Draft |
| Design | [[Social Proof Platform - DD-001 System Architecture\|DD-001 System Architecture]] | Draft |
| Decisions | [[Social Proof Platform - Decision Log\|Decision Log]] | Draft |
| Reliability | [[Social Proof Platform - SLOs and Error Budgets\|SLOs and Error Budgets]] | Draft |
| Reliability | [[Social Proof Platform - Capacity Plan\|Capacity Plan]] | Draft |
| Security | [[Social Proof Platform - Threat Model\|Threat Model]] | Draft |
| Security | [[Social Proof Platform - Data Protection Impact Assessment\|Data Protection Impact Assessment]] | Draft |
| Operations | [[Social Proof Platform - Incident Response\|Incident Response]] | Draft |
| Operations | [[Social Proof Platform - Postmortem Template\|Postmortem Template]] | Draft |
| Engineering | [[Social Proof Platform - Engineering Notes\|Engineering Notes]] | Draft |
| Engineering | [[Social Proof Platform - API Style Guide\|API Style Guide]] | Draft |
| Engineering | [[Social Proof Platform - Test Strategy\|Test Strategy]] | Draft |
| Delivery | [[Social Proof Platform - Roadmap\|Roadmap]] | Draft |
| Delivery | [[Social Proof Platform - Risk Register\|Risk Register]] | Draft |
| Delivery | [[Social Proof Platform - Backlog\|Backlog]] | Draft |
| Launch | [[Social Proof Platform - Production Readiness Review\|Production Readiness Review]] | Draft |
| Launch | [[Social Proof Platform - Launch Plan\|Launch Plan]] | Draft |

## Tasks

### Competitor research (logged-in screens)

- [ ] Sign up to Senja's free plan and screen-record the first 10 minutes after sign-up
- [ ] Sign up to Testimonial.to's free plan and screen-record the first 10 minutes
- [ ] Sign up to Shapo's free plan and screen-record the first 10 minutes
- [ ] Note how each one gets a new user to the first testimonial (checklists, sample data, step order)
- [ ] List the "plumbing" features they don't advertise: roles and permissions, notification settings, bulk actions, account deletion, data retention, empty states

### Feature list

- [ ] Check that items 159-161 (recommendations, references, endorsements) match what I meant
- [ ] Sort the 204 features into MVP / v2 / later

### Growth accelerators

- [ ] G1 - Define our unique selling points and validate them with real users
- [ ] G2 - Design a first-class onboarding (first testimonial within minutes of sign-up)
- [ ] G3 - Plan the first acquisition channel experiments and how to measure each

### Technical groundwork

- [ ] Start Meta Business verification for the WhatsApp Cloud API (it takes time)
- [ ] Compare Mobile Money providers for Cameroon: CinetPay, Notch Pay, Flutterwave
- [ ] Test Whisper transcription on French, English and Pidgin voice notes
- [ ] Draft the solution structure (ASP.NET Core + Next.js: projects, layers, main entities)

### Documentation

- [ ] Write the PRD from what is known; put unknowns in Open questions
- [ ] Record the first decisions as ADRs
- [ ] Create epics and stories for the first milestone
- [ ] Run the validator: `python3 "Standards/Project Documentation Standard/scripts/validate_project.py" --project "Social Proof Platform"`
