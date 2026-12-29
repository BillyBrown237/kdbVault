---
type: capacity-plan
project: "[[QR Platform]]"
status: draft
version: 1.2
owner: Aniki
created: 2026-11-04
updated: 2026-12-29
tags: [qr-platform, reliability, capacity]
---
# QR Platform - Capacity Plan

| | |
| --- | --- |
| **Status** | Draft; every per-unit figure is an estimate until the M2 load test replaces it with measurements |
| **Owner** | Aniki |
| **Related** | [[QR Platform - DD-001 System Architecture\|DD-001]] · [[QR Platform - DD-004 Scan Analytics and Privacy\|DD-004]] · [[QR Platform - DD-006 Infrastructure and Deployment\|DD-006]] |

## 1. Purpose

Answer three questions before they become emergencies: how far does one VPS go, which resource runs out first, and what does each step up cost. Reviewed monthly with real numbers.

## 2. Demand scenarios

| Scenario | Scans per day | Peak scans per second (assumed 10× average) | Live codes | Accounts |
| --- | --- | --- | --- | --- |
| Launch | 10,000 | 1.2 | 1,000 | 500 |
| Traction | 100,000 | 12 | 10,000 | 5,000 |
| Success | 1,000,000 | 120 | 100,000 | 50,000 |
| Stretch | 10,000,000 | 1,200 | 1,000,000 | 300,000 |

Tool traffic (generator and scanner) is static pages from Cloudflare's cache plus browser-side work; it barely touches the origin.

## 3. Resource model

| Resource | Driver | Estimate (to measure) | Launch | Success | Stretch | Limit on current VPS |
| --- | --- | --- | --- | --- | --- | --- |
| Redirect CPU | Peak scans/s | ~1 ms CPU per redirect incl. logging | negligible | 3% of 4 vCPU | 30% | ≈ 1,000+ /s (target, load test) |
| Redis memory, routes | Codes scanned in last 7 days | ~400 B per route | 0.4 MB | 40 MB | 400 MB | 512 MB `maxmemory` |
| Raw scan events (30 days) | Scans | ~120 B per row incl. index | 36 MB | 3.6 GB | 36 GB | Disk 145 GiB shared |
| Daily aggregates, per year | Live codes × breakdown rows | ~10 rows per live code per day × 60 B | 0.2 GB | 22 GB | 220 GB | **Runs out first at Stretch** |
| Uploads (pages) | Accounts with images | ~5 MB average, 500 MB cap | 2.5 GB | 250 GB | — | **Runs out first at Success** |
| PostgreSQL RAM | Working set | Aggregates for recent 90 days hot | fine | tight at 2 GB | insufficient | 2 GB container |

## 4. What runs out first, and the response

| Order | Bottleneck | Expected at | Response (cheapest first) |
| --- | --- | --- | --- |
| 1 | Uploaded files on local disk | Between Traction and Success | Move files to object storage (Cloudflare R2: no egress fees); interface already exists |
| 2 | Aggregate table growth | Success | Roll breakdown rows older than 13 months into monthly rows; keep daily totals |
| 3 | PostgreSQL memory | Success | Increase container to 3 GB (take from headroom), then separate database server (migration stage 3) |
| 4 | Redirect throughput | Stretch | Second redirect replica, then edge redirect layer (M8) |

## 5. Triggers (checked monthly, alerted where possible)

| Metric | Action threshold |
| --- | --- |
| Disk used | > 70% → plan; > 85% → act this week |
| Memory available (host) | < 1 GB sustained → reassess budget |
| CPU (5-minute average) | > 60% sustained at peak → profile, then scale |
| Redis memory | > 75% of `maxmemory` → raise limit or shorten route TTL |
| Raw events table | > 50 M rows/month → revisit storage choice (DD-004) |

## 6. Cost model

| Item | Now | At Success (estimate) |
| --- | --- | --- |
| VPS | Existing Contabo plan: $6.99 a month, paid for one year in advance, until 2027-03-15 (Aniki) | Larger VPS or separate database server |
| Domains (2 registrable, 3 hostnames) | Yearly registration, amount once the brand is chosen | Same |
| Off-site backups | Cents per month at launch volumes | A few dollars per month |
| Object storage (from Success) | — | Low single-digit dollars per month per 100 GB on R2 |
| Email (SMTP) | Free tier | Paid tier likely |
| Reputation API | Free (terms permitting) | Possibly paid (Web Risk) |

The costs page publishes actual amounts monthly and the derived **cost per million scans** (NFR-011).

## 7. Validation

The M2 load test (k6, [[QR Platform - Test Strategy]]) replaces the redirect estimates; one month of production replaces the storage estimates. This document is then updated and the thresholds re-derived.

## 8. Change log

| Version | Date | Change |
| --- | --- | --- |
| 1.0 | 2026-11-04 | First version |
| 1.1 | 2026-12-19 | Cost table states two registrable domains and three hostnames |
| 1.2 | 2026-12-29 | The server's disk is 145 GiB, not 200 GB (measured on the server). The order of the bottlenecks does not change. VPS price recorded |
