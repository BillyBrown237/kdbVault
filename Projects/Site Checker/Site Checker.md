---
type: project
status: planning
project_key: SCK
adr_prefix: SCK-ADR
tier: S
language: en
standard_version: 1.0
personal_data: true
public_service: false
uptime_promise: false
public_api: false
owner: Aniki
created: 2026-11-14
updated: 2026-11-14
tags: [project, site-checker]
---
# Site Checker

A tool that checks AI-built sites for rendering, SEO and passive security problems, to find prospects and run monthly care for [[AI-Built Site Fixes]].

**Tier:** S · **Key:** SCK · **Language:** en · Documented per the [[Project Documentation Standard]].

## Document index

| Area | Document | Status |
| --- | --- | --- |
| Product | [[Site Checker - Brief\|Brief]] | Draft |
| Product | [[Site Checker - Glossary\|Glossary]] | Draft |
| Decisions | [[Site Checker - Decision Log\|Decision Log]] | Draft |
| Decisions | [[SCK-ADR-001 - Version 1 is a .NET command-line tool using Playwright\|ADR-001]] .NET command-line tool with Playwright | Proposed |
| Decisions | [[SCK-ADR-002 - Passive checks for prospects, authorized checks only with a scope file\|ADR-002]] Passive checks; scope file for authorized checks | Proposed |
| Delivery | [[SCK-E01\|E01]] Prospect scan (M1) · [[SCK-E02\|E02]] Passive security checks (M1) · [[SCK-E03\|E03]] Authorized checks and monthly care (M2) | Backlog |
| Security | [[Site Checker - Data Protection Impact Assessment\|Data Protection Impact Assessment]] | Draft |
| Delivery | [[Site Checker - Backlog\|Backlog]] | Draft |
| Launch | [[Site Checker - Production Readiness Review\|Production Readiness Review]] | Draft |

## Milestones

| Milestone | Exit criteria |
| --- | --- |
| M1 | Prospect scan and passive security checks work; the Brief's success criteria pass on prospects L1 and L2 |
| M2 | Authorized checks behind scope files; weekly re-checks for monthly-care clients (after the first paying client) |

## Tasks

- [x] Write the Brief from what is known; put unknowns in Open questions
- [x] Record the first decisions as ADRs
- [x] Create epics and stories for the first milestone
- [ ] Answer the open questions in the [[Site Checker - Brief#Open questions|Brief]] and the [[Site Checker - Data Protection Impact Assessment#Open questions|DPIA]]
- [ ] Accept or change ADR-001 and ADR-002
- [ ] Start SCK-101 (keep sending 5 messages a day while building)
- [ ] Run the validator: `python3 "Standards/Project Documentation Standard/scripts/validate_project.py" --project "Site Checker"`
