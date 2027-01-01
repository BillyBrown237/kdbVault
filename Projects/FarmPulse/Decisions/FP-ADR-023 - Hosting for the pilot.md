---
type: adr
project: "[[FarmPulse]]"
adr: "023"
status: proposed
date: 2027-01-01
deciders: [Aniki]
tags: [farmpulse, adr]
---
# ADR-023 · Hosting for the pilot

**Status:** proposed · **Date:** 2027-01-01 · **Deciders:** Aniki · [[FarmPulse - Decision Log|Decision log]]

## Context and problem

The API, the worker, the database and the photos need a home from M0. The pilot of M1 brings the first real data of real farmers. February 2026 named Azure App Service. July 2026 wanted a managed container platform and left the choice open. Where does FarmPulse run until the end of the pilot?

Three facts weigh on the choice:

- Aniki already rents a VPS at Contabo, in the European Union. It is paid until 2027-03-15 and must be cancelled by 2027-02-15 to avoid a renewal ([[VPS]]). It hosts the URL Shortener, and [[QR Platform]] is planned there, with a design that uses all 8 GB of memory.
- A disaster may lose at most 15 minutes of server data, and service must return within 4 hours (NFR-007).
- Cameroon's law asks for an authorisation before personal data is sent abroad, and the lawyer has not answered yet ([[FarmPulse - Data Protection Impact Assessment|DPIA]], question 1).

## Decision drivers

- Cost close to zero before the first paying farm
- NFR-006 (99.5%) and NFR-007 reachable by one person
- Farmers' money data separated from public services that strangers use
- Moving later must be a deployment task, not a redesign
- PostGIS available

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| **A. One VPS with containers in the EU** | Aniki knows it: same tools, scripts and deployment as the [[URL-ADR-013 - Host version 1 on one VPS\|URL Shortener]]. Lowest cost. Fixed price. Full PostgreSQL with PostGIS | One machine: if it fails, sync stops until the restore. Updates, security and backups are Aniki's work. Data outside Cameroon |
| B. A VPS, with a managed PostgreSQL | The supplier keeps the database and its history. Example: Exoscale, a lesser-known European provider, offers PostGIS and a restore to a chosen moment ([Exoscale](https://www.exoscale.com/dbaas/postgresql/)) | Second supplier, second bill. The link between the two must be protected |
| C. Managed container platform with a managed database | Least machine work. Large clouds have regions in South Africa, such as [AWS Cape Town](https://aws.amazon.com/blogs/aws/now-open-aws-africa-cape-town-region). AWS copies the database log every five minutes, which fits the 15 minutes ([AWS](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_PIT.html)) | Price depends on use and is hard to predict. More to learn. Still outside Cameroon |
| D. Hosting in Cameroon | Data stays in the country, near the users. Camtel sells VPS: 2 processors, 8 GB of memory, 100 GB of hard disk and 2 Mbps for 28,500 FCFA a month, and announces 99.9% availability ([Camtel](https://hosting.camtel.cm/)). ST Digital opened a data centre in Douala in January 2021 ([ITWeb Africa](https://itweb.africa/content/xA9POvNZjo8vo4J8), 9 February 2021); no official price was found | 2 Mbps is little for photos. No managed database seen on Camtel's page. Backup copies also have to stay in the country, or the legal question returns. Nobody here has tried them |

All pages read on 2027-01-01. Checked and set aside: Scaleway, whose [documentation](https://www.scaleway.com/en/docs/managed-databases-for-postgresql-and-mysql/how-to/manage-backups/) describes scheduled backups and snapshots, but where no restore to a chosen moment was found; free plans, which Aniki no longer wants.

## Decision

Claude proposes **A. One VPS with containers in the EU**, in two steps. It waits for Aniki's agreement.

1. **M0: the VPS Aniki already has.** Only invented data. No extra cost. If QR Platform moves in first, measure the memory before adding FarmPulse.
2. **Before the first real farmer ([[FP-168]]): a server used by FarmPulse alone**, at the same or another supplier, **if the lawyer agrees with hosting in the EU**. If not, option D with the same containers.

What makes it safe enough:

- The application, the worker and PostgreSQL run in containers with memory limits.
- The database log is copied all the time to storage at **another** supplier, with a full copy each day. Both are encrypted before they leave.
- Photos go to object storage, not to the server's disk.
- A restore is tried in M0, then every month.

**Why not share one server during the pilot?** The URL Shortener is open to the whole internet. A fault there should not open the door to farmers' debts and profits.

## Consequences

- Good: nothing new to pay or to learn in M0.
- Good: the legal answer can arrive late without blocking the development.
- Good: containers, PostgreSQL and standard object storage can move to B, C or D.
- Bad: one machine is one point of failure. Phones keep working without it, so a fault delays sync and sign-in, not the farmer's day.
- Bad: 15 minutes of maximum loss depends on a copy that Aniki sets up and watches alone. An alert must say when it stops.
- Bad: a second server is a new cost from the pilot on. Its price is not in this note, because no supplier is chosen.
- Bad: moving to Cameroon would also mean finding local storage for the backups and the photos.

## Confirmation

- [[FP-104]]: deployment, return to the previous version, and a timed restore on an empty machine in under 4 hours.
- From M0: an alert when the last copy of the log is older than 15 minutes.
- Measure the delay from Douala and from a farm during the pilot.
- **Review before M3**, when farms start to pay: then compare again with B, using measured figures.

**What Aniki must decide:** the two steps above; whether to keep the current VPS, before 2027-02-15; and the monthly budget for the pilot.

## Links

- [[FarmPulse - DD-001 System Architecture|DD-001]] · [[FarmPulse - Capacity Plan]] · [[FarmPulse - RB-003 Restore the Database|RB-003]] · [[FarmPulse - Data Protection Impact Assessment|DPIA]]
- How Aniki decided elsewhere: [[SPP-ADR-009 - One server in the EU for the beta|SPP-ADR-009]] · [[QR-ADR-004 - Contabo VPS first, migrate when funded|QR-ADR-004]] · [[URL-ADR-013 - Host version 1 on one VPS|URL-ADR-013]]
