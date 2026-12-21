---
type: adr
project: "[[URL Shortener]]"
adr: "001"
status: accepted
date: 2026-12-21
deciders: [Aniki]
tags: [url-shortener, adr, aspire]
---
# ADR-001 · Orchestrate the solution with Aspire

**Status:** accepted · **Date:** 2026-12-21 · **Deciders:** Aniki · [[URL Shortener - Decision Log|Decision log]]

## Context and problem

The URL Shortener is several processes that must start, find each other and be observed together: an API, a database, a cache, later a web front end, integration tests and a deployment. Version 1 is a learning project ([[URL Shortener - Brief|Brief]]), and Aniki asked on 2026-12-21 to use Aspire in it. The question is how the solution is wired and run, locally and when deployed.

## Decision drivers

- Aniki's stated goal: learn Aspire on this project
- One command to start everything on a fresh clone (NFR-001)
- Logs, traces and metrics from the first day (NFR-002)
- A path from local development to deployment without rewriting configuration (NFR-006)
- Fits the [[Engineering Standards]]: .NET, allowed licences (Aspire is MIT, [github.com/microsoft/aspire](https://github.com/microsoft/aspire), read 2026-12-21)

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| Aspire AppHost in C# | Meets the learning goal; `aspire run` starts the API, containers and dashboard together; PostgreSQL and Redis integrations wire connections and health checks; the same AppHost publishes and deploys to Docker Compose, Kubernetes or Azure ([aspire.dev, Deploy with Aspire](https://aspire.dev/deployment/deploy-with-aspire/), read 2026-12-21) | One more layer to learn; Aspire moves fast and 17.0 shipped breaking changes ([aspire.dev, What's new in Aspire 17](https://aspire.dev/whats-new/aspire-17/)); generated deployment files must still be understood |
| Docker Compose written by hand, ASP.NET Core services | Widely known; nothing new to learn; what [[QR Platform]] plans | Misses the learning goal; telemetry, health checks and dashboard set up by hand; development and production configuration drift apart |
| Run each piece by hand (local PostgreSQL and Redis installs, `dotnet run`) | Nothing to set up at first | Manual setup on every machine; no learning; no deployment path |

## Decision

We choose **Aspire AppHost in C#**, because Aniki chose Aspire for this project and learning it is version 1's goal. The AppHost is written in C# rather than TypeScript (TypeScript AppHosts are generally available since Aspire 13.5, [aspire.dev, What's new in Aspire 13.5](https://aspire.dev/whats-new/aspire-13-5/)) so the whole solution stays in one language. Aspire 17.0 needs .NET 10 or later; the .NET version is Brief open question 2.

## Consequences

- Good: one command starts the whole solution; the dashboard shows every resource, log and trace; integrations replace hand-written connection strings; deployment reuses the same model.
- Good: what is learned here applies to [[QR Platform]] and other .NET projects.
- Bad: upgrades between Aspire versions may need code changes; pin the Aspire version and read each release's breaking changes before upgrading.
- Bad: a container runtime is required on every development machine and in CI.

## Confirmation

- [[URL-101]] is Done and the fresh-clone test of NFR-001 passes.
- At the end of M1, Aniki reviews whether Aspire helped or got in the way; a change gets a new ADR.

## Links

- [[URL Shortener - Brief]] · [[URL Shortener - Glossary]]
- [[URL-ADR-002 - ASP.NET Core minimal API with PostgreSQL and Redis|ADR-002]] (what the AppHost runs) · [[URL-ADR-003 - Deploy version 1 to Docker Compose with aspire deploy|ADR-003]] (where it is deployed)
