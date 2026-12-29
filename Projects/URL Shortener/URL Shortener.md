---
type: project
status: planning
project_key: URL
adr_prefix: URL-ADR
tier: S
language: en
standard_version: 1.3
personal_data: true
public_service: true
uptime_promise: true
public_api: true
owner: Aniki
created: 2026-12-21
updated: 2026-12-29
tags: [project, url-shortener, aspire, dotnet, nextjs, postgresql, redis]
---
# URL Shortener

A URL shortener built with Aspire: version 1 is a learning project, designed to grow later into a real product.

**Tier:** S · **Key:** URL · **Language:** en · Documented per the [[Project Documentation Standard]].

**Code:** `~/RiderProjects/UrlShortner` (git, working branch `develop`; remote `BillyBrown237/UrlShortener-api` on GitHub, private). The web app has its own repository, `~/WebstormProjects/UrlShortener-web` (remote `BillyBrown237/UrlShortener-web`): it holds the Next.js shell since 2026-12-25, with the same branches as the API repository (working branch `develop`), the form of [[URL-109]] and the redirect of [[URL-106]] since 2026-12-26 and the limit per visitor of [[URL-113]] since 2026-12-28 and the Turnstile check of [[URL-117]], and both languages of [[URL-119]] and the clicks of [[URL-107]] (last commit `b8c7e59`, pushed). Neither repository needs the other's code: each starts with its own command ([[URL-ADR-010 - Start the web app and the backend separately|ADR-010]]). The solution is `UrlShortener.slnx` and the projects are named `UrlShortener.*`; only the folder keeps the old spelling. The solution skeleton was set up on 2026-12-22 from the Aspire 17.0.2 templates: AppHost, service defaults, API and two test projects. Its README describes the layout and where each story lands.

