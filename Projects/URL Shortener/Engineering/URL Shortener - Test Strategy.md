---
type: standard
project: "[[URL Shortener]]"
status: draft
version: "0.39"
owner: Aniki
created: 2026-12-22
updated: 2026-12-29
tags: [url-shortener, standard]
---
# URL Shortener - Test Strategy

| | |
| --- | --- |
| **Status** | Draft. Rows marked *proposed* are proposals for Aniki to accept or change |
| **Owner** | Aniki |
| **Related** | [[Engineering Standards]] · [[URL Shortener - Engineering Notes\|Engineering Notes]] · [[URL Shortener - API Style Guide\|API Style Guide]] · [[URL Shortener - Brief\|Brief]] · [[URL Shortener - Production Readiness Review\|Production Readiness Review]] |

The standard asks for this note from tier M. It was added to this tier S project on 2026-12-22 with the [[URL Shortener - Engineering Notes|Engineering Notes]].

**State on 2026-12-22:** the two test projects exist and hold only the templates' samples: one empty unit test, and one integration test that is commented out. There is no CI.

**State on 2026-12-25:** the integration project has its first four tests, which start the AppHost with real PostgreSQL and Redis containers. A CI workflow runs them on every push; its first run, on `develop`, was green ([[URL-104]]). The unit project still holds the template's empty test.

**State on 2026-12-25, after [[URL-111]] (in review; pushed, and Aniki reads the CI result):** 22 unit tests replace the template's empty one: the shape and the hash of a key, the rules for issuing one. 13 integration tests, 9 of them for API keys. The fixture issues one admin key per run, straight in the database, and tests issue the others through the API.

**State on 2026-12-25, after [[URL-105]] (in review; pushed, and Aniki reads the CI result):** 73 unit tests, 51 of them new: one case per refused destination, the accepted ones, the shape of a short code, the idempotency key's rules, `Result<T>`, and the creation rules with a store kept in memory (a taken code gets another, creation gives up after 5 codes, a repeated request, a reused key, two requests at the same moment). 31 integration tests, 18 of them new: one per scenario of the story, plus the kinds of key that may create a link, a body that is not JSON, the same request sent six times at once. Scenario 4 runs the creation code on the real table with a generator that first gives a code already taken. The fixture now gives the API its address for short links and issues a key of any kind straight in the database. Breaking three rules on purpose (the own-domain rule, the retry on a taken code, the refusal of a reused key) made tests fail each time.

**State on 2026-12-25, the web app's shell (committed and pushed; Aniki reads the CI result):** its repository has lint, a format check and a type check as commands, and a CI workflow that runs them with the build on every push. It has no test tool and no test yet (open questions 1 and 2).

**State on 2026-12-26, after [[URL-109]] (in review; pushed in both repositories, and Aniki reads the CI results):** the web repository has 58 tests with Vitest, Testing Library and jsdom, run by `npm run test` and by its CI workflow: the form's states (empty, working, waking up, short link, each refusal, copy), what the server action does with the form's data and with each answer of the API, the call to the API (headers, the second attempt with the same idempotency key, nothing sensitive in a log), the settings and the security headers. Breaking four rules on purpose made tests fail each time. The API repository's 73 unit tests and 31 integration tests are unchanged; the fixture now starts the AppHost without the web app. No automated test crosses the web app and the API (open question 5).

**State on 2026-12-26, after [[URL-106]] (in review; pushed in both repositories, and Aniki reads the CI results):** each repository tests its half of the redirect. The web repository has 164 tests: the order memory, Redis, API; the 30 seconds; Redis failing; what the visitor gets in each case; which addresses reach the redirect. The API repository has 104 unit tests and 39 integration tests: the lookup, what is and is not in Redis, who may call it, and links created and found with Redis stopped. Breaking the rules on purpose, 17 times in the web app and 8 times in the API, made tests fail each time. The whole path was proven by hand under the AppHost, and the web app's production build with a real Redis and a stand-in for the API.

**State on 2026-12-26, after the review of the code (pushed with [[URL-106]]):** 173 tests in the web repository, 117 unit tests and 39 integration tests in the API repository. The 22 new ones cover the faults the review found, listed in the notes of [[URL-105]], [[URL-106]], [[URL-109]] and [[URL-111]]. Each fails without its fix.

