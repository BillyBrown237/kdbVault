---
type: process
project: "[[Social Proof Platform]]"
status: draft
version: 0.1
owner: Aniki
created: 2026-11-04
updated: 2026-11-04
tags: [social-proof-platform, process]
---
# Social Proof Platform - Incident Response

| | |
| --- | --- |
| **Status** | Draft |
| **Owner** | Aniki (incident commander by default) |
| **Related** | Runbooks in `Operations/Runbooks` · [[Social Proof Platform - Postmortem Template]] |

## 1. Severity levels

| Severity | Definition | Examples | Response target |
| --- | --- | --- | --- |
| SEV-1 | Core function down, data loss, or confirmed breach | | Acknowledge 15 min |
| SEV-2 | Major degradation or imminent SEV-1 | | Acknowledge 1 h |
| SEV-3 | Partial outage with workaround | | Next working session |
| SEV-4 | Minor | | Backlog |

## 2. Roles
Incident commander · communicator · fixer (hats worn in that order when working alone).

## 3. Lifecycle
Detect → triage (incident note in `Operations/Incidents/Social Proof Platform - YYYY-MM-DD - title.md`, created with `new_item.py incident`) → mitigate first → communicate → resolve → postmortem (SEV-1/2 or > 20% of an error budget) → follow-up stories.

## 4. Status page
%% Where it is hosted (off the main server) and who updates it. %%

## 5. Communication templates

## 6. Runbooks

| Runbook | Alert or symptom |
| --- | --- |
| | |

## Change log

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-11-04 | First draft |
