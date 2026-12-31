---
type: adr
project: "[[Social Proof Platform]]"
adr: "SPP-ADR-009"
status: accepted
owner: Aniki
created: 2026-12-29
updated: 2026-12-29
tags: [social-proof-platform, adr]
---
# SPP-ADR-009: One server in the EU for the beta

**Status:** Accepted 2026-12-29 · Back to [[Social Proof Platform - Decision Log|Decision Log]]

## Context
The beta is small. The first users are in Central Africa, later ones anywhere. Public widgets are served by the CDN and hardly depend on server location.

## Options considered

| Option | For | Against |
| --- | --- | --- |
| A. One EU server running containers, with managed PostgreSQL | Cheap; simple; database backups handled | The application has a single point of failure |
| B. Managed container platform | Less server care | Higher and less predictable cost |
| C. Hosting in Cameroon | Data stays in the country | Fewer managed services; needs its own study |

## Decision
**A**, conditional on legal advice about moving Cameroonian personal data abroad (see the DPIA). Supplier to be chosen in M0.

## Consequences
- Everything runs in containers, so moving is a deployment task
- If advice requires local hosting, only the database and media location change
