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

**Code:** `~/RiderProjects/UrlShortner` (git, working branch `develop`; remote `BillyBrown237/UrlShortener-api` on GitHub, private). The web app has its own repository, `~/WebstormProjects/UrlShortener-web` (remote `BillyBrown237/UrlShortener-web`): it holds the Next.js shell since 2026-12-25, with the same branches as the API repository (working branch `develop`), the form of [[URL-109]] and the redirect of [[URL-106]] since 2026-12-26 and the limit per visitor of [[URL-113]] since 2026-12-28 and the Turnstile check of [[URL-117]], and both languages of [[URL-119]] the clicks of [[URL-107]] the report page of [[URL-115]] and the page of the API's errors of [[URL-120]] (last commit `e0dbed3`, pushed). Since 2026-12-29 `main` of both repositories holds the same commits as `develop`, and GitHub builds the images from it. Neither repository needs the other's code: each starts with its own command ([[URL-ADR-010 - Start the web app and the backend separately|ADR-010]]). The solution is `UrlShortener.slnx` and the projects are named `UrlShortener.*`; only the folder keeps the old spelling. The solution skeleton was set up on 2026-12-22 from the Aspire 17.0.2 templates: AppHost, service defaults, API and two test projects. Its README describes the layout and where each story lands.

**Admin dashboard:** planned after version 1 ([[URL-E05]]). Its folder is `~/WebstormProjects/urlshortener-admin`. The project is set up since 2026-12-29 ([[URL-125]]), committed as `6133c7c` and pushed to `main` of `UrlShortener-admin` on GitHub. The check of who is there ([[URL-126]]), the abuse reports ([[URL-127]]) and the API keys ([[URL-128]]) are committed on `develop` as `2d70a8b`, `c352a64` and `5ad1150`, all on GitHub. CI is green and the four stories are Done; the dashboard is not on the server yet ([[URL-132]]).

