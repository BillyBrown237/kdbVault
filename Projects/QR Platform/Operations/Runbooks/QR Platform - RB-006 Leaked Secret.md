---
type: runbook
project: "[[QR Platform]]"
id: RB-006
status: draft
owner: Aniki
created: 2026-11-04
updated: 2026-12-19
tags: [qr-platform, operations, runbook]
---
# QR Platform - RB-006 Leaked Secret

| | |
| --- | --- |
| **Severity** | SEV-1 if a production secret is exposed |
| **Process** | [[QR Platform - Incident Response]] |
| **Last tested** | Not yet: exercise during M0 or the next game day |

## When to use
Secret scanning alert, a secret seen in logs, a public repository or a screenshot.

## Diagnose
Identify which secret, where it was exposed, since when, and what it grants (see [[QR Platform - DD-006 Infrastructure and Deployment|DD-006]] §3.4).

## Mitigate
1. Rotate immediately: database role password, provider API key, deploy SSH key, or session signing keys (rotating Identity's data-protection keys signs everyone out).
2. Update `/opt/qrp/<stack>/.env` and GitHub secrets; redeploy the affected stack.
3. Revoke the old value at the provider.
4. Search logs and audit log for use of the old secret during the exposure window.
5. If user data may have been accessed, follow the breach steps in the [[QR Platform - Data Protection Impact Assessment#7. Breach notification|DPIA §7]] (assess, notify the authority where required, notify affected people if risk is high, and record the breach).

## Verify and close
Old secret confirmed revoked; no unexplained access; postmortem with how it leaked.

## After
Record the timeline in the incident note; write a postmortem if SEV-1/2 ([[QR Platform - Postmortem Template]]); turn follow-ups into backlog stories.
