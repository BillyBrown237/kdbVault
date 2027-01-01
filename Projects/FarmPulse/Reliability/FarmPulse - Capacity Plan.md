---
type: capacity-plan
project: "[[FarmPulse]]"
status: draft
version: 0.3
owner: Aniki
created: 2027-01-01
updated: 2027-01-01
tags: [farmpulse, capacity-plan]
---
# FarmPulse - Capacity Plan

| | |
| --- | --- |
| **Status** | Draft; estimates until measured |
| **Owner** | Aniki |
| **Upstream** | [[FarmPulse - PRD\|PRD]] (NFR-003 to NFR-005, NFR-018, NFR-019, NFR-023, NFR-024) · [[FP-ADR-023 - Hosting for the pilot\|ADR-023]] |
| **Related** | [[FarmPulse - SLOs and Error Budgets\|SLOs]] · [[FarmPulse - DD-003 Offline Sync\|DD-003]] |

> **Every number here is an estimate**, except the SMS price, which has a source. The farm counts are examples to do the arithmetic. They are not forecasts. The arithmetic was done with a script on 2027-01-01.

## 1. Demand scenarios

| Scenario | Load driver 1: changes per day | Load driver 2: requests per day | Users |
| --- | --- | --- | --- |
| Pilot, 10 farms | 60 | 156 | 13 |
| Growth, 1,000 farms | 6,000 | 15,600 | 1,300 |
| Success, 20,000 farms | 120,000 | 312,000 | 26,000 |

**Assumptions behind the table**

- One farm makes 6 changes a day: 1 entry of deaths, 2 of feed, 1 of money or medicine, 2 others
- 1.3 people per farm use the app
- Each person's phone syncs 6 times a day, with 2 requests each time: send, then receive
- One fifth of the day's requests arrive in the busiest hour, in the evening. Inside that hour, peaks are 3 times the average

## 2. Resource model

| Resource | Driver | Estimate (to measure) | Pilot | Growth | Success | Limit |
| --- | --- | --- | --- | --- | --- | --- |
| Requests per second at the evening peak | Requests | 20% in one hour, peaks × 3 | 0.03 | 2.6 | 52 | Load test [[FP-242]]; about 100 per second for the 1,000 concurrent users of NFR-024, if each sends one request every 10 seconds |
| Requests per second after an outage | Users | Everyone returns within 10 minutes, 2 requests each | 0.04 | 4.3 | 87 | Same |
| Database processor | Requests | 20 ms of work per request | Almost none | 0.1 core | 1.7 cores after an outage | Depends on hosting |
| Database storage per year | Changes | 1,300 bytes per change: change log, record and indexes | 0.03 GB | 2.8 GB | 57 GB | Depends on hosting |
| Photo storage per year | Photos | 2 photos per farm per week, 300 KB each | 0.3 GB | 31 GB | 624 GB | Depends on hosting |
| SMS codes for new users, once | New users | 1.5 codes per person | 20 | 1,950 | 39,000 | Price, see section 5 |
| SMS codes per month afterwards | Users | 0.2 per person: new phones, sessions ended | 3 | 260 | 5,200 | Price |

### On the phone

| Resource | Estimate | Compared with the requirement |
| --- | --- | --- |
| Seven days without a connection, one farm | 42 changes × 250 bytes compressed = 10.5 KB. An invented sample compressed to about 70 bytes per change; 250 leaves a margin | Far below 1 MB (NFR-004) |
| Sending them on a slow 2G connection, at 20 kbit/s | 4 seconds, plus waiting time of the network | Under 30 seconds (NFR-004) |
| 10,000 records | 13 MB, with 1,300 bytes each. At 6 changes a day, one farm needs about 4.6 years to reach it | NFR-005 |
| One photo of 300 KB at 20 kbit/s | 2 minutes | Photos travel separately and prefer Wi-Fi |

**The two limits of NFR-004 do not fit together on 2G.** At 20 kbit/s, 30 seconds carry only 75 KB. A payload of 1 MB would take 400 seconds. So 1 MB is the largest size allowed, and 75 KB is the size to aim for on a weak network (NFR-019). Large first downloads, such as restoring a farm on a new phone, must be cut into parts that can resume ([[FP-129]]).

## 3. What runs out first

