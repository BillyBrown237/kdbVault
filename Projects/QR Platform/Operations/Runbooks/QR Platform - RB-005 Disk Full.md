---
type: runbook
project: "[[QR Platform]]"
id: RB-005
status: draft
owner: Aniki
created: 2026-11-04
updated: 2026-11-04
tags: [qr-platform, operations, runbook]
---
# QR Platform - RB-005 Disk Full

| | |
| --- | --- |
| **Severity** | SEV-2 (SEV-1 if PostgreSQL stops) |
| **Process** | [[QR Platform - Incident Response]] |
| **Last tested** | Not yet: exercise during M0 or the next game day |

## When to use
Disk usage alert > 85%; PostgreSQL refuses writes; containers crash on write.

## Diagnose
`df -h`; `docker system df`; `du -sh /var/lib/docker/volumes/*`; largest PostgreSQL tables (`pg_total_relation_size`).

## Mitigate
1. Quick space: `docker image prune -a` (keeps running images), truncate oversized container logs (rotation should prevent this; fix the config).
2. Analytics: run the retention job now; verify old partitions are dropped.
3. Uploads growing: enforce caps; plan the move to object storage ([[QR Platform - Capacity Plan]]).
4. If PostgreSQL stopped, free space first, then start it and check for corruption in its logs.

## Verify and close
Disk < 70%; a capacity-plan update with the cause.

## After
Record the timeline in the incident note; write a postmortem if SEV-1/2 ([[QR Platform - Postmortem Template]]); turn follow-ups into backlog stories.
