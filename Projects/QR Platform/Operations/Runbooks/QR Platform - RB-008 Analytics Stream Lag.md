---
type: runbook
project: "[[QR Platform]]"
id: RB-008
status: draft
owner: Aniki
created: 2026-12-19
updated: 2026-12-19
tags: [qr-platform, operations, runbook]
---
# QR Platform - RB-008 Analytics Stream Lag

| | |
| --- | --- |
| **Severity** | SEV-3 (analytics delayed); SEV-2 if the backlog threatens Redis memory or the SLO-6 budget burns fast |
| **Process** | [[QR Platform - Incident Response]] |
| **Last tested** | Not yet: exercise during M0 or the next game day |

## When to use
SLO-6 alert (oldest unprocessed scan event older than 5 minutes); stream lag alert; dropped-event counter rising; owners report missing or stale scan counts in the dashboard.

## Diagnose
1. Containers and logs: `docker compose -p qrp-backend ps worker redis`; `docker compose -p qrp-backend logs --since 15m worker`.
2. Stream state: `docker exec <redis> redis-cli XLEN scans`; `XINFO GROUPS scans` (pending, consumers, lag); `XPENDING scans <group>` for the oldest entries; read the oldest pending event age.
3. Redis memory: `redis-cli INFO memory`; check for eviction or out-of-memory errors. Confirm redirects still work: the canary must return `302`.
4. PostgreSQL: running, accepting writes, disk not full ([[QR Platform - RB-005 Disk Full|RB-005]]); look for slow COPY, locks or errors in the worker logs.
5. Poison batch: one malformed event can make the consumer retry the same batch; check the error and the event id.

## Mitigate
1. Worker unhealthy or restarting: `docker compose -p qrp-backend restart worker`; confirm the new container joins the consumer group.
2. Poison batch: inspect the failing event. Fix the parser bug with a quick deploy, or copy the bad entries to a dead-letter file and acknowledge only those entries, so the group moves on. Do not drop good events.
3. PostgreSQL slow or down: follow [[QR Platform - RB-001 Redirect Errors or Latency|RB-001]], and [[QR Platform - RB-002 Restore From Backup|RB-002]] if needed.
4. Redis near `maxmemory`: free memory safely or raise the limit within the memory budget (DD-006 §3.2). Do not delete the `scans` stream unless its events are older than the 30-day raw retention window.
5. Events that are past the retention window and cannot be ingested: discard them and note the gap; aggregates stay as they are.

## Verify and close
Oldest pending event age stays below 5 minutes for 15 minutes; SLO-6 recovers; new scans appear in the dashboard within 5 minutes; the dropped-event counter stops rising; the canary redirect still works.

## After
Record the timeline in the incident note; write a postmortem if SEV-1/2 ([[QR Platform - Postmortem Template]]); turn follow-ups into backlog stories.
