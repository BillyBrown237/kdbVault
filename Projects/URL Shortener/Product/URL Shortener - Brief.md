---
type: brief
project: "[[URL Shortener]]"
status: draft
version: "0.20"
owner: Aniki
created: 2026-12-21
updated: 2026-12-29
tags: [url-shortener, brief, aspire, dotnet, nextjs]
---
# URL Shortener - Brief

| | |
| --- | --- |
| **Status** | Draft |
| **Owner** | Aniki |
| **Client / sponsor** | Aniki (personal project); [[QR Platform]] will use its API |
| **Downstream** | [[URL Shortener - Backlog]] · [[URL Shortener - Decision Log\|Decisions]] · [[URL Shortener - Glossary\|Glossary]] · [[URL Shortener - Data Protection Impact Assessment\|DPIA]] |

## 1. Problem and goal

Aniki wants to learn Aspire (see the [[URL Shortener - Glossary|Glossary]]) on a real, small system rather than a tutorial. A URL shortener is small enough to finish and still needs what Aspire orchestrates: an API, a web front end, a database, a cache, telemetry and tests.

**Goal (version 1, target 2027-01-01):** a public URL shortener, its backend built and run locally with Aspire, and hosted on Aniki's VPS. Anyone can shorten a link with a web form. Anyone who wants statistics needs an API key.

**Later:** [[QR Platform]] uses its API for dynamic codes instead of building its own redirects ([[URL-ADR-007 - QR Platform uses the URL Shortener API and keeps a link mapping table|ADR-007]]). QR Platform will run on the same VPS. If the shortener becomes a real product, the tier is raised and the Brief becomes a PRD.

## 2. Scope

**In scope (version 1 = milestones M1 and M2)**
- M1 Learn Aspire locally: the Aspire solution runs the API, PostgreSQL and Redis; the Next.js web app runs on its own ([[URL-ADR-010 - Start the web app and the backend separately|ADR-010]]). Link creation from the form and the API, redirects, click records, API keys and statistics, integration tests ([[URL-E01]], [[URL-E02]]).
- M2 First deployment on Aniki's VPS: the web app at `go.dekoubrown.dev`, the API at `go-api.dekoubrown.dev`, PostgreSQL and Redis, behind Nginx ([[URL-E03]], [[URL-ADR-013 - Host version 1 on one VPS|ADR-013]]).
- A website in English and French, with the documentation of the API ([[URL-E04]]). Its stories are Should: the launch does not wait for them.
- A public API for key holders, following the [[URL Shortener - API Style Guide|API style guide]].

**Out of scope for version 1**
- User accounts and self-service API keys: Aniki issues keys by hand (FR-007)
- Custom aliases, link expiry, bulk creation, QR code images
- Staging, a second copy for trying versions, is wanted but the launch does not wait for it ([[URL-124]])
- Unique-visitor counts (need an identifier per visitor, see [[URL-ADR-006 - Click records store coarse, non-identifying fields only|ADR-006]])
- Billing or paid plans
- An admin dashboard for Aniki. It is wanted, and comes after version 1 ([[URL-E05]]): FR-014 to FR-017, NFR-015 and NFR-016 are its requirements

## 3. Requirements

