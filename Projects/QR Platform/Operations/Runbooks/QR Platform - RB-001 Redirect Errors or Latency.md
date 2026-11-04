---
type: runbook
project: "[[QR Platform]]"
id: RB-001
status: draft
owner: Aniki
created: 2026-11-04
updated: 2026-11-04
tags: [qr-platform, operations, runbook]
---
# QR Platform - RB-001 Redirect Errors or Latency

| | |
| --- | --- |
| **Severity** | SEV-1 if most codes fail; SEV-2 if slow or partial |
| **Process** | [[QR Platform - Incident Response]] |
| **Last tested** | Not yet: exercise during M0 or the next game day |

## When to use
Canary probe fails 3 times; SLO-1 or SLO-2 burn-rate alert; users report codes not opening.

## Diagnose
1. Check from outside: `curl -sI https://SHORT_DOMAIN/<canary>` → expect `302`.
2. Is it Cloudflare? Check Cloudflare status page and the zone's analytics for 5xx at the edge vs origin.
3. On the server: `docker compose -p qrp-backend ps` → is `redirect` running and healthy? `docker compose -p qrp-backend logs --since 15m redirect`.
4. Is Nginx up? `docker compose -p qrp-edge ps`; `docker exec <nginx> nginx -t`.
5. Dependencies: `docker compose -p qrp-backend ps redis postgres`; redirect logs show which cache layer is serving (memory / Redis / PostgreSQL / stale).
6. Host: `uptime`, `free -m`, `df -h` (see [[QR Platform - RB-005 Disk Full|RB-005]]).

## Mitigate
- Redirect container unhealthy → `docker compose -p qrp-backend restart redirect`.
- Started after a deploy → [[QR Platform - RB-004 Failed Deploy|RB-004]] (roll back the backend tag).
- Redis down → restart Redis; redirects continue from PostgreSQL meanwhile.
- PostgreSQL down → restart; if it doesn't start, check disk, then [[QR Platform - RB-002 Restore From Backup|RB-002]].
- Request flood → enable Cloudflare "Under Attack" mode for `SHORT_DOMAIN` only, then tighten the Nginx per-IP limit.

## Verify and close
Canary returns 302 for 15 minutes; SLO-1 burn below 1; Nginx 5xx back to baseline.

## After
Record the timeline in the incident note; write a postmortem if SEV-1/2 ([[QR Platform - Postmortem Template]]); turn follow-ups into backlog stories.