**State on 2026-12-26, after [[URL-113]] (in review; pushed on 2026-12-28, and Aniki reads the CI results):** 209 tests in the web repository. The 36 new ones cover the limit per visitor: the count, who counts as one visitor, Redis failing, and that no address reaches a log or a trace. The API repository's tests are unchanged.

**State on 2026-12-28, after the web app and the backend were separated ([[URL-ADR-010 - Start the web app and the backend separately|ADR-010]]; pushed in both repositories, and Aniki reads the CI results):** 218 tests in the web repository; the 9 new ones cover running without Redis under `npm run dev`, and that nothing else may. In the API repository 117 unit tests and 40 integration tests; the new one checks that the API answers plain HTTP in development, and it fails without that change.

**State on 2026-12-28, after [[URL-117]] (in review; pushed, and Aniki reads the CI result):** 282 tests in the web repository. The 64 new ones cover the check against robots: Cloudflare's answers on the server, the widget and its script in the browser, the form in each case, and that nothing reaches the API without a confirmed token. The automated tests use a stand-in for Cloudflare; its real test keys were used by hand. The API repository's tests are unchanged.

**State on 2026-12-28, after Redis became the API's own ([[URL-ADR-011 - The web app reaches Redis only through the API|ADR-011]]; in review; pushed in both repositories, and Aniki reads the CI results):** in the API repository 137 unit tests and 51 integration tests. The new ones cover the lookup reading Redis first, entries it must not trust, the limit per visitor with a real Redis, and the lookups' own rate limit. The web repository has 248 tests: those of its Redis client and of its counter left with that code. Breaking the rules on purpose, 7 times in the API and 8 times in the web app, made tests fail each time.

**State on 2026-12-28, after [[URL-116]] (in review; pushed in both repositories, and Aniki reads the CI results):** in the API repository 256 unit tests and 56 integration tests. The new ones cover how an address is spelled before it is hashed, with the examples of Google's documentation, what each answer of Google means, how long it is kept, an outage, the list of shorteners, and that nothing is stored after a refusal. The web repository has 258 tests; the 10 new ones cover the reasons on the form. Breaking the rules on purpose, 17 times in the API and 5 times in the web app, made tests fail each time.

**State on 2026-12-28, after [[URL-108]] (in review; pushed, and Aniki reads the CI result):** in the API repository 266 unit tests and 66 integration tests. The new ones cover who may stop which link, a lookup that ends after the link was disabled, a short code that stays taken, a repeated creation, and Redis stopped during the call. Breaking the rules on purpose, 13 times, made tests fail each time. The web repository's tests are unchanged.

**State on 2026-12-28, after [[URL-118]] (in review; pushed, and Aniki reads the CI result):** in the API repository 289 unit tests and 75 integration tests. The new ones cover the choice of the language, errors from every part of the API in French, refused fields explained in words, and that both files hold a text for every error code and nothing else. Breaking the rules on purpose, 15 times, made tests fail each time. The web repository's tests are unchanged.

**State on 2026-12-28, after [[URL-119]] (in review; pushed, and Aniki reads the CI result):** 328 tests in the web repository, 258 before. The new ones cover the language a visitor gets and the cookie, the form in French, that both languages hold the same texts, the language on every call to the API, and the state of the form apart from React. Breaking the rules on purpose, 19 times, made tests fail 18 times; the last one now has a test. The API repository's tests are unchanged.

**State on 2026-12-28, after [[URL-107]] (in review; pushed in both repositories, and Aniki reads the CI results):** in the API repository 350 unit tests and 93 integration tests. The new ones cover what a click may hold, how clicks add up, days in UTC, bots, another key's link, links of the form, the clicks' own limit, the deletion after 12 months, and that neither the rows nor the log hold who clicked. The web repository has 383 tests; the 55 new ones cover what is derived from a visitor's request, what is left behind, and that a click is sent once, after the redirect. Breaking the rules on purpose, 19 times in the API and 17 times in the web app, made tests fail each time.

**State on 2026-12-28, after [[URL-112]] (in review; pushed on 2026-12-29, and Aniki reads the CI result):** in the API repository 367 unit tests and 114 integration tests. The new ones cover who may change which link, the refused destinations, a link that is stopped or stops during the change, a lookup that ends after the change, a repeated creation, and Redis stopped during the call. Breaking the rules on purpose, 17 times, made tests fail each time. The web repository's tests are unchanged.

