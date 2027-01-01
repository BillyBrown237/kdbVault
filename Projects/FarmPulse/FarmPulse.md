---
type: project
status: planning
project_key: FP
adr_prefix: FP-ADR
tier: L
language: en
standard_version: 1.3
personal_data: true
public_service: true
uptime_promise: true
public_api: true
owner: Aniki
created: 2027-01-01
updated: 2027-01-01
tags: [project, farmpulse]
---
# FarmPulse

An offline-first farm management platform, built in Cameroon, that helps every kind of farmer record daily work, avoid preventable losses and know the real profit of each batch. It starts with broilers and pigs.

**Tier:** L · **Key:** FP · **Language:** en · Documented per the [[Project Documentation Standard]].

## Document index

| Area | Document | Status |
| --- | --- | --- |
| Strategy | [[FarmPulse - PRFAQ\|PRFAQ]] (the product told from the farmer's side) | Draft, to review |
| Strategy | [[FarmPulse - Farmer Research\|Farmer Research]] (**the farmer's own words**, and the rule drawn from each answer) | One farmer so far |
| Product | [[FarmPulse - PRD\|PRD]] (121 features, 26 quality requirements, users, journeys) | Draft, to review |
| Product | [[FarmPulse - Capability Map\|Capability Map]] (**everything found in the 2026 documents**, with its milestone) | Draft, to review |
| Product | [[FarmPulse - Glossary\|Glossary]] | Draft, to review |
| Design | [[FarmPulse - DD-001 System Architecture\|DD-001 System Architecture]] | Draft, to review |
| Design | [[FarmPulse - DD-002 Production Engine and Packs\|DD-002 Production Engine and Packs]] | Draft, to review |
| Design | [[FarmPulse - DD-003 Offline Sync\|DD-003 Offline Sync]] | Draft, to review |
| Design | [[FarmPulse - DD-004 Broiler Batches\|DD-004 Broiler Batches]] | Draft, to review |
| Design | [[FarmPulse - DD-005 Pig Breeding and Litters\|DD-005 Pig Breeding and Litters]] | Draft, to review |
| Design | [[FarmPulse - DD-006 Sales, Payments and Profit\|DD-006 Sales, Payments and Profit]] | Draft, to review |
| Design | [[FarmPulse - DD-007 Identity, Tenancy and Access\|DD-007 Identity, Tenancy and Access]] | Draft, to review |
| Design | [[FarmPulse - DD-008 Mobile App and User Experience\|DD-008 Mobile App and User Experience]] | Draft, to review |
| Design | [[FarmPulse - DD-009 Plans, Cooperatives and Channels\|DD-009 Plans, Cooperatives and Channels]] | Draft, to review |
| Design | [[FarmPulse - DD-010 Large-Farm and Partner Modules\|DD-010 Large-Farm and Partner Modules]] | Draft, to review |
| Decisions | [[FarmPulse - Decision Log\|Decision Log]] (25 decisions) | 13 accepted, 12 waiting for Aniki |
| Reliability | [[FarmPulse - SLOs and Error Budgets\|SLOs and Error Budgets]] | Draft, to review |
| Reliability | [[FarmPulse - Capacity Plan\|Capacity Plan]] | Draft, to review |
| Security | [[FarmPulse - Threat Model\|Threat Model]] | Draft, to review |
| Security | [[FarmPulse - Data Protection Impact Assessment\|Data Protection Impact Assessment]] | Draft, to review; needs a lawyer |
| Operations | [[FarmPulse - Incident Response\|Incident Response]] | Draft, to review |
| Operations | [[FarmPulse - Postmortem Template\|Postmortem Template]] | Template, copied for each incident |
| Operations | [[FarmPulse - RB-001 Sync Backlog Growing\|RB-001 Sync Backlog Growing]] | Draft; commands to add once built |
| Operations | [[FarmPulse - RB-002 SMS Codes Not Delivered\|RB-002 SMS Codes Not Delivered]] | Draft; commands to add once built |
| Operations | [[FarmPulse - RB-003 Restore the Database\|RB-003 Restore the Database]] | Draft; commands to add once built |
| Operations | [[FarmPulse - RB-004 Mobile Money Callbacks Failing\|RB-004 Mobile Money Callbacks Failing]] | Draft; commands to add once built |
| Engineering | [[FarmPulse - Engineering Notes\|Engineering Notes]] | Draft, to review |
| Engineering | [[FarmPulse - API Style Guide\|API Style Guide]] | Draft, to review |
| Engineering | [[FarmPulse - Test Strategy\|Test Strategy]] | Draft, to review |
| Delivery | [[FarmPulse - Roadmap\|Roadmap]] (M0 to M7) | Draft, to review |
| Delivery | [[FarmPulse - Risk Register\|Risk Register]] | Draft, to review |
| Delivery | [[FarmPulse - Backlog\|Backlog]] (25 epics, 160 stories, 778 points) | Live |
| Launch | [[FarmPulse - Production Readiness Review\|Production Readiness Review]] | Draft, to review |
| Launch | [[FarmPulse - Launch Plan\|Launch Plan]] (the farmer pilot) | Draft, to review |

**Where this comes from:** these documents combine the PRD, technical specification, design documents and execution guide of February 2026, the platform architecture of July 2026, the farmer's answers and Aniki's decisions of 2027-01-01. They replace the 2026 documents. The originals are kept unchanged outside the vault.

## Tasks

### Decide

- [ ] Accept or change the 12 proposed decisions in the [[FarmPulse - Decision Log]]. M0 needs [[FP-ADR-019 - Background work through a database outbox|ADR-019]] and [[FP-ADR-023 - Hosting for the pilot|ADR-023]] first
- [ ] Allow or refuse the licence of Npgsql, which is not in the list of the [[Engineering Standards]] ([[FP-ADR-008 - PostgreSQL with row-level security per organization|ADR-008]])
- [ ] Keep or cancel the current [[VPS]], as [[FP-ADR-023 - Hosting for the pilot|ADR-023]] uses it for M0 📅 2027-02-15
- [ ] Choose where a farmer pays the plan, because of the rules of Google Play ([[FarmPulse - DD-009 Plans, Cooperatives and Channels|DD-009]])
- [ ] Read the [[FarmPulse - PRD]] and [[FarmPulse - Roadmap]], and correct the order of the milestones if needed

### Ask

- [ ] Ask the farmer the open questions of the [[FarmPulse - Farmer Research]]
- [ ] Send a lawyer the questions of the [[FarmPulse - Data Protection Impact Assessment]]

### Documentation

- [x] Write the PRD from what is known; put unknowns in Open questions ✅ 2027-01-01
- [x] Record the first decisions as ADRs ✅ 2027-01-01
- [x] Create epics and stories for every milestone ✅ 2027-01-01
- [x] Run the validator: `python3 "Standards/Project Documentation Standard/scripts/validate_project.py" --project "FarmPulse"` ✅ 2027-01-01
