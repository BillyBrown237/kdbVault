---
type: standard
project: "[[URL Shortener]]"
status: draft
version: "0.22"
owner: Aniki
created: 2026-12-22
updated: 2026-12-28
tags: [url-shortener, standard]
---
# URL Shortener - Engineering Notes

| | |
| --- | --- |
| **Status** | Draft. Rows marked *proposed* are proposals for Aniki to accept or change |
| **Owner** | Aniki |
| **Inherits** | [[Engineering Standards]] (vault-wide); this note lists only additions and exceptions |
| **Related** | [[URL Shortener - Brief\|Brief]] · [[URL Shortener - Decision Log\|Decisions]] · [[URL Shortener - API Style Guide\|API Style Guide]] · [[URL Shortener - Test Strategy\|Test Strategy]] |

The standard asks for this note from tier M. It was added to this tier S project on 2026-12-22, when the code was set up, so the rules of the code have one place. The tier stays S.

## 1. Critical path

**The redirect.** A visitor opens `https://<domain>/<shortcode>` and lands on the destination (FR-002). A link that stops working is the failure users notice most ([[URL-ADR-002 - ASP.NET Core minimal API with PostgreSQL and Redis|ADR-002]]; threat model asset A7).

```mermaid
flowchart LR
  V[Visitor] --> RR["Redirect<br/>web app, 30 s of memory"]
  RR --> L["Lookup<br/>API"]
  L -->|"1. read"| R[("Redis")]
  L -->|"2. on a miss, or Redis down"| PG[("PostgreSQL")]
  L -.->|fill| R
```

Code on the critical path:
- the web app's redirect, in its proxy (`src/proxy.ts`, `src/features/redirect`) ([[URL-106]]);
- the API's lookup of a short code, in Redis and then in PostgreSQL ([[URL-106]]);
- every write that changes what a short code resolves to: create, change destination, disable, and their Redis updates ([[URL-105]], [[URL-108]], [[URL-112]]);
- short code generation, because a code is never reused (NFR-004).

