---
type: process
project: "[[QR Platform]]"
status: approved
version: 1.1
owner: Aniki
created: 2026-11-04
updated: 2026-12-19
tags: [qr-platform, operations, incident]
---
# QR Platform - Incident Response

| | |
| --- | --- |
| **Status** | Approved; applies from M1 launch |
| **Owner** | Aniki (incident commander by default) |
| **Related** | [[QR Platform - SLOs and Error Budgets]] · [[QR Platform - Postmortem Template]] · Runbooks in `Operations/Runbooks` |

## 1. Severity levels

| Severity | Definition | Examples | Response target |
| --- | --- | --- | --- |
| **SEV-1** | Printed codes broadly not working, data loss, or a confirmed security breach | Redirect host down; database lost; credentials leaked and used | Acknowledge 15 min (waking hours: immediately), mitigate ASAP, status page update every 30 min |
| **SEV-2** | Major degradation or an imminent SEV-1 | `SHORT_DOMAIN` on a blocklist; redirects slow beyond SLO; backups failing 2 days in a row; abuse surge | Acknowledge 1 h, mitigate same day |
| **SEV-3** | Partial feature outage with a workaround | Dashboard down but redirects fine; analytics delayed; one tool broken | Next working session |
| **SEV-4** | Minor, cosmetic or internal | A translation missing; one alert misfiring | Backlog |

When unsure, pick the higher severity; downgrading later is cheap.

## 2. Roles

One person runs the platform today, so roles are hats, worn in order:
1. **Incident commander:** decides severity and actions, keeps the timeline.
2. **Communicator:** updates the status page and, for SEV-1, a short post on social channels.
3. **Fixer:** follows the runbook.

When a second maintainer exists, the commander and fixer are different people for SEV-1.

## 3. Lifecycle

```mermaid
flowchart LR
  D[Detect<br/>alert, probe, report] --> T[Triage<br/>severity, open incident note]
  T --> M[Mitigate<br/>stop the bleeding: rollback, block, restore]
  M --> R[Resolve<br/>root cause fixed or safe workaround]
  R --> P[Postmortem<br/>SEV-1/2 or > 20% error budget]
  P --> F[Follow-ups<br/>stories in the backlog]
```

1. **Detect.** Alerts and probes ([[QR Platform - SLOs and Error Budgets#4. Alerting|SLO alerting]]), user reports, abuse reports.
2. **Triage.** Create an incident note `Operations/Incidents/QR Platform - YYYY-MM-DD - title.md` with severity, start time, symptoms.
3. **Mitigate first, investigate second.** Rollback before debugging; block an abusive code before analyzing the campaign.
4. **Communicate.** Status page for SEV-1/2: what is affected, what users should do (usually nothing: "your codes will resume automatically"), next update time.
5. **Resolve** and record the end time and the error budget consumed.
6. **Postmortem** within 5 days for SEV-1/2 or any incident using > 20% of a monthly error budget. Blameless: describe systems and decisions, not people.

## 4. Status page

Hosted **off the VPS** (a static page on a free external host, or a hosted status service) so it stays up when the server doesn't, at `status.APP_DOMAIN`. Updated by hand during incidents; Uptime Kuma's own status page is an internal view only.

## 5. Communication templates

**Status page — investigating:** "Some QR codes created on [Product] are not opening. We're investigating. Your codes and settings are safe; you don't need to do anything. Next update by HH:MM UTC."

**Resolved:** "Fixed at HH:MM UTC. QR codes are opening normally. Between HH:MM and HH:MM, [what happened in one sentence]. We'll publish what we learned."

## 6. Runbooks

| Runbook | Alert or symptom |
| --- | --- |
| [[QR Platform - RB-001 Redirect Errors or Latency\|RB-001]] | Canary probe failing, SLO-1/2 burn |
| [[QR Platform - RB-002 Restore From Backup\|RB-002]] | Data loss, server loss |
| [[QR Platform - RB-003 Abuse Surge or Domain Blocklisted\|RB-003]] | Abuse rate spike, blocklist listing |
| [[QR Platform - RB-004 Failed Deploy\|RB-004]] | Smoke test failed, errors after deploy |
| [[QR Platform - RB-005 Disk Full\|RB-005]] | Disk > 85% |
| [[QR Platform - RB-006 Leaked Secret\|RB-006]] | Secret exposed |
| [[QR Platform - RB-007 Backup Failure\|RB-007]] | Backup timer failed, backup missing or late, backup older than 24 hours |
| [[QR Platform - RB-008 Analytics Stream Lag\|RB-008]] | SLO-6 alert, oldest unprocessed scan event older than 5 minutes, dropped scan events |

## 7. Change log

| Version | Date | Change |
| --- | --- | --- |
| 1.0 | 2026-11-04 | First version |
| 1.1 | 2026-12-19 | Added RB-007 (backup failure) and RB-008 (analytics stream lag) to the runbook table |
