---
type: adr
project: "[[URL Shortener]]"
adr: "003"
status: rejected
date: 2026-12-21
deciders: [Aniki]
tags: [url-shortener, adr, aspire, deployment]
---
# ADR-003 · Deploy version 1 to Docker Compose with aspire deploy

**Status:** rejected · **Date:** 2026-12-21 · **Deciders:** Aniki · [[URL Shortener - Decision Log|Decision log]]

> **Rejected for version 1 on 2026-12-21:** Aniki has no server, so version 1 runs on free hosting ([[URL-ADR-004 - Host version 1 for free on Vercel, Render, Neon and Upstash|ADR-004]]). This design is kept as the migration path if money allows a VPS; a new ADR will accept it then.

## Context and problem

Version 1 is complete only when it is deployed with Aspire (NFR-006, milestone M2). Aspire's built-in targets all support both `aspire publish` and `aspire deploy`: Docker Compose, Kubernetes, Azure Kubernetes Service, Azure Container Apps and Azure App Service ([aspire.dev, Deploy with Aspire](https://aspire.dev/deployment/deploy-with-aspire/), read 2026-12-21). The host, domain and budget are not chosen yet (Brief open question 7).

## Decision drivers

- Learn Aspire's deployment workflow (`aspire publish`, `aspire deploy`, parameters)
- Lowest cost and least to operate for one developer
- Secrets supplied at deploy time, never committed (NFR-006)
- Room to move to a bigger target when the real product needs it

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| Docker Compose on one Linux server | `aspire publish` writes a `docker-compose.yaml` and a `.env` with unfilled parameters; `aspire deploy` also builds the images and runs `docker compose up` ([aspire.dev, Deploy to Docker Compose](https://aspire.dev/deployment/docker-compose/), read 2026-12-21); same hosting style [[QR Platform]] plans | One server is a single point of failure; HTTPS, reverse proxy, backups and OS updates are done by hand |
| Azure Container Apps | Managed; scales; first-class Aspire target | Needs an Azure subscription and a monthly cost not yet known; ties version 1 to Azure |
| Kubernetes | Stable in Aspire 17 ([aspire.dev, What's new in Aspire 17](https://aspire.dev/whats-new/aspire-17/)); what large systems use | A cluster to run and pay for; much more to learn than version 1 needs |

## Decision

Proposed: **Docker Compose on one Linux server**, because it is the smallest real deployment, fits a one-person project and matches how [[QR Platform]] will run. The server, domain and cost wait for Brief open question 7. How `aspire deploy` reaches a remote server (a Docker context over SSH, or copying the generated files and running `docker compose up` there) is checked in [[URL-110]]; it is not stated on the pages read.

## Consequences

- Good: cheap and simple; the generated files can be read and understood line by line.
- Good: the AppHost stays the single description of the system; moving to Azure Container Apps or Kubernetes later means adding a compute environment, not rewriting services.
- Bad: no automatic failover; an outage of the server is an outage of every link (matters once the uptime promise applies, see [[URL Shortener - SLOs and Error Budgets]]).
- Bad: TLS certificates, backups and patching need their own runbooks before the service is public.

## Confirmation

- [[URL-110]] is Done: a link created on the server redirects, and the repository secret scan finds nothing.
- Revisit before the real-product decision, together with the SLOs.

## Links

- [[URL Shortener - Brief]] · [[URL Shortener - Production Readiness Review]]