A change there needs:
- the redirect suite of the [[URL Shortener - Test Strategy|test strategy]] passing, including the run with Redis stopped (NFR-005);
- a day between writing and merging when the change is risky, as the [[Engineering Standards#5. Definition of Done|Definition of Done]] asks of solo work;
- a rollback that is a redeploy of the previous version. How that is done on Render and Vercel is written down in [[URL-110]] and [[URL-114]].

## 2. Stack and versions

Versions are what the repository holds on 2026-12-22.

| Layer | Choice | ADR |
| --- | --- | --- |
| Runtime and SDK | .NET 11. `global.json` pins the SDK to `11.0.100` with `rollForward: latestFeature` | Aniki's choice, 2026-12-21 ([[URL Shortener - Brief\|Brief]] §4) |
| Orchestration: local runs, tests, publish | Aspire 17.0.2 (`Aspire.Hosting.AppHost`, `Aspire.Hosting.Dotnet`, `Aspire.Hosting.Testing`) | [[URL-ADR-001 - Orchestrate the solution with Aspire\|ADR-001]] |
| Service defaults | The Aspire template project: OpenTelemetry 1.18.0 packages, `Microsoft.Extensions.Http.Resilience` and `Microsoft.Extensions.ServiceDiscovery` 10.10.0 | [[URL-ADR-001 - Orchestrate the solution with Aspire\|ADR-001]] |
| API | ASP.NET Core minimal API, with `Microsoft.AspNetCore.OpenApi` 11.0.1 | [[URL-ADR-002 - ASP.NET Core minimal API with PostgreSQL and Redis\|ADR-002]] (proposed) |
| Database | PostgreSQL through EF Core: `Aspire.Hosting.PostgreSQL` in the AppHost, `Aspire.Npgsql.EntityFrameworkCore.PostgreSQL` in the API. Not added yet ([[URL-102]]) | [[URL-ADR-002 - ASP.NET Core minimal API with PostgreSQL and Redis\|ADR-002]] (proposed) |
| Cache | Redis: `Aspire.Hosting.Redis` in the AppHost, `Aspire.StackExchange.Redis` in the API. Not added yet ([[URL-103]]) | [[URL-ADR-002 - ASP.NET Core minimal API with PostgreSQL and Redis\|ADR-002]] (proposed) |
| Web app | Next.js 16.5.3 with TypeScript 5, React 19 and Tailwind CSS 4, with npm on Node.js 22. Created on 2026-12-25 as an empty shell (commit `0c0d7d8`). The version was the latest stable of that day, and Aniki accepted it at his review. Added with [[URL-109]]: `server-only`, OpenTelemetry (`@opentelemetry/api` 1.10 and `@opentelemetry/sdk-node` 0.303) and, for tests, Vitest 5 with Testing Library and jsdom 31. Added with [[URL-106]]: the two OpenTelemetry trace exporters (gRPC and HTTP, 0.303), which `sdk-node` already brought in. The Redis client added then was removed on 2026-12-28 ([[URL-ADR-011 - The web app reaches Redis only through the API\|ADR-011]]) | [[URL-ADR-005 - Next.js web app on Vercel\|ADR-005]] |
| Tests | xUnit 2.9.3 on VSTest; see the [[URL Shortener - Test Strategy\|test strategy]] | — |
| Hosting | Vercel (web app), Render (API as a container image), Aiven (PostgreSQL), Upstash (Redis) | [[URL-ADR-008 - Host version 1 for free on Vercel, Render, Aiven and Upstash\|ADR-008]] (proposed) |

## 3. Additions and exceptions to the vault standards

**Additions**

| Topic | Rule | Reason |
| --- | --- | --- |
| Solution layout | One API project with one folder per feature (`Features/Links`, `Clicks`, `ApiKeys`, `AbuseReports`), plus `Data` for EF Core and `Common` for shared pieces. No layered projects. A feature may use `Data` and `Common`, never another feature's folder; what two features share moves to `Common` | Learning comes first, so a clearer solution beats a clever one ([[URL Shortener - Brief\|Brief]] §4); few moving parts |
| References | The AppHost points at the other projects, and only its test project references it. The API references the service defaults. The service defaults reference none of our projects. The web app talks to the API over HTTP and to nothing else of the backend: never to PostgreSQL, never to Redis | Keeps the API deployable alone, as ADR-008 needs. A limit of the current host does not shape the architecture (Aniki, 2026-12-28; [[URL-ADR-011 - The web app reaches Redis only through the API\|ADR-011]]) |
| No AppHost in production | The API and the web app read every connection and key from configuration. No code assumes that Aspire is running | On the free hosts nothing runs under Aspire (ADR-008) |
| Aspire version | Every Aspire package is pinned to the same version. Read a release's breaking changes before upgrading | ADR-001, consequences |
| Aspire 17 shapes | Follow the Aspire 17 templates, not older tutorials. The differences found so far are in [[URL-101]]'s notes | The AppHost project format and the way projects are added changed |
| Build rules | The build enforces nullable reference types, warnings as errors, the analyzers, file-scoped namespaces and explicit access modifiers (`Directory.Build.props`, `.editorconfig`). No tool checks the rest of [[Engineering Standards]] §3.1, so review checks it: `#region` order, `sealed`, `Result<T>`, `CancellationToken`, named constants | A rule nothing checks is forgotten first |
| Expected failures | `Result<T>` and `ResultError` are in `Common` since [[URL-105]]. A rule that can refuse (a destination, an idempotency key, creating a link) returns a result, and the endpoint turns a failure into problem details. Exceptions stay for what should never happen | [[Engineering Standards]] §3.1 |
| The calling key | The identity of the calling key (its id and kind) and the names of the authorization policies are in `Common`, because every feature needs them | A feature never uses another feature's folder ([[URL-105]]) |
| Settings | Each feature binds its settings to a typed options class that is checked when the API starts. `Links__PublicBaseUrl` is required: the public address short links start with, which is the web app's address. `appsettings.Development.json` sets it to `http://localhost:3000`; everywhere else it must be supplied, or the API does not start (open question 10). `SafeBrowsing__ApiKey` is required in the same way outside development ([[URL-116]]) | [[Engineering Standards]] §3.1; FR-003 needs the address for the short URL and for the own-domain rule ([[URL-105]]) |
| Secrets | No connection string, password or key in code or in committed configuration. Locally the API's come from the AppHost and the web app's from `.env.local`, which git ignores; in production from each host's secret settings | NFR-006; [[URL-102]] scenario 1 |
| Logs and traces | Beyond the standard's rule: no IP address, no full user agent, no full referrer URL and no API key in a log or a trace | NFR-007, NFR-008 |
| Commits | Conventional Commits with the story key, such as `feat(links): create a short link (URL-105)` | [[Engineering Standards]] §2 |
| Migrations | Written and applied from the command line with `dotnet ef`. Neither the AppHost nor the API applies them. The integration tests apply them to their own empty database | Aniki's decision of 2026-12-25 ([[URL-102]]'s notes); the tests' case is in [[URL-104]]'s notes |
| Command line tool | `tools/UrlShortener.Keys` issues, lists and revokes API keys straight in the database, with the same connection setting as `dotnet ef`. It references the API project; nothing references it | The first admin key cannot come from an endpoint that needs an admin key, and a lost one must be revocable ([[URL-111]]) |
| Integration tests | They start the AppHost with `KeepData=false`: no persistent container, no data volume, their own database password. The fixture refuses to start when a resource would outlive the run | A persistent container keeps the name it has under `aspire run`, so a test that starts one replaces it. It happened once on 2026-12-25, with no data lost ([[URL-104]]'s notes) |
| Web app | [[Engineering Standards]] §3.2 applies from the first commit of the web app: `strict` and `noUncheckedIndexedAccess`, ESLint with accessibility rules, Prettier, external input validated at the boundary | Cheaper to set when the app is created ([[URL-109]]) than later |
| Web app and backend apart | The AppHost starts the API, PostgreSQL and Redis, and knows nothing of the web app. The web app starts from its own repository with `npm run dev` and is given the address of an API and a key. Neither repository needs the code of the other | Aniki's decision of 2026-12-28 ([[URL-ADR-010 - Start the web app and the backend separately\|ADR-010]]). It replaces the folder setting of [[URL-109]] |
| Local address of the backend | The API is on `http://localhost:5285` at every run. In development it answers plain HTTP; everywhere else it redirects to HTTPS | The web app's settings are written once, and Node.js does not trust the .NET development certificate |
| Web app settings | Six settings, read on the server only and checked when the server starts: `SHORTENER_API_URL`, `SHORTENER_API_KEY`, the two keys of Turnstile and whether its box always shows (`SHORTENER_TURNSTILE_SITE_KEY`, `SHORTENER_TURNSTILE_SECRET_KEY`, `SHORTENER_TURNSTILE_VISIBLE`; [[URL-117]]) and `SHORTENER_VISITOR_SALT` ([[URL-113]]). None starts with `NEXT_PUBLIC_`, and the files that read them are marked `server-only`. With one missing or unusable, the log names the setting, and the server answers every request with `500` (`npm run dev` stops instead). The page gives the browser the site key, which is public, and the visibility of the box. Production refuses Cloudflare's test keys. Only `npm run dev` does without the salt: the form then has no limit per visitor | The web app's key must never reach a browser ([[URL-109]] scenario 4) |
| Calling the API from the web app | One attempt waits 25 seconds. A failed attempt (no answer, or `502`, `503`, `504`) is made once more; creating a link then sends the same `Idempotency-Key`. No log line holds a destination or the key | The API sleeps on its free host ([[URL-109]] scenario 3); a repeated attempt must not create a second link |
| Telemetry from the web app | Started only when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. Nothing sets it locally since the web app starts on its own ([[URL Shortener - Brief\|Brief]], open question 14). Traces only, and the trace is passed on to the API. No automatic instrumentation of Node.js | The one for HTTP records the visitor's IP address and user agent, which NFR-007 forbids |
| Cache rules | The API reads Redis first. A link enters Redis when it is created, and again when a lookup finds it after a miss. Entries have no expiry. The web app's own memory keeps a link, or an unknown code, for 30 seconds, so a link that was disabled or changed can keep its old behaviour that long on a web app instance that remembers it. An answer that says "nobody could tell" is never remembered. What an entry holds is in the [[URL Shortener - API Style Guide\|API style guide]], §1.3 | Aniki's decisions of 2026-12-26 ([[URL-106]]) and 2026-12-28 ([[URL-ADR-011 - The web app reaches Redis only through the API\|ADR-011]]) |
| Check against robots | Cloudflare Turnstile runs when the form is sent and gives a token. The server action has it confirmed by Cloudflare before anything else happens, with at most two attempts of 2 seconds. Without a confirmation no link is created. The form needs JavaScript since then. No package was added | Aniki's decisions of 2026-12-28 ([[URL-117]]); NFR-011 |
| Limit per visitor | 20 links an hour from the form. The web app makes an HMAC of the visitor's address with a secret salt and sends it in `X-Visitor-Hash`; an IPv6 visitor is counted by network. The API counts in Redis under `limit:<name>:<hash>`, and each counter expires with its window. A submission that cannot be counted goes through. The counter is in `Common`, for the report form of [[URL-115]] too | Aniki's decisions of 2026-12-26 ([[URL-113]]) and 2026-12-28 ([[URL-ADR-011 - The web app reaches Redis only through the API\|ADR-011]]); NFR-008 |
| Limit of the lookups | The web app's lookups have a rate limit of their own, 6,000 a minute (`ApiKeys__RedirectLookupsPerMinute`), apart from the 600 calls a minute of its key. *Proposed:* the value was chosen by Claude | Every redirect is a call to the API since [[URL-ADR-011 - The web app reaches Redis only through the API\|ADR-011]]. A link many people open must not stop the form |
| Safety of a destination | `DestinationGuard` in `Features/Links/Safety` is asked before a new destination is stored: other URL shorteners first, then Google Safe Browsing behind `IDestinationChecker`. When Google gives no answer within 5 seconds no link is created. Answers are kept in memory as long as Google says, a listing for 30 minutes at most. No package was added. *Proposed:* the 5 seconds were chosen by Claude | NFR-010; Aniki's decisions of 2026-12-28 ([[URL-116]]). The 30 minutes come from Google's terms |
| Google key on a developer's machine | It is kept in the API project's user secrets, as `SafeBrowsing:ApiKey`. Without it links are created unchecked and the log warns, in development only | Aniki's decision of 2026-12-28 ([[URL-116]]); a fresh clone must run without a Google account |
| Redis never fails a request | The API treats a Redis failure as an answer: it gives up after 1 second at most, or 2 seconds for the first connection, does not wait at all while Redis is known to be away, and goes on with PostgreSQL | NFR-005 |
| Caller data in the API's traces | ASP.NET Core records the caller's address and user agent on every request's span. A span processor in `Common` removes them before anything is sent. `ServiceDefaults/Extensions.cs` stays as generated | NFR-007; found in [[URL-106]] scenario 5 |
| Query strings in the web app's traces | Next.js writes the address a visitor asked for on its spans, with the query string. The web app makes its own trace exporter, which cuts every query string off just before a span is sent | A query string can hold an email address or a token, and [[Engineering Standards]] §3.1 keeps those out. Found on 2026-12-26, in the review of [[URL-106]] |
| Failures nobody expected | The API answers `500` as problem details with a `code`, in every environment, and the log gets the exception. A background loop ends only when the API stops: an exception that leaves it would stop the whole API | The developer page repeated the caller's API key in its answer. Found on 2026-12-26, in the review of [[URL-106]] |
| Status codes in the web app | A status code the proxy sets on a rewrite to a page is lost in the production build. The proxy sends such an answer itself. Check status codes on the production build, not on `next dev` | Found in [[URL-106]]: a `503` came back as `200` |

**Exceptions**

| Topic              | Rule                                                                                                                                     | Reason                                                                                                                                                                                                                                                                             |
| ------------------ | ---------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Package advisories | NuGet's advisory warnings (`NU1900` to `NU1904`) stay warnings and do not break the build                                                | Aspire 17.0.2 brings YamlDotNet 18.1.0 into the AppHost and its test project, and that package has a known high-severity advisory (GHSA-r5w3-c3gf-w53h). With warnings as errors the solution would not build. The API project is not affected. Check again at each Aspire release |
| Template code      | `ServiceDefaults/Extensions.cs` stays as the Aspire template generated it: namespace `Microsoft.Extensions.Hosting`, no `#region` blocks | It can then be compared with the template when Aspire is upgraded                                                                                                                                                                                                                  |
| Branches | Three branches instead of trunk-based on `main`: `develop` is the working branch, `staging` the pre-production branch and `main` the production branch | Aniki's decision of 2026-12-25. `staging` gets its environment with the VPS (open question 1) |

## 4. Repositories

| Repository | Contains | Publishes |
| --- | --- | --- |
| `UrlShortener`: local folder `~/RiderProjects/UrlShortner`. Remote: `BillyBrown237/UrlShortener-api` on GitHub, private, added on 2026-12-25. Branches: `develop` (working), `staging` (pre-production, not created yet) and `main` (production) | `UrlShortener.slnx` with `UrlShortener.AppHost` at the root, `src/UrlShortener.ServiceDefaults`, `src/UrlShortener.Api`, `tools/UrlShortener.Keys`, `tests/UrlShortener.Api.Tests` and `tests/UrlShortener.AppHost.Tests`. Its README shows the layout and where each story lands | The API's container image for Render ([[URL-110]]) |
| `UrlShortener-web`, the web app's own repository (Aniki, 2026-12-25): local folder `~/WebstormProjects/UrlShortener-web`, remote `BillyBrown237/UrlShortener-web` on GitHub. Since 2026-12-25 it holds the Next.js shell, committed as `0c0d7d8` and pushed. The form of [[URL-109]] is there since 2026-12-26, committed as `06329bc` and pushed, and the redirect of [[URL-106]], committed as `6ab050a` and pushed. The limit of [[URL-113]] is committed as `ffdb6f4` and pushed, the check of [[URL-117]] as `7d72f23`, and the removal of Redis from the web app as `49319e5`. The reasons of [[URL-116]] on the form are committed as `b820445` and pushed. Branches as in the API repository (Aniki, 2026-12-25): `develop` (working), `staging` (pre-production, not created yet) and `main` (production, the default branch on GitHub) | The Next.js app ([[URL-109]]): `src/app` for routes, `src/features` for features, `src/server` for code that runs on the server only, `src/config` for the security headers, `src/messages` for texts. Its README shows the commands and the rules | The web app for Vercel ([[URL-114]]) |

## 5. Working locally

- **Prerequisites** (NFR-001): for the backend, the .NET 11 SDK, the Aspire CLI and a container runtime; for the web app, Node.js. What is still missing on Aniki's Mac is in [[URL-101]]'s notes.
- **Commands,** from the repository root: `dotnet build`, `dotnet test tests/UrlShortener.Api.Tests`, `dotnet test tests/UrlShortener.AppHost.Tests` (needs the container runtime), `aspire run`, and `dotnet run --project tools/UrlShortener.Keys -- issue|list|revoke` for API keys. In the web repository: `npm run dev`, `npm run check` (lint, format check, type check, tests), `npm run test` and `npm run build`.
- **Both on one machine:** `aspire run` in the API repository, then `npm run dev` in the web repository, whose settings are written once in `.env.local` from `.env.example`. The API repository's README, *Connecting the web app*, gives the addresses.
- **First build:** an Aspire 17 AppHost downloads Aspire's own tools into `~/.aspire` the first time it builds (373 MB on 2026-12-22). That step has a 120-second limit. On 2026-12-22 the first build failed with `ASPIRE009` because of it, and building again worked.
- **First run:** starting the AppHost asks macOS to trust the local HTTPS development certificate.

## Open questions

| # | Question | Owner | Needed by |
| --- | --- | --- | --- |
| 1 | Branches: is `develop` the working branch with `main` deployed (an exception to trunk-based), or does work move to `main`? Which branch do Render and Vercel deploy, and which one is protected ([[URL-110]] scenario 4)? **Answered 2026-12-25:** `develop` is the working branch, `staging` the pre-production branch and `main` the production branch. **Answered 2026-12-25:** `staging` will deploy to a pre-production environment, probably on the VPS, once there is money for one. Read as: no pre-production environment before the VPS. Still open: which branches are protected | Aniki | [[URL-110]] |
| 2 | The repository has no remote. The threat model assumes GitHub for source, CI and deploy triggers. Public or private? Which CI service ([[URL-104]] decides)? **Answered 2026-12-25:** GitHub, repository `BillyBrown237/UrlShortener-api`, private. The CI workflow is written for GitHub Actions; Aniki gave the repository after seeing it and named no other service | Aniki | Done |
| 3 | Health endpoint in production. The service defaults map `/health` and `/alive` only in Development (`Extensions.cs`), and Aspire's documentation says: "In non-development environments, the `/health` and `/alive` endpoints are disabled by default." [[URL-110]] scenario 1 needs one on Render, and the threat model wants it to report status only. Aspire recommends "host filtering and/or authorization" before enabling them ([aspire.dev, Health checks](https://aspire.dev/fundamentals/health-checks/), read 2026-12-22). How is it enabled and protected? | Aniki | [[URL-110]] |
| 4 | Connection settings without the AppHost. Aspire's page for the PostgreSQL EF Core integration says the client loads its settings from the `Aspire:Npgsql:EntityFrameworkCore:PostgreSQL` configuration key, and that "The `connectionName` must match the PostgreSQL database resource name from the AppHost". It does not describe a service running without the AppHost ([aspire.dev, Connect to PostgreSQL with EF Core](https://aspire.dev/integrations/databases/efcore/postgres/postgresql-connect/), read 2026-12-22). Which settings does Render need for PostgreSQL and Redis? Find out in [[URL-102]] and [[URL-103]], and record the names in [[URL-110]]. **Answered 2026-12-25:** two settings, `ConnectionStrings__urlshortener` and `ConnectionStrings__cache`. The API was started without the AppHost with only these two and its health check passed for both (notes of [[URL-102]] and [[URL-103]]). Still open: the exact value Aiven and Upstash need in each setting, for example their TLS options | Aniki | [[URL-110]] |
| 5 | Cache rules on the critical path are not written down: when a link is put in Redis (at creation, or on its first miss), whether entries expire, how unknown codes are remembered, and how long the web app's in-memory cache (threat T3, [[URL-106]]'s notes) may serve a link after it was disabled or changed. [[URL-108]] says a disabled link stops "at once", and FR-009 says "the next redirect". **Answered 2026-12-26:** in Redis at creation and again after a miss, with no expiry; the web app's memory keeps a link or an unknown code for 30 seconds (§3). What "at once" and "the next redirect" then mean is settled in [[URL-108]] and [[URL-112]] | Aniki | Done |
| 6 | Accept the proposed exception for template code (§3)? | Aniki | [[URL-101]] |
| 7 | The GitHub repository is named `UrlShortener-api`. The plan so far keeps the web app in the same repository, in `src/web`, because the AppHost starts it and the integration tests run against it ([[URL-109]]). One repository, or a second one for the web app? **Answered 2026-12-25:** the web app gets its own repository. What follows from it is question 8 | Aniki | Done |
| 8 | The web app now lives in another repository. NFR-001, ADR-005 and [[URL-109]] scenario 5 say the AppHost starts it, and the [[URL Shortener - Test Strategy\|test strategy]] tests the redirect path through the AppHost. How does the AppHost reach it? Options seen so far: the AppHost points at the web repository cloned next to this one; the web repository is a git submodule of this one; the AppHost no longer starts the web app, which then runs on its own against the API. Each changes what a fresh clone needs and what this repository's CI can test. **Answered 2026-12-25:** a folder setting. The AppHost reads the web app's folder from a setting set once per machine (`WebApp:Path`); with it `aspire run` starts the web app too, without it everything else ([[URL-109]]). What this leaves open is question 11 here and question 5 of the [[URL Shortener - Test Strategy\|test strategy]]. **Changed 2026-12-28:** it does not. The AppHost no longer starts the web app ([[URL-ADR-010 - Start the web app and the backend separately\|ADR-010]]) | Aniki | Done |
| 9 | Which branches does the web repository use? The API repository has `develop`, `staging` and `main` (question 1). `UrlShortener-web` is on `main` with no commit yet, and Vercel deploys from a branch ([[URL-114]]). **Answered 2026-12-25:** the same as the API repository: `develop` is the working branch, `staging` the pre-production branch and `main` the production branch | Aniki | Done |
| 10 | Who gives the API `Links__PublicBaseUrl` outside development? `aspire publish` succeeds, but the API in the Docker Compose file it writes would stop at startup without the setting (NFR-009), and so would the API on Render. Options: the AppHost passes the web app's address once the web app is one of its resources (question 8), an AppHost parameter, or the host's own settings. **Answered 2026-12-26, for `aspire run`:** when the AppHost starts the web app, it gives the API the web app's address ([[URL-109]]). **Changed 2026-12-28:** under `aspire run` the API uses the development value, `http://localhost:3000`, which is where `npm run dev` serves the web app. Still open: Render, and the Docker Compose files of `aspire publish`, which hold no web app. Since [[URL-116]] the same question covers `SafeBrowsing__ApiKey`, a secret the API does not start without either | Aniki | [[URL-110]] |
| 11 | `aspire publish` writes Docker Compose files without the web app; since 2026-12-28 the AppHost does not know it at all ([[URL-ADR-010 - Start the web app and the backend separately\|ADR-010]]). Should the move to a VPS (NFR-009) carry the web app too, or does the web app stay on Vercel then? If it moves, it is deployed from its own repository. Aspire's publish mode for a Next.js app builds a container image and needs `output: "standalone"` in the web app's configuration (aspire.dev, *Set up JavaScript apps in the AppHost*, read 2026-12-25 with `aspire docs`) | Aniki | The move to a VPS |
| 12 | The Redis client registers a health check of its own, so the API's `/health` depends on Redis, while the API still creates and finds links without Redis (NFR-005). If the host restarts or stops the API on a failed check, a Redis outage takes the redirect's fallback down too. Should the check the host calls leave Redis out? Not looked up: what Render does on a failed check | Aniki | [[URL-110]] |
| 13 | When PostgreSQL is down, the API keeps trying for about a minute before it answers `500` (57 seconds measured on 2026-12-26, with connections refused; more than 110 behind Aspire's local proxy). The web app gives up after 25 seconds and tries once more, so a visitor whose link is in neither the web app's memory nor Redis waits about 50 seconds for the "try again" page. The retries come with Aspire's PostgreSQL integration and also help when the database is only slow to wake. Shorten them, or keep them? | Aniki | [[URL-110]] |

## Change log

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-22 | First version, from the standard's template, written after the solution skeleton was set up: critical path, stack and versions from the repository, additions and exceptions, repository, local work, 6 open questions |
| 0.2 | 2026-12-25 | Open question 4: the two connection setting names are known, checked by running the API without the AppHost ([[URL-102]], [[URL-103]]); the value formats for Aiven and Upstash stay open |
| 0.3 | 2026-12-25 | §3: rules for migrations and for the integration tests' database. §5: the command for the AppHost tests. Open question 2: the CI workflow is written for GitHub Actions, to confirm ([[URL-104]]) |
| 0.4 | 2026-12-25 | Aniki's answers: the repository is `BillyBrown237/UrlShortener-api` on GitHub, with `develop`, `staging` and `main` (§3 exception, §4, open questions 1 and 2). Open question 7 added: one repository or two |
| 0.5 | 2026-12-25 | Aniki's answers: the web app gets its own repository (§4, open question 7), and `staging` gets its environment with the VPS (open question 1). Open question 8 added: how the AppHost reaches a web app in another repository |
| 0.6 | 2026-12-25 | [[URL-111]]: the command line tool for API keys (§3, §4, §5). §4: the web app's repository exists, `UrlShortener-web`, still empty |
| 0.7 | 2026-12-25 | The web app's shell exists, not committed: versions (§2), layout and commands (§4, §5). Open question 9 added: the web repository's branches |
| 0.8 | 2026-12-25 | Aniki's answer to open question 9: the web repository uses the same branches as the API repository (§4) |
| 0.9 | 2026-12-25 | After Aniki's review: the web app's shell is committed and pushed (§2, §4) |
| 0.10 | 2026-12-25 | From [[URL-105]] (§3): `Result<T>` in `Common`, the calling key's identity moved to `Common`, typed settings with `Links__PublicBaseUrl`. Open question 10 added: who supplies that setting outside development |
| 0.11 | 2026-12-26 | From [[URL-109]]: the web app under the AppHost, its settings, its call to the API and its telemetry (§2 to §5). Open question 8 answered, question 10 answered for `aspire run`, question 11 added: the web app and `aspire publish` |
| 0.12 | 2026-12-26 | After Aniki's review: [[URL-109]] is committed and pushed in both repositories (§4) |
| 0.13 | 2026-12-26 | From [[URL-106]]: the redirect in the web app's proxy (§1), the Redis client (§2), and in §3 the cache rules, Redis failures, caller data in traces, status codes in the web app and the third setting. Open question 5 answered. Open question 12 added: the health check and Redis |
| 0.14 | 2026-12-26 | From the review of the code: query strings in the web app's traces and failures nobody expected (§3), what the web app does with an unusable setting (§3), the first connection to Redis (§3), the trace exporters (§2). Open question 13 added: how long the API waits for a database that is down |
| 0.15 | 2026-12-26 | From [[URL-113]] (§3): the limit per visitor and the fourth setting. §4: [[URL-106]] is committed and pushed |
| 0.16 | 2026-12-28 | Aniki's decision: the web app and the backend start separately (§3, §5; [[URL-ADR-010 - Start the web app and the backend separately\|ADR-010]]). Open questions 8, 10 and 11 updated |
| 0.17 | 2026-12-28 | After Aniki's review: [[URL-113]] and the separation are committed and pushed (§4) |
| 0.18 | 2026-12-28 | From [[URL-117]] (§3): the check against robots, and its three settings |
| 0.19 | 2026-12-28 | Aniki's decision: the web app reaches Redis only through the API ([[URL-ADR-011 - The web app reaches Redis only through the API\|ADR-011]]). §1, §2 and in §3 references, the local address, the settings, the cache rules, the limit per visitor, the limit of the lookups, Redis failures |
| 0.20 | 2026-12-28 | After Aniki's review: [[URL-117]] and the change of [[URL-ADR-011 - The web app reaches Redis only through the API\|ADR-011]] are committed and pushed (§4) |
| 0.21 | 2026-12-28 | From [[URL-116]] (§3): the safety of a destination, the Google key on a developer's machine, the new required setting. Open question 10 covers that key too |
| 0.22 | 2026-12-28 | After Aniki's review: [[URL-116]] is committed and pushed in both repositories (§4) |
