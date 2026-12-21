---
type: slo
project: "[[URL Shortener]]"
status: draft
version: 0.1
owner: Aniki
created: 2026-12-21
updated: 2026-12-21
tags: [url-shortener, slo]
---
# URL Shortener - SLOs and Error Budgets

| | |
| --- | --- |
| **Status** | Draft |
| **Owner** | Aniki |
| **Implements** | Availability and latency NFRs in [[URL Shortener - Brief#3. Requirements\|the Brief]] (targets not set yet: Brief open question 3) |

## 1. Why
%% What promise these SLOs protect, and why the targets fit the infrastructure. %%

## 2. Objectives (rolling 30 days)

| ID | User journey | SLI | Target | Error budget |
| --- | --- | --- | --- | --- |
| SLO-1 | | | | |

## 3. Measurement

| SLI | Source | Collection |
| --- | --- | --- |
| | | |

## 4. Alerting
%% Burn-rate alerts (fast: 14.4× over 1 h and 5 min; slow: 6× over 6 h and 30 min) plus probes. Every alert links a runbook. %%

## 5. Error budget policy

| Budget state | Action |
| --- | --- |
| Healthy (> 50% left) | Ship normally |
| > 50% spent in a week | Reliability review |
| Exhausted | Feature freeze for the affected component until the SLO is met for 7 days |
| One incident > 20% of budget | Postmortem within 5 days |

## Change log

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-21 | First draft |
