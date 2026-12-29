---
type: project
status: planning
project_key: QRP
adr_prefix: QR-ADR
tier: L
language: en
standard_version: 1.0
personal_data: true
public_service: true
uptime_promise: true
public_api: true
owner: Aniki
created: 2026-11-04
updated: 2026-12-29
tags: [project, qr, dotnet, nextjs, postgresql, free-tools]
---
# QR Platform

A free-to-use, proprietary QR code platform: every feature competitors charge for, free, with no trials and codes that never stop working because of a plan. Working name until the brand is chosen.

Documented per the [[Project Documentation Standard]] (reference project, tier L).

**Current milestone:** M0 Foundations (not started) · **Next decisions:** accept or change ADR-014 to ADR-017; answer PRD Q5 (weekly hours) to date the roadmap.

## How to read this project

Start with the **PR/FAQ** (why it should exist), then the **PRD** (what, for whom, how success is measured), then **DD-001** (how the system is shaped). Everything else hangs off those three. Terms are defined once in the [[QR Platform - Glossary|Glossary]].

```mermaid
flowchart LR
  PR[PR/FAQ<br/>why] --> PRD[PRD<br/>what + metrics]
  PRD --> DD[Design docs<br/>how + alternatives]
  DD --> ADR[ADRs<br/>decisions]
  PRD --> BL[Epics and stories<br/>traced to FR/NFR]
  DD --> BL
  DD --> Q[SLOs · threat model · DPIA<br/>quality bars]
  Q --> OPS[Runbooks · incident response<br/>operations]
  BL --> L[PRR · launch plan]
  Q --> L
```

## Document index

| Area        | Document                                                                                                                                                                                                                                                                                                                                                                                                                                                  | Status                                |
| ----------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------- |
| Strategy    | [[QR Platform - PRFAQ\|PR/FAQ]]                                                                                                                                                                                                                                                                                                                                                                                                                           | Approved                              |
| Product     | [[QR Platform - PRD\|PRD]] (requirements FR/NFR, personas, journeys, metrics)                                                                                                                                                                                                                                                                                                                                                                             | Approved                              |
|             | [[QR Platform - Capability Map\|Capability map]] (long-term scope and competitors)                                                                                                                                                                                                                                                                                                                                                                        | Approved                              |
|             | [[QR Platform - Glossary\|Glossary]]                                                                                                                                                                                                                                                                                                                                                                                                                      | Approved                              |
| Design      | [[QR Platform - DD-001 System Architecture\|DD-001 System architecture]]                                                                                                                                                                                                                                                                                                                                                                                  | In review                             |
|             | [[QR Platform - DD-002 Redirect Service\|DD-002 Redirect service]]                                                                                                                                                                                                                                                                                                                                                                                        | In review                             |
|             | [[QR Platform - DD-003 Web Client and QR Engine\|DD-003 Web client and QR engine]]                                                                                                                                                                                                                                                                                                                                                                        | In review                             |
|             | [[QR Platform - DD-004 Scan Analytics and Privacy\|DD-004 Scan analytics and privacy]]                                                                                                                                                                                                                                                                                                                                                                    | In review                             |
|             | [[QR Platform - DD-005 Identity and Access\|DD-005 Identity and access]]                                                                                                                                                                                                                                                                                                                                                                                  | In review                             |
|             | [[QR Platform - DD-006 Infrastructure and Deployment\|DD-006 Infrastructure and deployment]]                                                                                                                                                                                                                                                                                                                                                              | In review                             |
|             | [[QR Platform - DD-007 Trust and Safety\|DD-007 Trust and safety]]                                                                                                                                                                                                                                                                                                                                                                                        | In review                             |
| Decisions   | [[QR Platform - Decision Log\|Decision log]] (21 ADRs)                                                                                                                                                                                                                                                                                                                                                                                                    | 16 accepted, 4 proposed, 1 superseded |
| Reliability | [[QR Platform - SLOs and Error Budgets\|SLOs and error budgets]]                                                                                                                                                                                                                                                                                                                                                                                          | In review                             |
|             | [[QR Platform - Capacity Plan\|Capacity plan]]                                                                                                                                                                                                                                                                                                                                                                                                            | Draft                                 |
| Security    | [[QR Platform - Threat Model\|Threat model]]                                                                                                                                                                                                                                                                                                                                                                                                              | In review                             |
|             | [[QR Platform - Data Protection Impact Assessment\|Data protection impact assessment]]                                                                                                                                                                                                                                                                                                                                                                    | Draft                                 |
| Operations  | [[QR Platform - Incident Response\|Incident response]] · [[QR Platform - Postmortem Template\|Postmortem template]]                                                                                                                                                                                                                                                                                                                                       | Approved                              |
|             | Runbooks [[QR Platform - RB-001 Redirect Errors or Latency\|RB-001]] · [[QR Platform - RB-002 Restore From Backup\|RB-002]] · [[QR Platform - RB-003 Abuse Surge or Domain Blocklisted\|RB-003]] · [[QR Platform - RB-004 Failed Deploy\|RB-004]] · [[QR Platform - RB-005 Disk Full\|RB-005]] · [[QR Platform - RB-006 Leaked Secret\|RB-006]] · [[QR Platform - RB-007 Backup Failure\|RB-007]] · [[QR Platform - RB-008 Analytics Stream Lag\|RB-008]] | Draft (untested)                      |
| Engineering | [[QR Platform - Engineering Standards\|Engineering standards]] · [[QR Platform - API Style Guide\|API style guide]] · [[QR Platform - Test Strategy\|Test strategy]]                                                                                                                                                                                                                                                                                      | Approved                              |
| Delivery    | [[QR Platform - Roadmap\|Roadmap]] · [[QR Platform - Backlog\|Backlog]] (19 epics, 76 stories) · [[QR Platform - Risk Register\|Risk register]]                                                                                                                                                                                                                                                                                                           | In review                             |
| Launch      | [[QR Platform - Production Readiness Review\|Production readiness review]] · [[QR Platform - M1 Launch Plan\|M1 launch plan]]                                                                                                                                                                                                                                                                                                                             | Approved / Draft                      |
| Archive     | `Archive/QR Platform v1` (Specification v2.3, Technical Architecture Specification, Feature Catalog, Backlog and 55 feature notes, renamed with a "v1" prefix)                                                                                                                                                                                                                                                                                            | Superseded                            |

## Stack

ASP.NET Core modular monolith · Next.js + TypeScript · PostgreSQL · Redis · Docker Compose (three independent stacks) · Nginx + Cloudflare · one Contabo VPS (4 vCPU, 8 GB, 145 GiB). See [[QR Platform - DD-001 System Architecture|DD-001]].

## Tasks

- [ ] Review the PR/FAQ and PRD; move them to Approved or note changes
- [ ] Decide ADR-014 to ADR-017
- [ ] Answer PRD open questions Q1–Q5 (brand and domains, donation payouts, Safe Browsing terms, legal structure, weekly hours)
- [ ] Find one outside reviewer for DD-002 and DD-005
- [ ] Start M0 with [[QRP-101]]