**State on 2026-12-29, after [[URL-115]] (in review; pushed in both repositories, and Aniki reads the CI results):** in the API repository 392 unit tests and 123 integration tests. The new ones cover what a report may hold, that nothing about its sender is stored or logged, which links can be reported, who may read and dismiss, the reports' own limit, and the paged list. The web repository has 460 tests; the 77 new ones cover the report page in both languages, which short links are ours, each answer of the API, and the links every page has. Breaking the rules on purpose, 11 times in the API and 12 times in the web app, made tests fail each time.

**State on 2026-12-29, after [[URL-120]] (in review; pushed in both repositories, and Aniki reads the CI results):** in the API repository 397 unit tests and 123 integration tests. Every integration test that reads an error now also checks that its `type` leads to the entry of its code. Four more checks open the website's page of errors, in both languages: every code is there and no other, and every reason a key holder can get. They are skipped without the address of a website, in CI too until the site is online. The web repository has 504 tests; the 44 new ones cover the page of errors in both languages. Breaking the rules on purpose, 4 times in the API and 9 times in the web app, made tests fail each time.

**State on 2026-12-29, after [[URL-121]] (in review; pushed in both repositories, and Aniki reads the CI results):** in the API repository 401 unit tests and 126 integration tests. The new ones compare the running API with the committed description of its public endpoints, and check that no admin or website endpoint is in it. One more check opens the website, 5 in all: its copy of the description is the one of this version. The web repository has 553 tests; the 49 new ones cover the reference in both languages, and ask for a text for each name in the description. Planting mistakes on purpose, 6 in the API repository and 13 in the web repository, made tests fail each time.

**State on 2026-12-29, after the code of [[URL-110]] (in progress; pushed, and Aniki reads the CI results):** in the API repository 405 unit tests and 127 integration tests. The new ones cover the health address outside development, and the API being healthy while Redis is stopped. The search for secrets has six tests of its own rules.

**State on 2026-12-29, after the image and the country of [[URL-114]] (in progress; not committed yet):** in the web repository 583 tests. The new ones cover a page older than the server, the country lookup and its monthly change, and a country that a visitor makes up. They build a tiny location database and never call DB-IP. Nginx's limits have no automatic test: they were tried by hand with a flood. The search for secrets has five tests of its own rules there.

## 1. What we optimize for

Four properties must never break. Each has its own tests (§3), and those tests are never skipped.

1. **A short link keeps redirecting to its destination, and its short code is never given to another link** (FR-002, NFR-004, NFR-005).
2. **A key never reads or changes another key's links** (FR-004, FR-005, FR-009; threat T8).
3. **No IP address, full user agent or full referrer URL is stored, logged or traced** (NFR-007, NFR-008).
4. **A refused destination never gets a link** (FR-003, NFR-010).

Two more goals shape the suite: one person must be able to keep it fast, and testing against the AppHost is one of the things Aniki set out to learn ([[URL Shortener - Brief|Brief]] §5).

## 2. Test levels

| Level | Tools | Covers |
| --- | --- | --- |
| Unit | xUnit 2.9.3 with its own `Assert`, in `tests/UrlShortener.Api.Tests`. No containers, so they run in seconds | Destination rules (FR-003), short code generation and the retry after a collision (NFR-004), key hashing (FR-007), grouping of statistics (FR-004) |
| Integration | xUnit with `Aspire.Hosting.Testing` 17.0.2, in `tests/UrlShortener.AppHost.Tests`. Each run starts the whole AppHost with real PostgreSQL and Redis containers, so it needs a container runtime | The acceptance scenarios of every API endpoint, and the four critical properties (NFR-003, [[URL-104]]) |
| Web app | Vitest 5 with Testing Library and jsdom, in the web repository, next to the code they test (Aniki, 2026-12-25) | Form states ([[URL-109]]), the redirect with a stand-in for the API ([[URL-106]]), deriving the click fields of ADR-006 ([[URL-107]]), the Turnstile check ([[URL-117]]), the hash that stands for a visitor ([[URL-113]]), the languages ([[URL-119]]), the report page ([[URL-115]]), the explanation of each API error ([[URL-120]]), the reference of the API ([[URL-121]]) |
| End to end | None automated yet. The web app and the backend live and start apart ([[URL-ADR-010 - Start the web app and the backend separately\|ADR-010]]), so no automated test crosses the web app and the API. The whole path is proven by hand, with both running (Aniki, 2026-12-26). A manual test of the form on a phone and a desktop (FR-001). No browser tool for now (Aniki, 2026-12-25) | Shorten a URL on the form, open the short link, land on the destination |
| Load | None in version 1: no requirement sets a throughput or speed target. One check by hand: a short link opened while the API is stopped redirects or shows the "try again" page, and redirects once the API is back (NFR-005, [[URL-114]] scenario 2) | — |
| Security | NuGet's advisory check, which already runs in every build; a secret scan of the repository (NFR-006; tool not chosen, open question 3); Google's Safe Browsing test URLs (NFR-010); abuse cases from the [[URL Shortener - Threat Model\|threat model]] written as integration tests | Calls with no key or an unknown key (T4), another key's link (T8), `javascript:` and own-domain destinations (T13) |
| Accessibility | The ESLint accessibility rules of [[Engineering Standards]] §3.2; a manual keyboard pass | The form, the not-found page and the report page |