**Target:** version 1 public by 2027-01-01, on free hosting · **Current milestone:** M1 Learn Aspire locally (in progress: [[URL-101]] to [[URL-104]] done; [[URL-111]] in review, built before [[URL-105]] which depends on it; [[URL-105]] in review since 2026-12-25: pushed, waiting for the CI result; [[URL-109]] in review since 2026-12-26: pushed in both repositories, waiting for the CI results and the test on a phone; [[URL-106]] in review since 2026-12-26: pushed in both repositories with fixes to the earlier stories, waiting for the CI results; [[URL-113]] in review since 2026-12-26: pushed on 2026-12-28 with the separation of the web app and the backend, waiting for the CI results; [[URL-117]] in review since 2026-12-28: built and proven with Cloudflare's test keys, pushed, waiting for the CI result; since 2026-12-28 the web app talks to the API only and Redis is the API's own, a change to [[URL-106]] and [[URL-113]] that is pushed in both repositories and waits for the CI results, [[URL-ADR-011 - The web app reaches Redis only through the API|ADR-011]]; [[URL-116]] in review since 2026-12-28: built and proven with a stand-in for Google, pushed in both repositories, waiting for the CI results and a try with a real Google key; [[URL-108]] in review since 2026-12-28: built in the API repository, pushed, waiting for the CI result; [[URL-118]] in review since 2026-12-28: the API's errors in English and French, built in the API repository, pushed, waiting for the CI result; [[URL-119]] in review since 2026-12-28: the website in English and French, pushed in the web repository, waiting for the CI result and a reading on a real phone; [[URL-107]] in review since 2026-12-28: clicks and statistics, pushed in both repositories, waiting for the CI results; [[URL-112]] in review since 2026-12-28: changing a link's destination, built in the API repository, pushed on 2026-12-29, waiting for the CI result) · **Next decisions:** accept or change ADR-002, ADR-007 and ADR-008; daily hours until 2027-01-01 ([[URL Shortener - Brief#Open questions|Brief open question 1]]).

## How to read this project

Start with the [[URL Shortener - Brief|Brief]] (why, scope, requirements FR/NFR, open questions), then the [[URL Shortener - Decision Log|decisions]], then the [[URL Shortener - Backlog|backlog]]. Each story has a *Tasks* section that breaks its work into steps. Terms are defined once in the [[URL Shortener - Glossary|Glossary]]. Before writing code, read the [[URL Shortener - Engineering Notes|Engineering Notes]] (critical path, stack, rules of the code), the [[URL Shortener - API Style Guide|API style guide]] (conventions, errors, endpoints) and the [[URL Shortener - Test Strategy|test strategy]].

```mermaid
flowchart LR
  V[Visitor] -->|"form, /shortcode"| WEB["Next.js web app<br/>Vercel"]
  WEB -->|"create, look up, clicks"| API["ASP.NET Core API<br/>Render"]
  K["API clients with a key<br/>e.g. QR Platform"] --> API
  API --> PG[("PostgreSQL<br/>Aiven")]
  API --> R[("Redis<br/>Upstash")]
```

Locally, the Aspire AppHost runs the API, PostgreSQL and Redis (the last two as containers) with the dashboard. The web app runs on its own with `npm run dev`.

## Milestones

| Milestone | Outcome | Epics |
| --- | --- | --- |
| M1 Learn Aspire locally | `aspire run` starts the API, PostgreSQL and Redis, and the web app starts on its own; links are created from the form and the API, redirected, counted, changed and disabled; tests run against the AppHost | [[URL-E01\|E01 Aspire foundation]] · [[URL-E02\|E02 Short links]] |
| M2 First deployment | Version 1 public on Vercel, Render, Aiven and Upstash at zero cost | [[URL-E03\|E03 First deployment]] · [[URL-E04\|E04 API documentation and French]] (the launch does not wait for it) |
| Later | A domain, which Aniki will buy (decided 2026-12-22); a VPS if money allows ([[URL-ADR-003 - Deploy version 1 to Docker Compose with aspire deploy\|ADR-003]]); QR Platform uses the API ([[URL-ADR-007 - QR Platform uses the URL Shortener API and keeps a link mapping table\|ADR-007]]); raise the tier if it becomes a real product | — |

## Document index

| Area | Document | Status |
| --- | --- | --- |
| Strategy | [[URL Shortener - Free Database Hosting Research\|Free Database Hosting Research]] (19 hosts checked; Aiven chosen instead of Neon) | Draft v0.2 |
| Product | [[URL Shortener - Brief\|Brief]] (FR-001 to FR-013, NFR-001 to NFR-012; FR-006 retired) | Draft v0.14 |
| Product | [[URL Shortener - Glossary\|Glossary]] | Draft |
| Decisions | [[URL Shortener - Decision Log\|Decision log]] (12 ADRs) | 7 accepted, 3 proposed, 1 rejected, 1 superseded |
| | [[URL-ADR-001 - Orchestrate the solution with Aspire\|ADR-001]] Aspire · [[URL-ADR-005 - Next.js web app on Vercel\|ADR-005]] Next.js on Vercel · [[URL-ADR-006 - Click records store coarse, non-identifying fields only\|ADR-006]] click records · [[URL-ADR-009 - Redirect short links with 302 Found\|ADR-009]] redirect with `302` · [[URL-ADR-010 - Start the web app and the backend separately\|ADR-010]] web app and backend apart · [[URL-ADR-011 - The web app reaches Redis only through the API\|ADR-011]] Redis only through the API · [[URL-ADR-012 - Organise the web app by feature with next-intl and Zustand\|ADR-012]] structure, languages and state of the web app | Accepted |
| | [[URL-ADR-002 - ASP.NET Core minimal API with PostgreSQL and Redis\|ADR-002]] API, PostgreSQL, Redis · [[URL-ADR-008 - Host version 1 for free on Vercel, Render, Aiven and Upstash\|ADR-008]] free hosting · [[URL-ADR-007 - QR Platform uses the URL Shortener API and keeps a link mapping table\|ADR-007]] QR Platform integration | Proposed |
| | [[URL-ADR-003 - Deploy version 1 to Docker Compose with aspire deploy\|ADR-003]] Docker Compose on a VPS | Rejected for version 1; migration path |
| | [[URL-ADR-004 - Host version 1 for free on Vercel, Render, Neon and Upstash\|ADR-004]] free hosting with Neon | Superseded by ADR-008 |
| Reliability | [[URL Shortener - SLOs and Error Budgets\|SLOs and Error Budgets]] | Draft (template) |
| Security | [[URL Shortener - Threat Model\|Threat Model]] (19 threats, 5 accepted risks) | Draft v0.15 |
| Security | [[URL Shortener - Data Protection Impact Assessment\|Data Protection Impact Assessment]] | Draft v0.10 |
| Operations | [[URL Shortener - Incident Response\|Incident Response]] | Draft (template) |
| Operations | [[URL Shortener - Postmortem Template\|Postmortem Template]] | Draft (template) |
| Engineering | [[URL Shortener - Engineering Notes\|Engineering Notes]] (critical path, stack and versions, additions and exceptions, repositories; 13 open questions, 5 of them answered) | Draft v0.29 |
| Engineering | [[URL Shortener - API Style Guide\|API Style Guide]] (conventions, error catalog, endpoints; proposals marked; 8 open questions, all answered) | Draft v0.14 |
| Engineering | [[URL Shortener - Test Strategy\|Test Strategy]] (4 critical properties, levels, gates; 5 open questions, 4 of them answered) | Draft v0.31 |
| Delivery | [[URL Shortener - Backlog\|Backlog]] (4 epics, 21 stories, 75 points; Must 43) | Draft |
| Launch | [[URL Shortener - Production Readiness Review\|Production Readiness Review]] | Draft (template) |

## Stack

Aspire 17 AppHost in C# on .NET 11 · ASP.NET Core minimal API · Next.js web app · PostgreSQL (EF Core) · Redis. Hosted for free: Vercel (web app and redirects), Render (API), Aiven (PostgreSQL), Upstash (Redis). See [[URL Shortener - Decision Log|the decision log]].

## Tasks

- [ ] Decide the hours per day until 2027-01-01 and check that the Must stories (43 points) fit 📅 2026-12-22
- [ ] Accept or change ADR-002, ADR-007 and ADR-008 (ADR-006 was accepted on 2026-12-28)
- [x] Choose the database host: Aiven, chosen on 2026-12-22 ([[URL Shortener - Free Database Hosting Research|research]], [[URL-ADR-008 - Host version 1 for free on Vercel, Render, Aiven and Upstash|ADR-008]])
- [ ] Buy the domain: pick the name and the registrar, and decide whether it must be live before launch (Brief open question 7)
- [x] Pick the short code format (Brief open question 6): 7 random characters from `a–z A–Z 0–9` ✅ 2026-12-25
- [x] Fill the API style guide: draft v0.2 written on 2026-12-22
- [ ] Accept or change the proposals in the [[URL Shortener - API Style Guide|API style guide]] and answer its open questions 2 and 3 before [[URL-105]] (questions 2 and 3 answered on 2026-12-25; the other proposals still wait)
- [ ] Answer open questions 1 and 2 of the [[URL Shortener - Engineering Notes|Engineering Notes]] (branches, remote, CI) before [[URL-104]]
- [ ] Answer the threat model's open questions: Aiven's backup and the Content-Security-Policy are left
- [ ] Turn on two-factor authentication on GitHub, Vercel, Render, Aiven, Upstash, Cloudflare and Google Cloud before deploying
- [ ] Before launch: privacy notice and abuse contact, processors' regions and terms ([[URL Shortener - Data Protection Impact Assessment|DPIA]])
- [ ] Check Vercel's Hobby terms (Brief open question 10)
- [x] Start M1 with [[URL-101]] (in progress since 2026-12-22)
- [ ] Test the form of [[URL-109]] on a phone and a desktop, and read the CI results of both repositories
- [ ] To run the web app: make `.env.local` from `.env.example` in the web repository, with the API's address and the web app's key
- [ ] Say whether one trace across the web app and the API, and JavaScript resources in Aspire, are still wanted ([[URL Shortener - Brief|Brief]], open question 14)
- [ ] Answer the open questions [[URL-109]] left: the Content-Security-Policy (threat model, question 6), the web app and `aspire publish` (Engineering Notes, question 11)
- [x] Review [[URL-106]] and the fixes of the code review, then commit them in both repositories ✅ 2026-12-26
- [ ] Read the CI results of [[URL-106]] and of the fixes in both repositories
- [x] Review [[URL-113]] and the separation of the web app and the backend, then commit them in both repositories ✅ 2026-12-28
- [ ] Read the CI results of [[URL-113]] and of the separation in both repositories
- [x] Review [[URL-117]], then commit it in the web repository ✅ 2026-12-28
- [x] Review [[URL-116]], then commit it in both repositories ✅ 2026-12-28
- [ ] Read the CI results of [[URL-117]], [[URL-116]], [[URL-108]], [[URL-118]], [[URL-119]], [[URL-107]], [[URL-112]] and of the change of [[URL-ADR-011 - The web app reaches Redis only through the API|ADR-011]] in both repositories
- [ ] Create a Google API key for Safe Browsing, keep it in the API's user secrets and try one of Google's test pages ([[URL-116]])
- [x] Before [[URL-108]] and [[URL-112]]: say whether "at once" and "the next redirect" allow the 30 seconds of memory: they do ✅ 2026-12-28
- [x] Review [[URL-108]], then commit it in the API repository ✅ 2026-12-28
- [x] Read the French texts of [[URL-118]], then commit it in the API repository ✅ 2026-12-28
- [x] Before [[URL-119]]: decide how the website's language is chosen: the browser's, or else English ✅ 2026-12-28
- [x] Review [[URL-119]] and read its French texts, accept or change [[URL-ADR-012 - Organise the web app by feature with next-intl and Zustand|ADR-012]], then commit it in the web repository ✅ 2026-12-28
- [ ] Read the website in both languages on a real phone ([[URL-119]])
- [x] Review [[URL-107]], then commit it in both repositories ✅ 2026-12-28
- [ ] Apply the migration `AddClicks` to the development database ([[URL-107]])
- [x] Review [[URL-112]], then commit it in the API repository ✅ 2026-12-29
- [ ] Run the validator after changes: `python3 "Standards/Project Documentation Standard/scripts/validate_project.py" --project "URL Shortener"`
