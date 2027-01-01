---
type: slo
project: "[[FarmPulse]]"
status: draft
version: 0.2
owner: Aniki
created: 2027-01-01
updated: 2027-01-01
tags: [farmpulse, slo]
---
# FarmPulse - SLOs and Error Budgets

| | |
| --- | --- |
| **Status** | Draft; targets are proposals until the pilot gives real measures |
| **Owner** | Aniki |
| **Implements** | Availability and latency NFRs in [[FarmPulse - PRD]]: NFR-003, NFR-004, NFR-006 to NFR-009, NFR-012, NFR-020 |
| **Related** | [[FarmPulse - DD-003 Offline Sync\|DD-003]] · [[FarmPulse - Incident Response\|Incident Response]] · [[FarmPulse - Capacity Plan\|Capacity Plan]] |

## 1. Why
The phone keeps working when the server is down: a farmer can record deaths, feed and sales without it. A short outage is therefore not the worst event. The worst events, in order, are:

1. A record is lost, or counted twice
2. The phone and the server show different numbers
3. A record waits too long on one phone, which is still its only copy
4. A farmer cannot sign in, because the SMS code does not arrive
5. The API does not answer

The objectives follow this order. Measuring only the uptime of the API would show green while farmers lose data.

**What is not promised:** how long a phone stays without a network, and the speed of SMS inside an operator. We measure both, because they decide how the app feels.

## 2. Objectives (rolling 30 days)

| ID | User journey | SLI | Target | Error budget |
| --- | --- | --- | --- | --- |
| SLO-1 | A record reaches the server | Share of sync attempts that reach the platform and end without a server error or a time-out | **99.5%** | 0.5% of attempts |
| SLO-2 | A record is safe soon | Share of changes confirmed by the server within 15 minutes of use of the app with a usable connection; and within 24 hours after the phone first has a connection | **95%** within 15 minutes; **99%** within 24 hours | 5% and 1% of changes |
| SLO-3 | Sign in on a phone | Share of requested SMS codes followed by a correct entry within 5 minutes | **90%** | 10% of requests |
| SLO-4 | Use the API | Share of one-minute checks from outside that succeed (NFR-006) | **99.5%** | 216 minutes, or 3.6 hours |
| SLO-5 | The API answers quickly | Share of requests answered in under 300 ms, photos excluded (NFR-003) | **95%** | 5% of requests |
| SLO-6 | The app does not crash | Share of sessions without a crash (NFR-008) | **99%** | 1% of sessions |
| SLO-7 | A paid plan opens (from M3) | Share of subscription payments shown correctly within 10 minutes after the provider confirms them | **99%** | 1% of payments |

February 2026 had a weaker target for SLO-2: 95% of offline entries within 24 hours. SLO-3 also counts people who give up or mistype, so its target is lower; it must be set again after the pilot.

**Objectives without an error budget.** One failure is an incident, not a number to average:

| ID | Objective | How it is checked |
| --- | --- | --- |
| DUR-1 | **No record is lost and none counts twice** (NFR-009) | Each phone reports how many changes it has created and how many were confirmed; the server compares. Simulated phones do it at every build ([[FP-130]]) |
| DUR-2 | The phone and the server calculate the same live count, cost and profit (NFR-020) | The phone sends a check value of its results with each sync; the server compares |
| DUR-3 | At most 15 minutes of data lost on the server, and back in 4 hours (NFR-007) | Restore exercise, [[FarmPulse - RB-003 Restore the Database\|RB-003]] |
| DUR-4 | No dose and no waiting period without a source in a published pack | Check at publication ([[FP-109]], [[FP-196]]) |

