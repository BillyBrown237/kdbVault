---
type: template
project: "[[FarmPulse]]"
status: approved
version: 0.2
owner: Aniki
created: 2027-01-01
updated: 2027-01-01
tags: [farmpulse, postmortem]
---
# FarmPulse - Postmortem Template

Copy into `Operations/Incidents/FarmPulse - YYYY-MM-DD - <title> - Postmortem.md`. Blameless: we look for how the system allowed the failure, never for who to blame. Farmers are never the cause: if a farmer "made a mistake", ask why the screen allowed it. No names of farmers or buyers: write "farm A".

| | |
| --- | --- |
| **Date** | |
| **Severity** | |
| **Duration** | From the first effect, not from the alert |
| **Error budget consumed** | |
| **Farms affected** | |
| **Records lost, doubled or wrong** | Number, and how many were recovered |
| **Status** | Draft / Reviewed / Actions complete |

## Summary
Three sentences: what happened, who was affected, what ended it.
## Impact
What did farmers see? Did someone sell, treat or pay because of a wrong figure? Was data seen by someone else?
## Timeline (UTC)
| Time | Event |
| --- | --- |
| | |
## Root cause and contributing factors
## What went well
## What went poorly
How was it found: by an alert, or by a farmer's call? If by a farmer, which alert was missing?
## Where we got lucky
## Action items
| Action | Type (prevent / detect / mitigate) | Story | Due |
| --- | --- | --- | --- |
| | | | |
## Lessons
Which document changes: a runbook, the [[FarmPulse - Threat Model|Threat Model]], the [[FarmPulse - Risk Register|Risk Register]], a calculation case?
