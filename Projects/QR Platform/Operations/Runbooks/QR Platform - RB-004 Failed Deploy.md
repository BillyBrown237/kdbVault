---
type: runbook
project: "[[QR Platform]]"
id: RB-004
status: draft
owner: Aniki
created: 2026-11-04
updated: 2026-11-04
tags: [qr-platform, operations, runbook]
---
# QR Platform - RB-004 Failed Deploy

| | |
| --- | --- |
| **Severity** | SEV-2 (SEV-1 if redirects affected) |
| **Process** | [[QR Platform - Incident Response]] |
| **Last tested** | Not yet: exercise during M0 or the next game day |

## When to use
Smoke test failed and auto-rollback didn't complete; error rate rises right after a deploy.

## Diagnose
1. Which stack? Check the last deploy in GitHub Actions for backend and frontend.
2. `docker compose -p <stack> ps` and recent logs for the changed services.

## Mitigate
1. Roll back: `/opt/qrp/<stack>/deploy.sh <previous-tag>` (previous tag is in the deploy log).
2. Backend: migrations are expand-then-contract, so the previous image runs on the new schema; **never** roll back a migration by hand.
3. If the previous tag also fails, the cause is probably not the code: check configuration changes, disk, dependencies.

## Verify and close
Smoke test passes; error rate at baseline for 30 minutes; open a story to fix forward.

## After
Record the timeline in the incident note; write a postmortem if SEV-1/2 ([[QR Platform - Postmortem Template]]); turn follow-ups into backlog stories.