| ID      | Requirement                                                                                                                                                                                                                                        | Priority | Verified by                                                                 |
| ------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------- | --------------------------------------------------------------------------- |
| FR-001  | A visitor shortens a URL with the web form, with no account or key; the page shows the short link with a copy button                                                                                                                               | Must     | Integration test; manual test on mobile and desktop                         |
| FR-002  | Opening a short link `https://<domain>/<shortcode>` redirects to its destination URL; an unknown or disabled short code returns a not-found page                                                                                                   | Must     | Integration test                                                            |
| FR-003  | Reject a destination URL that is not an absolute `http` or `https` URL, or that points back to the shortener's own domain                                                                                                                          | Must     | Unit tests                                                                  |
| FR-004  | An API client with a key reads, for links created with that key: details (destination, creation time, state) and statistics of the last 12 months (total clicks, clicks per day, and counts by country, device type, browser, operating system and referrer domain)      | Should   | Integration test                                                            |
| FR-005  | Disable a link so it stops redirecting within 30 seconds; its short code stays taken. Aniki can disable any link; a key holder can disable its own                                                                                                                   | Should   | Integration test                                                            |
| FR-007  | Every API call needs an API key. In version 1 Aniki issues keys by hand; keys are shown once and stored only as hashes                                                                                                                             | Must     | Integration test; database review                                           |
| FR-008  | An API client with a key creates links through the API, with an idempotency key so a retried request never creates a second link                                                                                                                   | Must     | Integration test                                                            |
| FR-009  | An API client with a key changes the destination of its own links; redirects use the new one within 30 seconds                                                                                                                                      | Should   | Integration test                                                            |
| FR-010  | Anyone can report a short link as abusive from the site; Aniki lists reports, then blocks the link or dismisses them ([[URL Shortener - Threat Model\|threat model]], T1)                                                                                               | Should   | Integration test                                                            |
| FR-011 | The API explains its errors in English or in French, following the `Accept-Language` header, and in English for any other language. Each refused field is explained in words. The `code` never changes with the language | Should | Integration test; a unit test that both languages hold every text |
| FR-012 | The website documents the API for key holders: a reference of the public endpoints, and an explanation of each error, to which the error itself points | Should | Tests in the web repository; a check that each error is explained |
| FR-013 | The website is in English and in French: the form and its messages, the pages a visitor of a short link can get, and the documentation of the API | Should | Component tests; reading both languages on a phone and a desktop |
| FR-014 | In an admin dashboard, Aniki reads the open abuse reports, then blocks the link or dismisses its reports | Should | Tests in the dashboard's repository; by hand with the real API |
| FR-015 | In the dashboard, Aniki issues, lists and revokes API keys. A new key is shown once | Should | Tests in the dashboard's repository; by hand with the real API |
| FR-016 | In the dashboard, Aniki looks up one link by its short code: its destination, state, dates and the key that made it; and can block it. Nothing lists the links | Should | Integration test in the API; tests in the dashboard's repository |
| FR-017 | A push on Aniki's phone says that a link was reported, and why. It never says which link or where it leads | Should | Integration test; by hand on a phone |
| NFR-001 | On a fresh clone of the API repository, one command (`aspire run`) starts the API, PostgreSQL, Redis and the Aspire dashboard; the only prerequisites are the .NET 11 SDK, the Aspire CLI and a container runtime. On a fresh clone of the web app's repository, one command (`npm run dev`) starts the web app; it needs only Node.js, its packages, and the address of an API with a key | Must     | Fresh-clone test of each repository on Aniki's PC                                              |
| NFR-002 | Every .NET project uses the shared service defaults (OpenTelemetry logs, traces and metrics, health checks, service discovery, resilience), and the web app exports OpenTelemetry too. Locally, one redirect appears as one trace in the dashboard | Must     | Manual check in the dashboard                                               |
| NFR-003 | Integration tests start the whole AppHost and run in CI on every push                                                                                                                                                                              | Should   | CI run                                                                      |
| NFR-004 | A short code is never reused, even after its link is disabled                                                                                                                                                                                      | Must     | Unit test and a unique constraint in the database                           |
| NFR-005 | The API answers a redirect from Redis first, and from PostgreSQL on a miss or when Redis is down. The web app reaches links only through the API. While the API is down or restarting, a visitor waits or gets a "try again" page, never a not-found page | Must | Integration test with Redis stopped; a short link opened while the API is stopped |
| NFR-006 | Version 1 runs on Aniki's VPS, and nothing else it needs costs money. Secrets live only in files on the server that root alone can read and in GitHub's encrypted secrets, never in the repository | Must | Invoices: the VPS only; repository secret scan |
| NFR-007 | A click record holds only the fields in [[URL-ADR-006 - Click records store coarse, non-identifying fields only\|ADR-006]]. No IP address, full user agent or full referrer URL is stored, logged or traced                                        | Must     | Code review; log and trace review                                           |
| NFR-008 | Link creation from the form is rate limited per visitor. The visitor's IP address is used only for the limit: held as a salted hash that expires with the limit window, and never written to the database or logs                                  | Must     | Integration test; database and log review                                   |
| NFR-009 | The Docker Compose file that runs the backend on the VPS comes from the AppHost, with `aspire publish` ([[URL-ADR-013 - Host version 1 on one VPS\|ADR-013]]) | Should | `aspire publish` succeeds in CI, and the deployment uses its result |
| NFR-010 | Every new destination is checked against Google Safe Browsing (v5 hash-prefix lookup) before its link is created or changed; listed destinations and destinations on other URL shorteners are refused; if the check can't run, the creation or the change is refused            | Must     | Integration test with Google's Safe Browsing test URLs                      |
| NFR-011 | The form requires a Cloudflare Turnstile challenge, verified on the server before the API is called                                                                                                                                                | Must     | Integration test                                                            |
| NFR-012 | Every hosting and source account uses two-factor authentication; the web app key and the admin key are separate and rotatable; API calls are rate limited per key                                                                                  | Must     | Account settings review; integration test                                   |
| NFR-013 | PostgreSQL is copied every night, encrypted, to a place outside the VPS. Restoring a copy is tested before launch | Must | Restore test; a failed copy on purpose |
| NFR-014 | From the internet, only Nginx answers, on ports 80 and 443, and SSH, with keys only. PostgreSQL and Redis have no public port. The server installs security updates by itself | Must | Trying the ports from outside; settings review |
| NFR-015 | Only Aniki can open the dashboard: it is on a private network that only Aniki's own devices reach, after a sign-in with a second step, and the dashboard checks who is signed in on each page and each action ([[URL-ADR-017 - Put the admin dashboard on a private network with Tailscale\|ADR-017]]) | Must, for the dashboard | Tests without a name and with another one; trying it from outside |
| NFR-016 | The admin key never reaches a browser, a log or a repository. The dashboard has an admin key of its own, which can be revoked alone | Must, for the dashboard | Search of what the browser receives and of the logs |

