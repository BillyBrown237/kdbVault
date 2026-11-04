---
type: ops
project: "[[Anti-Theft App]]"
status: draft
created: 2026-10-29
tags: [anti-theft, ops]
---
# Anti-Theft App - Infrastructure and Operations

## Environments

| Environment | Purpose | URL |
| --- | --- | --- |
| Development | | |
| Staging | | |
| Production | | |

## Components

| Component | Choice | Status |
| --- | --- | --- |
| API | ASP.NET Core Web API | Decided |
| Database | PostgreSQL | Proposed |
| Photo storage | Azure Blob or S3-compatible | Open ([[AT-ADR-010 - Photo storage\|ADR-010]]) |
| Hosting | Managed or VPS with Docker | Open ([[AT-ADR-011 - Hosting\|ADR-011]]) |
| Email | Transactional email provider | Open |
| App tooling | Firebase (Spark plan) | Decided |

## Secrets management

<!-- To define -->

## Backups

<!-- To define -->

## Monitoring and alerts

<!-- To define -->

## Monthly costs

Tracked to know when the "Pro covers costs" gate is met.

| Month | Hosting | Database | Storage | Email | Other | Total |
| --- | --- | --- | --- | --- | --- | --- |
| | | | | | | |

## Incident runbook

<!-- To define -->
