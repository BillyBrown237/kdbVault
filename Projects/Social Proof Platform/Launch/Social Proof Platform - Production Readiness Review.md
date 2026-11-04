---
type: checklist
project: "[[Social Proof Platform]]"
status: draft
version: 0.1
owner: Aniki
created: 2026-11-04
updated: 2026-11-04
tags: [social-proof-platform, checklist]
---
# Social Proof Platform - Production Readiness Review

| | |
| --- | --- |
| **Purpose** | Confirm a release is safe to open: operable, observable, recoverable, defended |
| **How** | Copy per launch, check items with evidence; unmet items need an accepted-risk line |

## 1. Design and decisions
- [ ] Design docs for shipped parts are approved and match what was built
- [ ] No ADR the release depends on is still proposed

## 2. Reliability and operations
- [ ] Rollback exercised this release
- [ ] Every alert has a tested runbook
- [ ] SLOs measured and met (if the project has SLOs)

## 3. Data
- [ ] Backups off-site; restore tested within 30 days
- [ ] Retention and deletion verified

## 4. Security and privacy
- [ ] Threat model reviewed (if required by tier or flags)
- [ ] DPIA reviewed and legal review done (if personal data)
- [ ] No secrets in repositories; security headers verified

## 5. Product and support
- [ ] Milestone exit criteria met
- [ ] Help and support contact published in the project's languages

## Sign-off

| Release | Date | Accepted risks | Decision |
| --- | --- | --- | --- |
| | | | Go / No-go |