## 3. Critical-property suites

| Property | Suite | Runs |
| --- | --- | --- |
| A short link keeps redirecting, and its code is never reused | Web app tests and the API's integration tests, each for its half: redirect of a link in Redis, redirect after a miss, redirect with Redis stopped, unknown and disabled codes return not-found ([[URL-106]] scenarios 1 to 4, [[URL-108]] scenario 1), and a changed link goes to its new destination ([[URL-112]] scenario 1). A collision gets a new code, the database refuses a duplicate, and a disabled link's code is never issued again ([[URL-105]] scenario 4, [[URL-102]] scenario 2, [[URL-108]] scenario 2) | Every push once CI exists; locally before any change on the critical path |
| A key never reads or changes another key's links | Integration: for every endpoint that takes a link, a second key gets `404` ([[URL-107]] scenario 3, [[URL-108]] scenario 3, [[URL-111]] scenario 3, [[URL-112]] scenario 3). No key, an unknown key and a revoked key get `401` ([[URL-111]] scenario 2) | Every push |
| No IP address, full user agent or full referrer URL is kept | Integration: after clicks sent with a known IP address and user agent, search the click rows, the Redis keys and the logs for them ([[URL-107]] scenario 4). Unit: the API removes the caller's address and user agent from its spans, and the web app every query string ([[URL-106]]). The web app sends the API a hash and never the address, the API refuses an address, and neither the address nor the hash is in a log ([[URL-113]]). An abuse report holds nothing about its sender ([[URL-115]] scenario 1). Manual: look at one redirect's trace in the dashboard ([[URL-106]] scenario 5); search the database, Redis, the logs and the traces after form submissions ([[URL-113]] scenario 3), because no automated test crosses the two repositories | Every push; the trace review before launch |
| A refused destination never gets a link | Unit: one case per bad destination of [[URL-105]] scenario 2. Integration: a Safe Browsing test URL, a destination on another shortener, and the check being unreachable are all refused, and nothing is stored ([[URL-116]] scenarios 1, 3 and 4), with a stand-in for Google. The same three cases for a changed destination ([[URL-112]]) | Every push |

## 4. Quality gates

| Gate | Checks |
| --- | --- |
| Every push, to any branch (CI since [[URL-104]]) | Build with warnings as errors; unit tests; integration tests against the AppHost; `aspire publish` for Docker Compose (NFR-009); the search for secrets in every commit, then the API's image is built and searched too ([[URL-110]]); from [[URL-109]], the web app's lint, type check and tests, in the web app's own repository |
| After deploy | The API's health endpoint answers and the migrations ran ([[URL-110]] scenario 1); a link created with a key can be read back ([[URL-110]] scenario 2); a URL shortened on the public form redirects ([[URL-114]] scenario 1) |
| Before launch | The [[URL Shortener - Production Readiness Review\|Production Readiness Review]]; the fresh-clone test of each repository alone (NFR-001); a short link opened while the API is stopped ([[URL-114]] scenario 2); the limits in front answer `429` ([[URL-114]] scenario 3); the server's ports tried from outside ([[URL-122]] scenario 1); a backup restored ([[URL-123]] scenario 2); a broken version rolled back ([[URL-110]] scenario 4); two-factor authentication on every account (NFR-012) |