| Order | Bottleneck | Expected at | Response |
| --- | --- | --- | --- |
| 1 | **Money for SMS** | Growth, as soon as alerts are sent by SMS (M4) | Long sessions, alerts on the phone or by push first, a local SMS supplier, SMS alerts only in a plan that pays for them |
| 2 | Aniki's time to help farmers | Before Growth | Guide and sample farm in the app, agents of cooperatives |
| 3 | Photo storage | Between Growth and Success | Smaller photos, storage made for files, a limit per plan |
| 4 | Database after an outage | Success | Phones wait a random time before returning; a bigger server before a second one |
| 5 | Database storage | After Success | Older change-log entries summarized once every phone has them |

The path for growth stays the one of July 2026: a bigger database server first, then a copy for reports, then separate services for sync and notifications, then one cell per region.

## 4. Triggers

| Metric | Action threshold |
| --- | --- |
| Disk used | > 70% plan; > 85% act |
| Database processor at the evening peak | > 60% for a week: find the slow queries, then a bigger server |
| API requests under 300 ms | < 95% for a day: see SLO-5 |
| Average compressed size of a sync | > 75 KB: find what is sent for nothing |
| Cost of SMS in a month | > the amount set by Aniki (open question 2) |
| Cost per organization (NFR-023) | Above the income per organization for 2 months |
| Active farms | 500: run the load test of [[FP-242]] early, do not wait for M6 |

## 5. Cost model

The SMS price is 0.317 USD per SMS to Cameroon: [Twilio list price](https://www.twilio.com/en-us/sms/pricing/cm), read 2027-01-01. Extra operator fees may apply. Twilio was only an example in the February document; no supplier is chosen. A local supplier may be cheaper: to ask.

| Item | Now | At success |
| --- | --- | --- |
| Hosting, database, backups | Not chosen: [[FP-ADR-023 - Hosting for the pilot\|ADR-023]] | To estimate once hosting is chosen |
| SMS codes, new users | 0. Pilot: 20 codes = about 6 USD | 39,000 codes = about 12,360 USD, spread over the time it takes to reach 20,000 farms |
| SMS codes, each month | 0. Pilot: about 1 USD | 5,200 codes = about 1,650 USD |
| One SMS alert per farm per week (M4) | None | 86,667 SMS = about 27,470 USD a month, or 1.37 USD per farm |
| The same alert by WhatsApp (M4) | None | 86,667 messages = about 350 to 430 USD a month, or 0.02 USD per farm, **at resellers' prices** |
| Photo storage | None | Depends on hosting |
| Google Play account, developer tools | Not recorded here | Same |

**What this means:** at this price, one SMS alert a week costs more each month than everything else that could be estimated. The price of a plan must include it, or the alert must travel another way. WhatsApp would cost about 70 times less: 0.004 to 0.005 USD for each message, according to one reseller's pages ([July 2026](https://sleekflow.io/blog/whatsapp-business-price), [October 2026](https://help.sleekflow.io/en_US/pricing), read 2027-01-01). Meta's own list could not be read, so this must be checked before any decision. It reaches only people who have WhatsApp, internet, and who agreed. Each kind of message can use its own channel ([[FP-ADR-025 - Message channels chosen by configuration|ADR-025]]). This goes to [[FarmPulse - DD-009 Plans, Cooperatives and Channels|DD-009]] and [[FP-211]].

## Open questions

| # | Question | Owner | Needed by |
| --- | --- | --- | --- |
| 1 | How many changes does a real farm make in a day? | Aniki, measure in the pilot | M1, [[FP-169]] |
| 2 | What is the most Aniki can spend each month during the pilot, SMS included? | Aniki | M0, [[FP-104]] |
| 3 | What do local SMS suppliers charge, and do they deliver on MTN, Orange and Camtel? | Aniki | M0, [[FP-116]] |
| 4 | What is the real speed of the network at the pilot farms? | Aniki, measure | M1, [[FP-167]] |
| 5 | What does Meta's own price list say for "Rest of Africa"? | Aniki | M3, [[FP-260]] |

## Change log

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2027-01-01 | First draft |
| 0.2 | 2027-01-01 | First full draft, combining the 2026 documents and the decisions of 2027-01-01 |
| 0.3 | 2027-01-01 | Aniki's answers on managers, pay, the death alert, birds given away and message channels |
