---
type: checklist
project: "[[QR Platform]]"
status: approved
version: 1.0
owner: Aniki
created: 2026-11-04
updated: 2026-11-04
tags: [qr-platform, launch, prr]
---
# QR Platform - Production Readiness Review

| | |
| --- | --- |
| **Purpose** | Confirm a milestone is safe to open to the public: it can be operated, observed, recovered and defended |
| **When** | Before each milestone's public launch (M1 uses the items marked M1; M2 uses all) |
| **How** | Copy this checklist into `Launch/PRR - Mn - YYYY-MM-DD.md`, check each item with evidence (link or note), and record accepted risks. A launch with an unchecked item needs an explicit accepted-risk line with an owner and a date |

## 1. Architecture and design
- [ ] (M1) Design docs for every shipped subsystem are Approved and match what was built
- [ ] (M1) All ADRs that affect this milestone are accepted (none still "proposed")
- [ ] Failure modes tested ([[QR Platform - DD-002 Redirect Service#5. Failure modes|DD-002 §5]]) and results recorded

## 2. Reliability
- [ ] SLOs defined, measured for at least 2 weeks, met ([[QR Platform - SLOs and Error Budgets]])
- [ ] Load test at ≥ 2× expected peak passed ([[QR Platform - Capacity Plan]])
- [ ] (M1) Each stack rolls back automatically; a rollback was exercised this milestone
- [ ] Capacity thresholds alerted (disk, memory, Redis, stream lag)

## 3. Observability and operations
- [ ] (M1) Every alert has a runbook; each runbook tested at least once ("last tested" filled)
- [ ] (M1) Canary probes for site and API (and short links in M2) alert within 2 minutes
- [ ] (M1) Status page hosted off the VPS, with templates ready ([[QR Platform - Incident Response]])
- [ ] Incident note and postmortem templates in place

## 4. Data
- [ ] (M1) Backups nightly, encrypted, off-site; restore drill passed within the last 30 days
- [ ] Retention jobs running and verified (raw events, uploads, deleted accounts)
- [ ] Data export and account deletion tested end to end

## 5. Security
- [ ] (M1) Threat model reviewed for this milestone; high residual risks accepted in writing
- [ ] (M1) Security headers and CSP verified on all hosts
- [ ] (M1) No secrets in repositories (scan clean); production secrets rotated since development
- [ ] Authenticated ZAP scan: no high findings
- [ ] Admin area: 2FA enforced, operator sign-in alerts working

## 6. Privacy and legal
- [ ] (M1) Privacy policy and terms published in English and French
- [ ] (M1) No third-party trackers on platform pages (verified with browser devtools)
- [ ] DPIA reviewed; legal review done; any registration with the data protection authority completed if required
- [ ] Log and table scan finds no IP addresses

## 7. Trust and safety
- [ ] Reputation checks, reports, operator queue and enforcement ladder working
- [ ] Red-team exercise passed
- [ ] Domain blocklist monitor running

## 8. Product and support
- [ ] (M1) Exit criteria of the milestone met ([[QR Platform - Roadmap]])
- [ ] (M1) Help/FAQ for the shipped journeys in both languages
- [ ] (M1) Support contact and response expectations published
- [ ] (M1) Metrics from PRD §7 collected and visible in the operations review

## Sign-off

| Milestone | Date | Accepted risks | Decision |
| --- | --- | --- | --- |
| | | | Go / No-go |
