---
type: project
status: planning
project_key: URL
adr_prefix: URL-ADR
tier: S
language: en
standard_version: 1.0
personal_data: true
public_service: true
uptime_promise: true
public_api: true
owner: Aniki
created: 2026-12-21
updated: 2026-12-21
tags: [project, url-shortener, aspire, dotnet, nextjs, postgresql, redis]
---
# URL Shortener

A URL shortener built with Aspire: version 1 is a learning project, designed to grow later into a real product.

**Tier:** S · **Key:** URL · **Language:** en · Documented per the [[Project Documentation Standard]].

**Target:** version 1 public by 2027-01-01, on free hosting · **Current milestone:** M1 Learn Aspire locally (not started) · **Next decisions:** accept or change ADR-002, ADR-004, ADR-006 and ADR-007; daily hours until 2027-01-01 ([[URL Shortener - Brief#Open questions|Brief open question 1]]).

## How to read this project

Start with the [[URL Shortener - Brief|Brief]] (why, scope, requirements FR/NFR, open questions), then the [[URL Shortener - Decision Log|decisions]], then the [[URL Shortener - Backlog|backlog]]. Terms are defined once in the [[URL Shortener - Glossary|Glossary]].

```mermaid
flowchart LR
  V[Visitor] -->|"form, /shortcode"| WEB["Next.js web app<br/>Vercel"]
  WEB -->|lookup| R[("Redis<br/>Upstash")]
  WEB -.->|"miss, create, clicks"| API["ASP.NET Core API<br/>Render"]
  K["API clients with a key<br/>e.g. QR Platform"] --> API
  API --> PG[("PostgreSQL<br/>Neon")]
  API --> R
```

Locally, one Aspire AppHost runs all of these (PostgreSQL and Redis as containers) with the dashboard.

## Milestones

| Milestone | Outcome | Epics |
| --- | --- | --- |
| M1 Learn Aspire locally | `aspire run` starts the web app, API, PostgreSQL and Redis; links are created from the form and the API, redirected, counted, changed and disabled; tests run against the AppHost | [[URL-E01\|E01 Aspire foundation]] · [[URL-E02\|E02 Short links]] |
| M2 First deployment | Version 1 public on Vercel, Render, Neon and Upstash at zero cost | [[URL-E03\|E03 First deployment]] |
| Later | A VPS and a domain if money allows ([[URL-ADR-003 - Deploy version 1 to Docker Compose with aspire deploy\|ADR-003]]); QR Platform uses the API ([[URL-ADR-007 - QR Platform uses the URL Shortener API and keeps a link mapping table\|ADR-007]]); raise the tier if it becomes a real product | — |

## Document index

| Area | Document | Status |
| --- | --- | --- |
| Product | [[URL Shortener - Brief\|Brief]] (FR-001 to FR-010, NFR-001 to NFR-012; FR-006 retired) | Draft v0.3 |
| Product | [[URL Shortener - Glossary\|Glossary]] | Draft |
| Decisions | [[URL Shortener - Decision Log\|Decision log]] (7 ADRs) | 2 accepted, 4 proposed, 1 rejected |
| | [[URL-ADR-001 - Orchestrate the solution with Aspire\|ADR-001]] Aspire · [[URL-ADR-005 - Next.js web app on Vercel\|ADR-005]] Next.js on Vercel | Accepted |
| | [[URL-ADR-002 - ASP.NET Core minimal API with PostgreSQL and Redis\|ADR-002]] API, PostgreSQL, Redis · [[URL-ADR-004 - Host version 1 for free on Vercel, Render, Neon and Upstash\|ADR-004]] free hosting · [[URL-ADR-006 - Click records store coarse, non-identifying fields only\|ADR-006]] click records · [[URL-ADR-007 - QR Platform uses the URL Shortener API and keeps a link mapping table\|ADR-007]] QR Platform integration | Proposed |
| | [[URL-ADR-003 - Deploy version 1 to Docker Compose with aspire deploy\|ADR-003]] Docker Compose on a VPS | Rejected for version 1; migration path |
| Reliability | [[URL Shortener - SLOs and Error Budgets\|SLOs and Error Budgets]] | Draft (template) |
| Security | [[URL Shortener - Threat Model\|Threat Model]] (19 threats, 5 accepted risks) | Draft v0.2 |
| Security | [[URL Shortener - Data Protection Impact Assessment\|Data Protection Impact Assessment]] | Draft v0.3 |
| Operations | [[URL Shortener - Incident Response\|Incident Response]] | Draft (template) |
| Operations | [[URL Shortener - Postmortem Template\|Postmortem Template]] | Draft (template) |
| Engineering | [[URL Shortener - API Style Guide\|API Style Guide]] | Draft (template, before URL-105) |
| Delivery | [[URL Shortener - Backlog\|Backlog]] (3 epics, 17 stories, 59 points; Must 43) | Draft |
| Launch | [[URL Shortener - Production Readiness Review\|Production Readiness Review]] | Draft (template) |

## Stack

Aspire 17 AppHost in C# on .NET 11 · ASP.NET Core minimal API · Next.js web app · PostgreSQL (EF Core) · Redis. Hosted for free: Vercel (web app and redirects), Render (API), Neon (PostgreSQL), Upstash (Redis). See [[URL Shortener - Decision Log|the decision log]].

## Tasks

- [ ] Decide the hours per day until 2027-01-01 and check that the Must stories (43 points) fit 📅 2026-12-22
- [ ] Accept or change ADR-002, ADR-004, ADR-006 and ADR-007
- [ ] Pick the short code format (Brief open question 6)
- [ ] Fill the API style guide before [[URL-105]]
- [ ] Answer the threat model's open questions (Safe Browsing non-commercial use, Turnstile cookies, Neon backups, Upstash rights, rate-limit values)
- [ ] Turn on two-factor authentication on GitHub, Vercel, Render, Neon, Upstash, Cloudflare and Google Cloud before deploying
- [ ] Before launch: privacy notice and abuse contact, click retention, processors' regions and terms ([[URL Shortener - Data Protection Impact Assessment|DPIA]])
- [ ] Check Vercel's Hobby terms (Brief open question 10)
- [ ] Start M1 with [[URL-101]]
- [ ] Run the validator after changes: `python3 "Standards/Project Documentation Standard/scripts/validate_project.py" --project "URL Shortener"`