## 5. Test data and environments

- Locally and in CI, tests run against the AppHost with PostgreSQL and Redis as containers. A test creates the keys and links it needs and does not rely on data left by an earlier run.
- No production data and no real key is ever used in a test.
- The form uses Turnstile's test keys locally ([[URL-117]] scenario 3). The automated tests use a stand-in and never call Cloudflare.
- Safe Browsing refusals are tested with one of Google's published test URLs ([[URL-116]] scenario 1) and a stand-in for Google: a small web server that the integration tests start. They need no Google key and never use a developer's own.
- Integration tests never use the database of `aspire run`: they start the AppHost with `KeepData=false`, so PostgreSQL is not persistent and has no data volume, and they apply the migrations to that empty database themselves ([[URL Shortener - Engineering Notes|Engineering Notes]] §3).
- CI needs a container runtime. The CI service is GitHub Actions on a Linux runner, which has Docker ([[URL-104]]).
- On 2026-12-25 Aniki named a pre-production branch, `staging`. Its environment comes with [[URL-124]], on the VPS Aniki has since 2026-12-29. Until it exists, the after-deploy checks run against production.

## 6. Coverage and flakiness

- No coverage target in version 1. Both test projects already reference `coverlet.collector` (from the templates), so `dotnet test --collect:"XPlat Code Coverage"` produces a report when one is wanted.
- Put a rule in a unit test when it can be tested without a container; the integration tests are slower because every run starts containers.
- *Proposed*, as in [[QR Platform - Test Strategy|QR Platform's test strategy]]: a flaky test is fixed or removed within 2 days.

## Open questions

| # | Question | Owner | Needed by |
| --- | --- | --- | --- |
| 1 | Which test tool for the web app's TypeScript? ADR-005 already counts "two test setups" as a cost. QR Platform uses Vitest. **Answered 2026-12-25:** Vitest, with Testing Library | Aniki | Done |
| 2 | Browser end-to-end tests: none, with the manual test FR-001 names, or a tool such as Playwright, which QR Platform uses? **Answered 2026-12-25:** none for now: component tests for the form's states, and the manual test on a phone and a desktop | Aniki | Done |
| 3 | Which tool scans the repository for secrets (NFR-006, [[URL-110]] scenario 3)? **Answered 2026-12-29, and built in [[URL-110]]:** [Betterleaks](https://github.com/betterleaks/betterleaks) 2.0.3 (MIT), run without a network. Gitleaks (MIT) comes from the same author, who says that it only gets security patches now; Trivy (Apache-2.0) was not tried; TruffleHog's licence, AGPL-3.0, is not one of the [[Engineering Standards]]. Read on GitHub on 2026-12-29 | Aniki | [[URL-110]] |
| 4 | Safe Browsing in automated tests: call Google's real service with its test URLs, which needs a key and network access in CI, or use a fake behind the interface [[URL-116]] asks for? **Answered 2026-12-28:** a stand-in, as for Turnstile, so CI needs no key. The real service is tried by hand | Aniki | Done |
| 5 | The redirect route is in the web app ([[URL-106]]), and the integration tests start the AppHost without the web app ([[URL-109]]). Where do the redirect scenarios of §3 run automatically: in the web repository with Vitest and stand-ins for Redis and the API, in a run that has both repositories, or by hand until then? **Answered 2026-12-26:** each repository tests its half, the web app with a stand-in for the API and the API with real PostgreSQL and Redis; the whole path is proven by hand under the AppHost | Aniki | Done |

## Change log

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-22 | First version, from the standard's template: four critical properties, test levels with the tools already in the repository, suites mapped to story scenarios, quality gates, 4 open questions |
| 0.2 | 2026-12-25 | State after [[URL-104]]'s local half: first integration tests, how they keep their own empty database, CI workflow written for GitHub Actions and not yet run |
| 0.3 | 2026-12-25 | §5: the `staging` pre-production branch Aniki named; what it deploys to is open |
| 0.4 | 2026-12-25 | Aniki's answers: pre-production comes with the VPS (§5); the web app gets its own repository, which leaves the end-to-end level and the web app's checks to settle (§2, §4) |
| 0.5 | 2026-12-25 | CI exists: GitHub Actions on every push, first run green on `develop` (state, §4, §5) |
| 0.6 | 2026-12-25 | State after [[URL-111]]: first real unit tests, the API key integration tests, the fixture's admin key |
| 0.7 | 2026-12-25 | State of the web app's shell: lint, format check, type check and build in its own CI workflow; no test tool yet |
| 0.8 | 2026-12-25 | [[URL-111]] and the web app's shell are pushed: CI runs them for the first time |
| 0.9 | 2026-12-25 | State after [[URL-105]]: the unit and integration tests for creating links, what the fixture gained |
| 0.10 | 2026-12-25 | [[URL-105]] is pushed: CI runs its tests for the first time |
| 0.11 | 2026-12-26 | State after [[URL-109]]: the web app's tests with Vitest (§2). Open questions 1 and 2 answered. Open question 5 added: where the redirect scenarios run now that the integration tests start no web app |
| 0.12 | 2026-12-26 | [[URL-109]] is pushed: CI runs the web app's tests for the first time |
| 0.13 | 2026-12-26 | State after [[URL-106]]: the redirect's tests in both repositories (§2, §3). Open question 5 answered |
| 0.14 | 2026-12-26 | State after the review of the code: 22 more tests; query strings in the privacy suite (§3) |
| 0.15 | 2026-12-26 | [[URL-106]] and the fixes of the review are pushed: CI runs their tests for the first time |
| 0.16 | 2026-12-26 | State after [[URL-113]]: the tests of the limit per visitor; how its privacy scenario is proven (§3) |
| 0.17 | 2026-12-28 | State after the web app and the backend were separated ([[URL-ADR-010 - Start the web app and the backend separately\|ADR-010]]); the end-to-end level and the fresh-clone test follow (§2, §4) |
| 0.18 | 2026-12-28 | [[URL-113]] and the separation are pushed: CI runs their tests for the first time |
| 0.19 | 2026-12-28 | State after [[URL-117]]: the tests of the check against robots; what uses Turnstile's test keys (§5) |
| 0.20 | 2026-12-28 | State after [[URL-ADR-011 - The web app reaches Redis only through the API\|ADR-011]]: what the web app's tests stand in for, and the check of a sleeping API (§2 to §4) |
| 0.21 | 2026-12-28 | [[URL-117]] and the change of [[URL-ADR-011 - The web app reaches Redis only through the API\|ADR-011]] are pushed: CI runs their tests for the first time |
| 0.22 | 2026-12-28 | State after [[URL-116]]: the tests of the safety check (§3) and the stand-in for Google (§5). Open question 4 answered |
| 0.23 | 2026-12-28 | [[URL-116]] is pushed: CI runs its tests for the first time |
| 0.24 | 2026-12-28 | State after [[URL-108]] |
| 0.25 | 2026-12-28 | State after [[URL-118]] |
| 0.26 | 2026-12-28 | State after [[URL-119]] |
| 0.27 | 2026-12-28 | [[URL-119]] is pushed: CI runs its tests for the first time |
| 0.28 | 2026-12-28 | State after [[URL-107]] |
| 0.29 | 2026-12-28 | [[URL-107]] is pushed: CI runs its tests for the first time |
| 0.30 | 2026-12-28 | State after [[URL-112]] |
| 0.31 | 2026-12-29 | [[URL-112]] is pushed: CI runs its tests for the first time |
| 0.32 | 2026-12-29 | Version 1 moves to Aniki's VPS ([[URL-ADR-013 - Host version 1 on one VPS\|ADR-013]]): the checks before launch now cover the server's ports, a restore and a rollback (§3 to §5) |
| 0.33 | 2026-12-29 | State after [[URL-115]] |
| 0.34 | 2026-12-29 | [[URL-115]] is pushed: CI runs its tests for the first time |
| 0.35 | 2026-12-29 | State after [[URL-120]], and the checks that open the website |
| 0.36 | 2026-12-29 | [[URL-120]] is pushed: CI runs its tests for the first time |
| 0.37 | 2026-12-29 | State after [[URL-121]], and the checks that keep the reference the same as the API |
| 0.38 | 2026-12-29 | State after the code of [[URL-110]]; the search for secrets and the image are gates (§4). Open question 3: a proposal, built |
| 0.39 | 2026-12-29 | State after the image and the country of [[URL-114]] |