**The 15 minutes lost on the server are not lost for the farmer if the phone can send them again.** The sync design does this: the phone keeps its confirmed changes for 30 days, and a restored server tells every phone that it went back in time ([[FarmPulse - DD-003 Offline Sync#4.17 When the server is restored from a backup|DD-003, section 4.17]]). The restore exercise must prove it, because without it each restore silently breaks DUR-1.

## 3. Measurement

| SLI | Source | Collection |
| --- | --- | --- |
| SLO-1, SLO-2 | The phone: time a connection became usable, time of confirmation, result | Stored on the phone, sent with the next sync. A phone that never returns is invisible, so the age of the last contact is shown beside the result |
| SLO-3 | The server: code requested, code accepted, operator | Counted by operator, without the number |
| SLO-4 | A check from outside the hosting provider | To set up in [[FP-105]] |
| SLO-5 | The API's own measurements | To set up in [[FP-105]] |
| SLO-6 | Crash reports of the app | To set up in [[FP-105]], without personal data (NFR-022) |
| SLO-7 | Payment records compared with the provider's status | To set up in [[FP-199]] |
| DUR-1, DUR-2 | Counters and check values sent with each sync | Designed in [[FarmPulse - DD-003 Offline Sync#4.18 Proof that nothing is missing\|DD-003, section 4.18]]; to build in [[FP-126]] |

**Not an SLO, but watched from the pilot:** reminders shown on time by the phone. Some phones stop apps that run in the background. The phone notes the planned and the real time. A target follows once the pilot phones are known ([[FP-149]]).

## 4. Alerting

| Alert | Condition | Severity | Runbook |
| --- | --- | --- | --- |
| A record is missing or doubled | DUR-1 fails once | SEV-1 | [[FarmPulse - RB-001 Sync Backlog Growing\|RB-001]], then [[FarmPulse - RB-003 Restore the Database\|RB-003]] if the database is at fault |
| Two different results | DUR-2 fails once | SEV-2, or SEV-1 if several farms | [[FarmPulse - RB-001 Sync Backlog Growing\|RB-001]] |
| Sync fails quickly | SLO-1 budget used 14.4 times too fast over 1 hour **and** over 5 minutes | SEV-2 | [[FarmPulse - RB-001 Sync Backlog Growing\|RB-001]] |
| Sync fails slowly | SLO-1 or SLO-2 budget used 6 times too fast over 6 hours **and** over 30 minutes | SEV-3 | [[FarmPulse - RB-001 Sync Backlog Growing\|RB-001]] |
| Codes do not arrive | SLO-3 below 70% over 1 hour, with at least 10 requests; or one operator at 0 after 5 requests | SEV-2 | [[FarmPulse - RB-002 SMS Codes Not Delivered\|RB-002]] |
| API unreachable | 5 failed checks in a row | SEV-2 | Runbook to write, see [[FarmPulse - Incident Response#6. Runbooks\|Incident Response]] |
| Backup missing or too old | No confirmed backup for 1 hour | SEV-2 | [[FarmPulse - RB-003 Restore the Database\|RB-003]] |
| Payments not confirmed (M3) | A payment pending for more than 30 minutes | SEV-3, SEV-2 if all fail | [[FarmPulse - RB-004 Mobile Money Callbacks Failing\|RB-004]] |

Used 14.4 times too fast for one hour means 2% of the monthly budget gone; 6 times too fast for six hours means 5%.

**During the pilot, percentages mean little.** Example with assumed values: 10 farms make about 2,340 sync attempts a month, so the whole SLO-1 budget is about 12 failures. Until there are 1,000 attempts a day, every failed sync that does not repair itself within a day is looked at by hand, and the burn-rate alerts stay off.

## 5. Error budget policy

| Budget state | Action |
| --- | --- |
| Healthy (> 50% left) | Ship normally |
| > 50% spent in a week | Reliability review |
| Exhausted | Feature freeze for the affected component until the SLO is met for 7 days |
| One incident > 20% of budget | Postmortem within 5 days |
| DUR-1 or DUR-4 broken | No new feature and no new pilot farmer until the cause is understood and a test prevents it |

## Open questions

| # | Question | Owner | Needed by |
| --- | --- | --- | --- |
| 1 | How often do changes reach the server while the app is closed? Phones limit work in the background, so SLO-2 counts 15 minutes of use, and only 24 hours otherwise | Aniki, measure | M1, [[FP-167]] |
| 2 | How many days do the pilot farms stay without a connection? | Farmer | M1, [[FP-169]] |
| 3 | After how many days without sync should the app warn that the phone holds the only copy? Proposed: 3 days | Aniki | M0, [[FP-127]] |
| 4 | Does the SMS supplier report delivery to the phone, for each operator? | Aniki | M0, [[FP-116]] |

## Change log

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2027-01-01 | First draft |
| 0.2 | 2027-01-01 | First full draft, combining the 2026 documents and the decisions of 2027-01-01 |