**Target:** version 1 public by 2027-01-01, on Aniki's VPS at `go.dekoubrown.dev` · **Current milestone:** M1 Learn Aspire locally (in progress: [[URL-101]] to [[URL-104]] done; [[URL-111]] in review, built before [[URL-105]] which depends on it; [[URL-105]] in review since 2026-12-25: pushed, waiting for the CI result; [[URL-109]] in review since 2026-12-26: pushed in both repositories, waiting for the CI results and the test on a phone; [[URL-106]] in review since 2026-12-26: pushed in both repositories with fixes to the earlier stories, waiting for the CI results; [[URL-113]] in review since 2026-12-26: pushed on 2026-12-28 with the separation of the web app and the backend, waiting for the CI results; [[URL-117]] in review since 2026-12-28: built and proven with Cloudflare's test keys, pushed, waiting for the CI result; since 2026-12-28 the web app talks to the API only and Redis is the API's own, a change to [[URL-106]] and [[URL-113]] that is pushed in both repositories and waits for the CI results, [[URL-ADR-011 - The web app reaches Redis only through the API|ADR-011]]; [[URL-116]] in review since 2026-12-28: built and proven with a stand-in for Google, pushed in both repositories, waiting for the CI results and a try with a real Google key; [[URL-108]] in review since 2026-12-28: built in the API repository, pushed, waiting for the CI result; [[URL-118]] in review since 2026-12-28: the API's errors in English and French, built in the API repository, pushed, waiting for the CI result; [[URL-119]] in review since 2026-12-28: the website in English and French, pushed in the web repository, waiting for the CI result and a reading on a real phone; [[URL-107]] in review since 2026-12-28: clicks and statistics, pushed in both repositories, waiting for the CI results; [[URL-112]] in review since 2026-12-28: changing a link's destination, built in the API repository, pushed on 2026-12-29, waiting for the CI result; [[URL-115]] in review since 2026-12-29: reporting an abusive link, pushed in both repositories, waiting for the CI results; [[URL-120]] in review since 2026-12-29: each API error explained on the website, pushed in both repositories, waiting for the CI results; [[URL-121]] in review since 2026-12-29: the reference of the API on the website, pushed in both repositories, waiting for the CI results) · **Next step:** the deployment, in this order: [[URL-122]], [[URL-110]] (in progress since 2026-12-29: the code is pushed, the server is not ready), [[URL-123]], [[URL-114]] (in progress since 2026-12-29: the image, the deployment and the country lookup are ready, not committed, waiting for Aniki's review) · **Next decisions:** accept or change ADR-002 and ADR-007; daily hours until 2027-01-01 ([[URL Shortener - Brief#Open questions|Brief open question 1]]).

## How to read this project

Start with the [[URL Shortener - Brief|Brief]] (why, scope, requirements FR/NFR, open questions), then the [[URL Shortener - Decision Log|decisions]], then the [[URL Shortener - Backlog|backlog]]. Each story has a *Tasks* section that breaks its work into steps. Terms are defined once in the [[URL Shortener - Glossary|Glossary]]. Before writing code, read the [[URL Shortener - Engineering Notes|Engineering Notes]] (critical path, stack, rules of the code), the [[URL Shortener - API Style Guide|API style guide]] (conventions, errors, endpoints) and the [[URL Shortener - Test Strategy|test strategy]].

```mermaid
flowchart LR
  V[Visitor] -->|"form, /shortcode"| NG
  K["API clients with a key<br/>e.g. QR Platform"] --> NG
  subgraph VPS["VPS"]
    NG["Nginx"] --> WEB["Next.js web app<br/>go.dekoubrown.dev"]
    NG --> API["ASP.NET Core API<br/>go-api.dekoubrown.dev"]
    WEB -->|"create, look up, clicks"| API
    API --> PG[("PostgreSQL")]
    API --> R[("Redis")]
  end
```

Locally, the Aspire AppHost runs the API, PostgreSQL and Redis (the last two as containers) with the dashboard. The web app runs on its own with `npm run dev`.

## Milestones

| Milestone | Outcome | Epics |
| --- | --- | --- |
| M1 Learn Aspire locally | `aspire run` starts the API, PostgreSQL and Redis, and the web app starts on its own; links are created from the form and the API, redirected, counted, changed and disabled; tests run against the AppHost | [[URL-E01\|E01 Aspire foundation]] · [[URL-E02\|E02 Short links]] |
| M2 First deployment | Version 1 public on Aniki's VPS, deployed by GitHub Actions and backed up outside the server ([[URL-ADR-013 - Host version 1 on one VPS\|ADR-013]]) | [[URL-E03\|E03 First deployment]] · [[URL-E04\|E04 API documentation and French]] (the launch does not wait for it) |
| M3 Admin dashboard | After version 1: Aniki settles abuse reports, blocks links and manages API keys from a private page, and gets a push when a link is reported | [[URL-E05\|E05 Admin dashboard]] |
| Later | Staging on the same VPS ([[URL-124]]); QR Platform uses the API ([[URL-ADR-007 - QR Platform uses the URL Shortener API and keeps a link mapping table\|ADR-007]]); raise the tier if it becomes a real product | — |

## Document index

| Area | Document | Status |
| --- | --- | --- |
| Strategy | [[URL Shortener - Free Database Hosting Research\|Free Database Hosting Research]] (19 hosts checked; no longer needed since the VPS) | Superseded v0.3 |
| Product | [[URL Shortener - Brief\|Brief]] (FR-001 to FR-017, NFR-001 to NFR-016; FR-006 retired) | Draft v0.20 |
| Product | [[URL Shortener - Glossary\|Glossary]] | Draft |
| Decisions | [[URL Shortener - Decision Log\|Decision log]] (17 ADRs) | 10 accepted, 2 proposed, 1 rejected, 4 superseded |
| | [[URL-ADR-001 - Orchestrate the solution with Aspire\|ADR-001]] Aspire · [[URL-ADR-006 - Click records store coarse, non-identifying fields only\|ADR-006]] click records · [[URL-ADR-009 - Redirect short links with 302 Found\|ADR-009]] redirect with `302` · [[URL-ADR-010 - Start the web app and the backend separately\|ADR-010]] web app and backend apart · [[URL-ADR-011 - The web app reaches Redis only through the API\|ADR-011]] Redis only through the API · [[URL-ADR-012 - Organise the web app by feature with next-intl and Zustand\|ADR-012]] structure, languages and state of the web app · [[URL-ADR-015 - Run the admin dashboard as its own app on the VPS\|ADR-015]] where the dashboard runs · [[URL-ADR-016 - Alert Aniki about abuse reports with ntfy\|ADR-016]] alerts about reports · [[URL-ADR-013 - Host version 1 on one VPS\|ADR-013]] one VPS, no Cloudflare in front · [[URL-ADR-017 - Put the admin dashboard on a private network with Tailscale\|ADR-017]] private network of the admin dashboard · [[URL-ADR-018 - Look up the country in the web app with DB-IP Lite\|ADR-018]] the country of a visit | Accepted |
| | [[URL-ADR-002 - ASP.NET Core minimal API with PostgreSQL and Redis\|ADR-002]] API, PostgreSQL, Redis · [[URL-ADR-007 - QR Platform uses the URL Shortener API and keeps a link mapping table\|ADR-007]] QR Platform integration | Proposed |
| | [[URL-ADR-003 - Deploy version 1 to Docker Compose with aspire deploy\|ADR-003]] Docker Compose on a VPS | Rejected; ADR-013 keeps Docker Compose, without `aspire deploy` |
| | [[URL-ADR-004 - Host version 1 for free on Vercel, Render, Neon and Upstash\|ADR-004]] free hosting with Neon | Superseded by ADR-008 |
| | [[URL-ADR-008 - Host version 1 for free on Vercel, Render, Aiven and Upstash\|ADR-008]] free hosting with Aiven · [[URL-ADR-005 - Next.js web app on Vercel\|ADR-005]] Next.js on Vercel | Superseded by ADR-013 |
| | [[URL-ADR-014 - Protect the admin dashboard with Cloudflare Access\|ADR-014]] admin dashboard behind Cloudflare Access | Superseded by ADR-017 |
| Reliability | [[URL Shortener - SLOs and Error Budgets\|SLOs and Error Budgets]] | Draft (template) |
| Security | [[URL Shortener - Threat Model\|Threat Model]] (27 threats, 5 accepted risks) | Draft v0.23 |
| Security | [[URL Shortener - Data Protection Impact Assessment\|Data Protection Impact Assessment]] | Draft v0.16 |
| Operations | [[URL Shortener - Incident Response\|Incident Response]] | Draft (template) |
| Operations | [[URL Shortener - Postmortem Template\|Postmortem Template]] | Draft (template) |
| Engineering | [[URL Shortener - Engineering Notes\|Engineering Notes]] (critical path, stack and versions, additions and exceptions, repositories; 13 open questions, 7 of them answered) | Draft v0.44 |
| Engineering | [[URL Shortener - API Style Guide\|API Style Guide]] (conventions, error catalog, endpoints; proposals marked; 9 open questions, 8 of them answered) | Draft v0.21 |
| Engineering | [[URL Shortener - Test Strategy\|Test Strategy]] (4 critical properties, levels, gates; 5 open questions, 4 of them answered) | Draft v0.39 |
| Delivery | [[URL Shortener - Backlog\|Backlog]] (5 epics, 32 stories, 114 points; Must 49) | Draft |
| Launch | [[URL Shortener - Production Readiness Review\|Production Readiness Review]] | Draft (template) |

## Stack

Aspire 17 AppHost in C# on .NET 11 · ASP.NET Core minimal API · Next.js web app · PostgreSQL (EF Core) · Redis. Hosted on one VPS with Ubuntu 24.04: Docker Compose, Nginx with certificates from Let's Encrypt, GitHub Actions to deploy. See [[URL Shortener - Decision Log|the decision log]].

## Tasks

- [ ] Decide the hours per day until 2027-01-01 and check that the Must stories left (14 points) fit 📅 2026-12-22
- [x] Accept or change [[URL-ADR-013 - Host version 1 on one VPS|ADR-013]] (the VPS, without Cloudflare) and [[URL-ADR-017 - Put the admin dashboard on a private network with Tailscale|ADR-017]] (the dashboard's private network): both accepted ✅ 2026-12-29
- [ ] Accept or change ADR-002 and ADR-007 (ADR-006 was accepted on 2026-12-28)
- [x] Choose the database host: Aiven, chosen on 2026-12-22 ([[URL Shortener - Free Database Hosting Research|research]], [[URL-ADR-008 - Host version 1 for free on Vercel, Render, Aiven and Upstash|ADR-008]])
- [x] Buy the domain: `dekoubrown.dev`, with short links on `go.dekoubrown.dev` ✅ 2026-12-29
- [x] Say where the domain's DNS is managed and whether a site or a mailbox already uses it (Brief open question 7): at Namecheap, where it stays; no mailbox yet ✅ 2026-12-29
- [x] Write down the VPS's provider, region, processor type, memory, disk and price (Brief open question 15) ✅ 2026-12-29
- [x] Pick the short code format (Brief open question 6): 7 random characters from `a–z A–Z 0–9` ✅ 2026-12-25
- [x] Fill the API style guide: draft v0.2 written on 2026-12-22
- [ ] Accept or change the proposals in the [[URL Shortener - API Style Guide|API style guide]] and answer its open questions 2 and 3 before [[URL-105]] (questions 2 and 3 answered on 2026-12-25; the other proposals still wait)
- [ ] Answer open questions 1 and 2 of the [[URL Shortener - Engineering Notes|Engineering Notes]] (branches, remote, CI) before [[URL-104]]
- [ ] Answer the threat model's last open question: the Content-Security-Policy
- [ ] Turn on two-factor authentication on GitHub, the VPS provider, the domain's registrar, Cloudflare (for Turnstile only) and Google Cloud before deploying
- [ ] Before launch: privacy notice and abuse contact, Contabo's data processing agreement (in its customer portal), processors' regions and terms ([[URL Shortener - Data Protection Impact Assessment|DPIA]])
- [x] Start M1 with [[URL-101]] (in progress since 2026-12-22)
- [ ] Test the form of [[URL-109]] on a phone and a desktop, and read the CI results of both repositories
- [ ] To run the web app: make `.env.local` from `.env.example` in the web repository, with the API's address and the web app's key
- [ ] Say whether one trace across the web app and the API, and JavaScript resources in Aspire, are still wanted ([[URL Shortener - Brief|Brief]], open question 14)
- [ ] Answer the open questions [[URL-109]] left: the Content-Security-Policy (threat model, question 6)
- [x] Review [[URL-106]] and the fixes of the code review, then commit them in both repositories ✅ 2026-12-26
- [ ] Read the CI results of [[URL-106]] and of the fixes in both repositories
- [x] Review [[URL-113]] and the separation of the web app and the backend, then commit them in both repositories ✅ 2026-12-28
- [ ] Read the CI results of [[URL-113]] and of the separation in both repositories
- [x] Review [[URL-117]], then commit it in the web repository ✅ 2026-12-28
- [x] Review [[URL-116]], then commit it in both repositories ✅ 2026-12-28
- [ ] Read the CI results of [[URL-117]], [[URL-116]], [[URL-108]], [[URL-118]], [[URL-119]], [[URL-107]], [[URL-112]], [[URL-115]], [[URL-120]], [[URL-121]] and of the change of [[URL-ADR-011 - The web app reaches Redis only through the API|ADR-011]] in both repositories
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
- [x] Review [[URL-115]] and read its French texts, then commit it in both repositories ✅ 2026-12-29
- [ ] Apply the migration `AddAbuseReports` to the development database ([[URL-115]])
- [x] Review [[URL-120]] and read its French texts, then commit it in both repositories ✅ 2026-12-29
- [x] Review [[URL-121]] and read its French texts, then commit it in both repositories ✅ 2026-12-29
- [x] Review the code of [[URL-110]] and the choices listed in its notes, then commit it in the API repository ✅ 2026-12-29
- [x] Review the image, the deployment and the country lookup of [[URL-114]] and the stricter token check of [[URL-117]], and read the new French texts, then commit them in the web repository ✅ 2026-12-29
- [ ] Copy the four changed Nginx files to the server ([[URL-114]], *Build*)
- [x] Choose the location database and the limits in front of the site: left to Claude, [[URL-ADR-018 - Look up the country in the web app with DB-IP Lite|ADR-018]] and [[URL-114]] ✅ 2026-12-29
- [x] Before launch: say how Aniki learns that a report arrived ([[URL-115]]): a push on the phone with ntfy ([[URL-131]]). Until that is built, the list must be looked at ✅ 2026-12-29
- [x] Review the plan of the admin dashboard ([[URL-E05]], [[URL-125]] to [[URL-132]]): approved, with [[URL-ADR-014 - Protect the admin dashboard with Cloudflare Access|ADR-014]], [[URL-ADR-015 - Run the admin dashboard as its own app on the VPS|ADR-015]] and [[URL-ADR-016 - Alert Aniki about abuse reports with ntfy|ADR-016]] accepted. ADR-014 was replaced the same day by [[URL-ADR-017 - Put the admin dashboard on a private network with Tailscale|ADR-017]] ✅ 2026-12-29
- [x] Create the private repository `UrlShortener-admin` on GitHub, empty, for the admin dashboard ([[URL-125]]) ✅ 2026-12-29
- [ ] Run the validator after changes: `python3 "Standards/Project Documentation Standard/scripts/validate_project.py" --project "URL Shortener"`
