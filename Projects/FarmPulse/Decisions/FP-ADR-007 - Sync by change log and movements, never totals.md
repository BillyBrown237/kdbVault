---
type: adr
project: "[[FarmPulse]]"
adr: "007"
status: accepted
date: 2027-01-01
deciders: [Aniki]
tags: [farmpulse, adr]
---
# ADR-007 · Sync by change log and movements, never totals

**Status:** accepted · **Date:** 2027-01-01 · **Deciders:** Aniki · [[FarmPulse - Decision Log|Decision log]]

## Context and problem

Farmers work without internet for days or weeks. Several people may record for the same batch on different phones. When the phones meet the server, nothing may be lost and nothing may count twice.

The February 2026 design sent whole records and let the last one win. Example: a batch has 980 live birds. Phone A records 3 deaths and sends "977". Phone B, offline, records 2 deaths and sends "978". The last one wins, and deaths disappear. The right answer is 975. February also used the phone's clock to know what was new, so a phone with a wrong date could miss records for ever.

**Where the decision comes from.** The July 2026 architecture, sections 10.1 to 10.3, settled the change log, the cursor given by the server, the merge by kind of record and the photos sent apart. Its list of risks asks for a simulator. Aniki's father sells in parts and records late ([[FarmPulse - Farmer Research|Farmer Research]]), which confirms the need. Two details were added on 2027-01-01: one counter per organization, and the rule for two corrections of the same record. They are explained in DD-003.

## Decision drivers

- No record lost, however long the phone is offline (NFR-009)
- The same figures on every phone and on the server
- Backdated records are normal
- Phone clocks can be wrong
- Small exchanges on 2G (NFR-019)
- A worker's phone never receives money (FR-006)

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| **Change log with movements** | Two people's work adds up. Every change can be repeated safely. Full history. Small messages | The engine must be written and tested with care. Live counts must be calculated |
| Whole records, last one wins (February) | Simple to write | Loses records, as in the example above. Depends on clocks |
| A ready-made sync service | Less code to write | Copies database rows, so farm rules and the money filter must be rebuilt around it. Another service to run and depend on |
| General merge structures (CRDT) | Automatic merging, proven theory | They always merge, but cannot say that 410 birds cannot be sold twice. Heavier on small phones |

## Decision

We choose **Change log with movements** because adding up what each person did is the only way to keep everybody's work, and because it gives the history the farmer needs anyway.

The rules:

1. Every record has an ID made on the phone (UUIDv7).
2. Every change is written in a log, in the same transaction as the record, with its own ID. Sending it twice has no effect.
3. **Counts and stocks are never sent.** Only movements are: 3 deaths, 400 sold, 2 bags given.
4. Names and other attributes merge field by field, in the order of the server. Both values stay in the history.
5. Money is only added. A mistake is voided and replaced.
6. The server gives each change a number, per organization. A phone asks for what comes after its last number. Neither the event date nor the entry date is used.
7. The server sends only what this member may see.
8. What is refused or impossible is shown to a person. Nothing is dropped in silence.

## Consequences

- Good: with two phones, 3 deaths and 2 deaths make 5, in any order.
- Good: a wrong clock cannot hide a record.
- Good: late records need no special treatment in sync.
- Bad: two people who record the same dead birds are counted twice. The form shows what is already recorded, and a correction fixes the rest.
- Bad: figures are calculated, so they need indexes and care to stay fast on low-end phones.
- Bad: this is the riskiest part of the code. It gets its own simulator before any feature uses it.
- Bad: old formats must be understood for ever, because a phone can stay offline for months.

## Confirmation

- [[FP-130]]: simulated phones with cuts, repeated messages, restarts and wrong clocks all end with the figures of the server, at every change of the code.
- [[FP-126]]: a week of records syncs in under 30 seconds.
- During the pilot: no lost record ([[FP-169]], NFR-009). One lost record reopens this decision.

## Links

- Design: [[FarmPulse - DD-003 Offline Sync|DD-003]]
- [[FP-ADR-010 - Animal counts come from movements|ADR-010]] · [[FP-ADR-011 - Sales and payments are separate records|ADR-011]] · [[FP-ADR-016 - Two dates on every record|ADR-016]] · [[FP-ADR-018 - Roles per organization, with money hidden from workers|ADR-018]]
- Runbook: [[FarmPulse - RB-001 Sync Backlog Growing|RB-001]]
