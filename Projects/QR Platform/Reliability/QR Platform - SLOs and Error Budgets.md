---
type: slo
project: "[[QR Platform]]"
status: in-review
version: 1.0
owner: Aniki
created: 2026-11-04
updated: 2026-11-04
tags: [qr-platform, reliability, slo]
---
# QR Platform - SLOs and Error Budgets

| | |
| --- | --- |
| **Status** | In review; targets become binding at M2 launch |
| **Owner** | Aniki |
| **Implements** | NFR-001–NFR-003, NFR-010 in [[QR Platform - PRD]] |
| **Related** | [[QR Platform - DD-002 Redirect Service\|DD-002]] · [[QR Platform - DD-006 Infrastructure and Deployment\|DD-006]] · [[QR Platform - Incident Response]] |

## 1. Why we set SLOs

There is no paid SLA, but printed codes are a promise. SLOs make that promise measurable, tell us when reliability work must take priority over features, and stop us from chasing more nines than one server can give. Targets are deliberately set at what a single well-run VPS can achieve; they rise after the migration stages in DD-006.

## 2. Service level objectives

All windows are rolling 30 days. "Valid request" excludes requests we reject on purpose (rate-limited abuse, malformed URLs).

| ID | User journey | SLI (what we measure) | Target | Error budget (30 days) |
| --- | --- | --- | --- | --- |
| SLO-1 | Scan a dynamic code or open a page | Share of valid requests to `SHORT_DOMAIN` answered with a correct response (2xx, 3xx, or the correct 404/410 system page), measured at Nginx | **99.9%** | 0.1% of requests (≈ 43 minutes of full outage) |
| SLO-2 | Scan is fast | Share of successful redirects with origin response time < 100 ms; and < 20 ms | **99%** < 100 ms; **95%** < 20 ms | 1% / 5% of redirects |
| SLO-3 | Owner edits a destination | Share of destination changes served by the redirect within 60 s, from a synthetic probe editing a canary code every 15 minutes | **99%** | ~29 late changes of 2,880 probes |
| SLO-4 | Use the website and tools | Share of successful probes to APP_DOMAIN tool pages (1-minute interval) | **99.5%** | ≈ 3.6 hours |
| SLO-5 | Use the dashboard | Share of API requests not answered with 5xx | **99.5%** | 0.5% of requests |
| SLO-6 | See scans in analytics | Share of minutes where the oldest unprocessed scan event is younger than 5 minutes | **99%** | ≈ 7.2 hours of lag |

**Data durability (objective, not an SLI):** every daily backup succeeds and is off-site by 06:00 UTC; the monthly restore drill passes; RPO 24 h, RTO 4 h.

## 3. Measurement

| SLI | Source | Collection |
| --- | --- | --- |
| SLO-1, SLO-2, SLO-5 | Nginx JSON access logs (`status`, `upstream_response_time`, host) | A host timer aggregates per-minute counts into `platform.sli_minutely` through a role allowed only to insert there |
| SLO-3 | Synthetic probe | Worker job edits the canary destination, polls the short link from outside through Cloudflare, records the delay |
| SLO-4 | Uptime Kuma | Probe history exported daily |
| SLO-6 | Redis stream | Worker records oldest pending event age each minute |

Measured at the origin, not the user's phone: Cloudflare and mobile networks add latency we don't control. Cloudflare's own analytics are a cross-check.

## 4. Alerting

Burn-rate alerts (alert on how fast the budget is being spent, not on single errors), using the multi-window approach from Google's SRE workbook:

| Severity | Condition for SLO-1 | Meaning |
| --- | --- | --- |
| Page now (SEV-1/2) | Burn rate ≥ 14.4 over 1 h **and** over 5 min | 2% of the monthly budget gone in an hour |
| Page now | Canary code fails 3 consecutive probes | Redirect broken, regardless of volume |
| Ticket (next day) | Burn rate ≥ 6 over 6 h **and** over 30 min | 5% of budget in 6 hours |
| Ticket | Budget remaining < 25% | Slow burn |

While traffic is low, burn rates are noisy; until the redirect serves more than about 10,000 requests per day, paging relies on the canary probe and the ticket conditions only. Other SLOs use the ticket thresholds. Every alert links to a runbook.

## 5. Error budget policy

| Budget state | Action |
| --- | --- |
| Healthy (> 50% left) | Ship normally |
| More than 50% spent in a single week | Reliability review: what consumed it, is a fix scheduled |
| Exhausted (0% left) | **Feature freeze for the affected stack**: only reliability fixes, security fixes and rollbacks ship until the SLO is met over the last 7 days |
| Single incident consumes > 20% of the monthly budget | Blameless postmortem within 5 days ([[QR Platform - Postmortem Template]]) |
| Budget repeatedly unspent for 3 months | Consider raising the target only if users need it; otherwise spend the margin on faster delivery |

The policy binds the founder as much as anyone: it's the agreement that a busy month of features doesn't quietly erode reliability.

## 6. Review

SLO attainment is reviewed monthly in the operations review (with costs and abuse metrics) and the targets yearly or at each migration stage.

## 7. Change log

| Version | Date | Change |
| --- | --- | --- |
| 1.0 | 2026-11-04 | First version |
