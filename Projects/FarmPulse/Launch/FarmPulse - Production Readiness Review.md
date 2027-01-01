---
type: checklist
project: "[[FarmPulse]]"
status: draft
version: 0.2
owner: Aniki
created: 2027-01-01
updated: 2027-01-01
tags: [farmpulse, checklist]
---
# FarmPulse - Production Readiness Review

| | |
| --- | --- |
| **Purpose** | Confirm a release is safe to open: operable, observable, recoverable, defended |
| **How** | Copy per launch, check items with evidence; unmet items need an accepted-risk line |
| **First use** | The farmer pilot of M1 ([[FarmPulse - Launch Plan]]) |
| **Evidence** | A link, a test result, or a date and the name of who checked. "It should work" is not evidence |

Items marked **(blocking)** cannot be accepted as a risk: without them, no real farmer starts.

## 1. Design and decisions
- [ ] Design docs for shipped parts are approved and match what was built: DD-001 to DD-004, DD-006, DD-007, DD-008
- [ ] No ADR the release depends on is still proposed: [[FarmPulse - Decision Log]]
- [ ] The broiler rules are confirmed or corrected by the farmer ([[FP-166]]) **(blocking)**

## 2. Reliability and operations
- [ ] Rollback exercised this release ([[FP-104]])
- [ ] A phone with an **older version** of the app still syncs after the server is updated
- [ ] Every alert has a tested runbook; the "To add" lines of [[FarmPulse - RB-001 Sync Backlog Growing|RB-001]], [[FarmPulse - RB-002 SMS Codes Not Delivered|RB-002]] and [[FarmPulse - RB-003 Restore the Database|RB-003]] are completed
- [ ] The missing runbooks listed in [[FarmPulse - Incident Response#6. Runbooks|Incident Response]] exist
- [ ] SLOs measured and met on the test phones: [[FarmPulse - SLOs and Error Budgets]]
- [ ] Simulated phones: no lost and no doubled change, with lost connections, wrong clocks and repeated sends ([[FP-130]]) **(blocking)**
- [ ] The phone and the server give the same results on every calculation case ([[FP-115]]) **(blocking)**
- [ ] Someone else knows where the access is kept and how to reach the farmers

## 3. Data
- [ ] Backups off-site; restore tested within 30 days, in under 4 hours **(blocking)**
- [ ] After that restore, the phones sent again what the server had lost
- [ ] A farm is restored on a new phone, complete ([[FP-129]]) **(blocking)**
- [ ] The app shows clearly which records are only on the phone ([[FP-127]])
- [ ] Retention and deletion verified: an account is deleted, and stays deleted after a restore ([[FP-122]])

## 4. Security and privacy
- [ ] Threat model reviewed, and its accepted risks agreed by Aniki: [[FarmPulse - Threat Model]]
- [ ] DPIA reviewed and legal review done: questions 1 to 4 of the [[FarmPulse - Data Protection Impact Assessment#7. Conclusion|DPIA]] answered in writing **(blocking)**
- [ ] The consent text is shown, recorded, and can be refused ([[FP-120]]) **(blocking)**
- [ ] The phone database cannot be opened without its key, on the released version ([[FP-123]]) **(blocking)**
- [ ] The database and its key are excluded from the phone's automatic backups
- [ ] One organization cannot read another, tested on every API address ([[FP-119]]) **(blocking)**
- [ ] No secrets in repositories; security headers verified
- [ ] Logs and error reports searched for phone numbers, names and amounts: none found
- [ ] SMS limits and the daily spending limit are active
- [ ] The key that signs the app has a safe copy, and its restore has been tried

## 5. Product and support
- [ ] Milestone exit criteria met, except those that only the pilot can prove: [[FarmPulse - Roadmap#M1 · Broilers|Roadmap, M1]]
- [ ] The worked example gives exactly: cost 1,853,000; profit 510,000; cash 2,143,000; owed 220,000; 1,057 as the lowest price for 410 birds
- [ ] Every dose and waiting period in the broiler pack names its label or vet; none was written by AI **(blocking)**
- [ ] The safe-to-sell warning appears before a sale **and** before home use ([[FP-152]], [[FP-155]])
- [ ] Journeys J1 to J6 done in French and in English, in airplane mode, on a phone with 1 GB of memory
- [ ] Reminders appear at the right time on each phone model of the pilot, with the phone unused since the day before ([[FP-149]])
- [ ] Speed, size and battery measured on a low-end phone ([[FP-167]])
- [ ] Help and support contact published in the project's languages, and a person answers it
- [ ] The app says that it records and reminds, and does not replace a vet

## Sign-off

| Release | Date | Accepted risks | Decision |
| --- | --- | --- | --- |
| Pilot, M1 | Not set | To list from the [[FarmPulse - Threat Model#6. Accepted risks\|Threat Model]] | Not reviewed yet: nothing is built |

## Change log

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2027-01-01 | First draft |
| 0.2 | 2027-01-01 | First full draft, combining the 2026 documents and the decisions of 2027-01-01 |