FR-006 (a web page, Could) was merged into FR-001 on 2026-12-21 and its ID is retired.

## 4. Constraints and assumptions

- **Deadline / budget:** target date 2027-01-01, 11 days after the first draft. On 2026-12-22 Aniki confirmed that the date does not move. Weekly hours are not known yet (open question 1). The Must stories total 49 points (estimate), of which 14 are left on 2026-12-29: the deployment. Aniki pays for the VPS ($6.99 a month, paid until 2027-03-15, open question 15) and the domain, whose price is not written down.
- **Technology:**
  - Aspire 17.0 (released 2026-11-17) on .NET 11, chosen by Aniki on 2026-12-21. Aspire 17 needs .NET 10 or later ([aspire.dev, What's new in Aspire 17](https://aspire.dev/whats-new/aspire-17/), read 2026-12-21).
  - Web app in Next.js.
  - Hosting per [[URL-ADR-013 - Host version 1 on one VPS|ADR-013]]: a VPS with Ubuntu 24.04, chosen by Aniki on 2026-12-29.
  - Code follows the [[Engineering Standards]]. Aspire is MIT-licensed ([github.com/microsoft/aspire](https://github.com/microsoft/aspire), read 2026-12-21), an allowed licence.
- **Aspire in production:** `aspire publish` writes the backend's Docker Compose file, and GitHub Actions deploys it. `aspire deploy` is not used: Aspire's page describes it for the machine it runs on, not for a remote server ([aspire.dev, Deploy to Docker Compose](https://aspire.dev/deployment/docker-compose/), read 2026-12-29).
- **Assumptions:** built alone by Aniki; learning comes first, so a slower but clearer solution beats a clever one.
- **Related work:** [[QR Platform]] designed short-link redirects in [[QR Platform - DD-002 Redirect Service|DD-002]]. Its rules (never reissue a short ID, keep redirects working when other parts fail) informed NFR-004 and NFR-005.

## 5. Success criteria

- Aniki can explain and use, without a tutorial: the AppHost, resources and references, hosting versus client integrations, service defaults, JavaScript resources, the dashboard, parameters, `aspire run`, testing against the AppHost, and `aspire publish`.
- By 2027-01-01, the Must stories are Done, and a link shortened on the public web form redirects.
- No known phishing or malware destination gets a short link (NFR-010).
- Hosting costs nothing beyond the VPS and the domain.

## Open questions

| # | Question | Owner | Needed by |
| --- | --- | --- | --- |
| 1 | Target date? **Answered 2026-12-21:** 2027-01-01. **Confirmed 2026-12-22:** a review pointed out that 43 Must points in 10 days is tight; Aniki kept the date ("I will do it") and no story was cut. Still open: how many hours a day or week until then? | Aniki | Now |
| 2 | Which .NET version? **Answered 2026-12-21:** .NET 11 | Aniki | Done |
| 3 | Public or private? **Answered 2026-12-21:** public, on free hosting platforms; no server. **Changed 2026-12-29:** public, on Aniki's VPS | Aniki | Done |
| 4 | Who may create links? **Answered 2026-12-21:** anyone, through the form; statistics and other API features need an API key. Should form-created links ever get statistics (for example via a private link shown once)? **Answered 2026-12-28:** no, and their clicks are not stored | Aniki | Done |
| 5 | What does a click record hold? **Answered 2026-12-21:** Aniki asked for what such platforms usually store; researched and proposed in [[URL-ADR-006 - Click records store coarse, non-identifying fields only\|ADR-006]] | Aniki | Accept ADR-006 |
| 6 | Short code format? **Answered 2026-12-21:** `domainname.com/shortcode`. Still open: characters and length. Proposal: 7 random characters from `a–z A–Z 0–9`, which gives 62⁷ ≈ 3.5 trillion codes. **Answered 2026-12-25:** 7 random characters from `a–z A–Z 0–9`, as proposed; a code is case-sensitive ([[URL-105]]) | Aniki | Done |
| 7 | Hosting and domain? **Answered 2026-12-21:** free hosting; a VPS and a domain later if money allows. Until then, short links use the web host's free domain (`<project>.vercel.app/<shortcode>`). **Updated 2026-12-22:** Aniki will buy a domain. Still open: the name, the registrar, the price, and whether it is live before the public launch. **Answered 2026-12-29:** a VPS, and the domain `dekoubrown.dev`, which Aniki owns. Short links are `https://go.dekoubrown.dev/<shortcode>`. **Answered 2026-12-29, the rest:** the DNS is managed at Namecheap and stays there. No mailbox is used on the domain yet (Aniki); its DNS holds Namecheap's email forwarding and Brevo's records, which are left alone. The price of the domain is not written down | Aniki | Done |
| 8 | Relation to QR Platform? **Answered 2026-12-21:** QR Platform will use this API rather than reimplement redirects, and keep a table on its side. Recommendation in [[URL-ADR-007 - QR Platform uses the URL Shortener API and keeps a link mapping table\|ADR-007]] | Aniki | Accept ADR-007 |
| 9 | Front end? **Answered 2026-12-21:** Next.js, hosted on Vercel. **Changed 2026-12-29:** Next.js, on the VPS | Aniki | Done |
| 10 | Do Vercel's terms allow this use on the free Hobby plan, including any commercial use later? Not checked yet; the Hobby plan page doesn't say. **Closed 2026-12-29:** Vercel is not used | Aniki | Done |
| 11 | Short links printed on QR codes can never change domain. Will QR Platform wait for a domain it owns before printing codes that use this service? A domain will be bought (question 7). **Updated 2026-12-29:** the domain is `go.dekoubrown.dev`. Printed codes are tied to it for as long as they exist | Aniki | Before QR Platform prints codes |
| 12 | Which host for PostgreSQL: Neon or Aiven? Aniki asked on 2026-12-22 for a wider look at free database hosts. **Answered 2026-12-22:** Aiven, after the [[URL Shortener - Free Database Hosting Research\|research]] compared 19 hosts. [[URL-ADR-008 - Host version 1 for free on Vercel, Render, Aiven and Upstash\|ADR-008]] replaces ADR-004. **Changed 2026-12-29:** PostgreSQL runs on the VPS ([[URL-ADR-013 - Host version 1 on one VPS\|ADR-013]]) | Aniki | Done |
| 13 | NFR-001 says one `aspire run` on a fresh clone starts the web app too. On 2026-12-25 Aniki decided that the web app gets its own repository, so a clone of the API's repository no longer holds it. Does NFR-001 change, for example to two repositories cloned side by side, or does the AppHost stop starting the web app? See open question 8 of the [[URL Shortener - Engineering Notes\|Engineering Notes]]. **Answered 2026-12-25:** the AppHost keeps starting the web app, from a folder setting set once per machine ([[URL-109]]). A clone of the API repository alone starts everything except the web app; to start the web app too it needs the second repository, that setting and the web app's API key. **Changed 2026-12-28:** Aniki decided that the web app and the backend start separately, each from its own repository ([[URL-ADR-010 - Start the web app and the backend separately\|ADR-010]]). NFR-001 now says so | Aniki | Done |
| 14 | The web app is no longer an Aspire resource ([[URL-ADR-010 - Start the web app and the backend separately\|ADR-010]]). Two things written here assumed it was: NFR-002 wants one redirect to show as one trace in the local dashboard, and §5 wants Aniki to be able to explain JavaScript resources. The web app still sends its traces when it is given an OpenTelemetry endpoint, but nothing gives it one locally, and sending them to the dashboard of a separate `aspire run` was not tried. Keep both, change them, or drop them? | Aniki | End of M1 |
| 15 | Which VPS is it: provider, region, processor type, memory, disk and price? The image must match the processor, the memory decides whether staging and QR Platform fit, and the [[URL Shortener - Data Protection Impact Assessment\|DPIA]] needs the provider and region. **Answered 2026-12-29:** Contabo, region European Union, `x86_64` (images for `amd64`), 4 cores, 7.8 GiB of memory, 145 GiB of disk, Ubuntu 24.04.5. $6.99 a month, paid for one year in advance: it expires on 2027-03-15 and must be renewed before. One server for every project, QR Platform included, until he says otherwise. Contabo's panel names no country; its blog says that its EU servers are in Lauterbourg, France ([Contabo](https://contabo.com/blog/contabo-eu-data-centers-latency-gdpr/), read 2026-12-29), which is not confirmed for this one | Aniki | Done |

## Change log

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-21 | First draft, written with Claude from Aniki's request (URL shortener, Aspire, version 1 as a learning project) |
| 0.2 | 2026-12-21 | Aniki's answers: target 2027-01-01, .NET 11, free hosting, form for anyone and API keys for statistics, `domain/shortcode`, Next.js on Vercel, QR Platform uses the API. FR-001, FR-002, FR-004, FR-005, NFR-001, NFR-002, NFR-005, NFR-006 and NFR-007 changed; FR-007 to FR-009, NFR-008 and NFR-009 added; FR-006 merged into FR-001 |
| 0.3 | 2026-12-21 | From the [[URL Shortener - Threat Model\|threat model]]: FR-010 (report a link), NFR-010 (Safe Browsing check), NFR-011 (Turnstile), NFR-012 (account and key security) |
| 0.4 | 2026-12-22 | Aniki's decisions after the project review: he will buy a domain (open question 7) and the target date stays 2027-01-01 (open question 1). Open question 12 added: database host, from the [[URL Shortener - Free Database Hosting Research\|free database hosting research]]. Change log put in order |
| 0.5 | 2026-12-22 | Aniki chose Aiven instead of Neon for PostgreSQL (open question 12). Scope and hosting now point to [[URL-ADR-008 - Host version 1 for free on Vercel, Render, Aiven and Upstash\|ADR-008]], which supersedes ADR-004 |
| 0.6 | 2026-12-25 | Open question 13 added: Aniki decided that the web app gets its own repository, which NFR-001 as written does not allow for |
| 0.7 | 2026-12-25 | Open question 6 answered: a short code is 7 random characters from `a–z A–Z 0–9` |
| 0.8 | 2026-12-26 | Open question 13 answered in part ([[URL-109]]): the AppHost starts the web app from a folder setting; the wording of NFR-001 is still open |
| 0.9 | 2026-12-28 | Aniki's decision: the web app and the backend start separately ([[URL-ADR-010 - Start the web app and the backend separately\|ADR-010]]). NFR-001, the goal and the scope of M1 changed; open question 13 answered, 14 added |
| 0.10 | 2026-12-28 | Aniki's decision: the web app reaches Redis only through the API ([[URL-ADR-011 - The web app reaches Redis only through the API\|ADR-011]]). NFR-005 changed: it no longer promises that a sleeping API never delays a cached redirect |
| 0.11 | 2026-12-28 | Aniki's decision ([[URL-108]]): a disabled or changed link takes effect within 30 seconds. FR-005 and FR-009 changed |
| 0.12 | 2026-12-28 | Aniki's decisions: errors explained in English and French, the website in both languages, and the API's documentation on the website. FR-011 to FR-013 and [[URL-E04]] added, all Should (priority proposed by Claude) |
| 0.13 | 2026-12-28 | Aniki's decisions ([[URL-107]]): statistics cover the last 12 months (FR-004), and links of the form have none. Open question 4 answered |
| 0.14 | 2026-12-28 | Aniki's decision ([[URL-112]]): a changed destination is checked like a new one. NFR-010 changed |
| 0.15 | 2026-12-29 | Aniki's decisions: version 1 runs on his VPS instead of free hosting, short links are on `go.dekoubrown.dev`, GitHub Actions deploys, and QR Platform will share the server ([[URL-ADR-013 - Host version 1 on one VPS\|ADR-013]]). NFR-005, NFR-006 and NFR-009 changed; NFR-013 (backups) and NFR-014 (closed server) added, proposed by Claude. Open questions 3, 7, 9 to 12 updated, 15 added |
| 0.16 | 2026-12-29 | Aniki's decision ([[URL-115]]): the reports of a harmless link can be dismissed. FR-010 changed |
| 0.17 | 2026-12-29 | Aniki's decision ([[URL-120]]): the errors are explained on one page, in a list, instead of a page each. FR-012 changed |
| 0.18 | 2026-12-29 | Open question 15 answered: the VPS is at Contabo, in Europe, with 4 cores, 7.8 GiB of memory and 145 GiB of disk, and hosts every project (Aniki). Its price added to §4 |
| 0.19 | 2026-12-29 | Aniki's decisions: an admin dashboard after version 1 ([[URL-E05]]), with what the admin key can do today and the look-up of one link, behind Cloudflare Access, in English; a push on the phone when a link is reported. FR-014 to FR-017, NFR-015 and NFR-016 added; their wording and priority are proposed by Claude |
| 0.20 | 2026-12-29 | Aniki's decisions: no Cloudflare in front of the server ([[URL-ADR-013 - Host version 1 on one VPS\|ADR-013]]), and the admin dashboard on a private network ([[URL-ADR-017 - Put the admin dashboard on a private network with Tailscale\|ADR-017]], which replaces ADR-014). Scope, NFR-014 and NFR-015 changed; open question 7 answered |
