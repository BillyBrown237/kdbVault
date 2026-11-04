---
type: risk-register
project: "[[QR Platform]]"
status: approved
version: 1.0
owner: Aniki
created: 2026-11-04
updated: 2026-11-04
tags: [qr-platform, delivery, risk]
---
# QR Platform - Risk Register

| | |
| --- | --- |
| **Owner** | Aniki |
| **Review** | Monthly, and at each milestone exit |
| **Scale** | Likelihood and impact 1 (low) to 5 (high); score = L × I; ≥ 15 is critical |

| ID | Risk | L | I | Score | Mitigation | Early warning | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| R1 | Abuse gets `SHORT_DOMAIN` blocklisted; all printed codes break | 3 | 5 | **15** | [[QR Platform - DD-007 Trust and Safety\|DD-007]] program; email confirmation gate; separate short domain; daily blocklist monitor | Abuse rate trending up; reports per 10k scans rising | Open |
| R2 | Founder capacity: milestones take far longer than planned; motivation drops | 4 | 4 | **16** | Narrow milestones; Must-only releases; visible progress (M1 early); seek a contributor | Velocity below plan two months running | Open |
| R3 | Single VPS failure causes a long outage | 2 | 5 | 10 | Tested restores (RTO 4 h); stacks rebuilt from repositories; migration plan | Hardware or provider incidents; restore drill slower than 4 h | Open |
| R4 | Donations don't cover costs as usage grows | 3 | 3 | 9 | Browser-side work, low cost per scan, published finances, cost triggers | Donation coverage < 50% for 3 months | Open |
| R5 | Users don't trust a free service with printed codes | 3 | 4 | 12 | Public commitments, export, own domains (M3), transparency, quality of M1 | Low M1 → M2 conversion in beta | Open |
| R6 | Reputation provider terms forbid our use or change | 2 | 4 | 8 | Interface with Web Risk and open feeds as alternatives | Terms review (PRD Q3) | Open |
| R7 | Legal: data protection obligations in Cameroon or the EU not met | 2 | 4 | 8 | DPIA, legal review before M2, privacy-by-design | Regulator guidance, user complaints | Open |
| R8 | A breaking dependency licence change (as with MediatR, FluentAssertions) | 3 | 2 | 6 | Licence policy, few dependencies, wrappers around key libraries | Release notes, Dependabot | Open |
| R9 | Incumbents launch a "free forever" dynamic tier | 2 | 3 | 6 | Differentiate on permanence, privacy, local relevance and performance on weak networks | Competitor announcements | Open |
| R10 | Codes don't scan in real conditions (print size, lighting, old phones) | 3 | 4 | 12 | Scannability check, golden tests, real-device and print tests before M1 | Support reports of unreadable codes | Open |
| R11 | Security breach of accounts leading to code hijacking | 2 | 5 | 10 | [[QR Platform - Threat Model\|Threat model]] controls, 2FA, audit log | Credential-stuffing spikes | Open |

## Change log

| Date | Change |
| --- | --- |
| 2026-11-04 | Initial register |
