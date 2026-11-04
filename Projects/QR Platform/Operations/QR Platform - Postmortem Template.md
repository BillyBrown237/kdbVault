---
type: template
project: "[[QR Platform]]"
status: approved
owner: Aniki
created: 2026-11-04
tags: [qr-platform, operations, postmortem]
---
# QR Platform - Postmortem Template

Copy into `Operations/Incidents/QR Platform - YYYY-MM-DD - <title> - Postmortem.md`. Blameless: we look for how the system allowed the failure, never for who to blame.

---

# Postmortem: <title>

| | |
| --- | --- |
| **Date** | YYYY-MM-DD |
| **Severity** | SEV-n |
| **Duration** | start → end (UTC), total minutes |
| **Error budget consumed** | SLO-n: x% of the 30-day budget |
| **Author** | |
| **Status** | Draft / Reviewed / Actions complete |

## Summary
Two or three sentences a user could understand: what broke, for whom, for how long, and that it's fixed.

## Impact
Users and codes affected, scans failed (from Nginx SLI data), data lost if any, reputational effect.

## Timeline (UTC)
| Time | Event |
| --- | --- |
| | First symptom / trigger |
| | Detected (how) |
| | Mitigated (what) |
| | Resolved |

## Root cause and contributing factors
Use "5 whys" until reaching something the system or process can change. List contributing factors (detection gaps, missing tests, unclear runbook).

## What went well
## What went poorly
## Where we got lucky

## Action items
| Action | Type (prevent / detect / mitigate) | Story | Due |
| --- | --- | --- | --- |
| | | QRP-nnn | |

## Lessons
One paragraph for future readers.
