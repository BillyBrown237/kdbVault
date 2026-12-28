---
type: adr
project: "[[URL Shortener]]"
adr: "010"
status: accepted
date: 2026-12-28
deciders: [Aniki]
tags: [url-shortener, adr]
---
# ADR-010 · Start the web app and the backend separately

**Status:** accepted · **Date:** 2026-12-28 · **Deciders:** Aniki · [[URL Shortener - Decision Log|Decision log]]

## Context and problem

The web app and the backend have been in two repositories since 2026-12-25. They still started together: with a folder setting, the AppHost started the web app and gave it its addresses, its key and its salt ([[URL-109]]). Those settings came from nowhere else, so in practice someone working on the web app needed the backend's code, .NET, Aspire and a container runtime.

On 2026-12-28 Aniki asked to separate the two: if the client is given to someone else to build, that person should not have to clone the backend.

## Decision drivers

- Someone can build the web app with its own repository only
- Each side starts with its own command
- Aniki can still run both on one machine, with settings written once
- A production web app never runs without a setting by mistake

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| Start them separately: the AppHost knows nothing of the web app | The web app needs only the address of an API and a key. The AppHost is shorter. The same as in production, where nothing runs under Aspire | Two commands instead of one. The web app is not in the Aspire dashboard, and its traces no longer arrive there by themselves |
| Keep the folder setting in the AppHost (as since [[URL-109]]) | One command starts everything; one trace across both | The web app's settings come from the backend's AppHost, so its developer needs the backend |
| Put both in one repository | One clone, one command | The opposite of what is asked: whoever builds the web app gets the backend's code |

## Decision

We choose to **start them separately**, as Aniki decided on 2026-12-28.

- The AppHost starts the API, PostgreSQL and Redis. It has no setting, parameter or package for the web app any more.
- The web app starts with `npm run dev`. It needs two settings, the address of an API and a key of kind `webApp`; `.env.example` in its repository lists them.
- Under `npm run dev` only, Redis and the salt are optional. Without them redirects go through the API and the form has no limit per visitor. Everywhere else a missing setting is still refused.
- For both on one machine, the backend's addresses stay the same between runs: the API on `http://localhost:5285`, Redis on port 16379. In development the API answers plain HTTP and the local Redis has no TLS, because Node.js does not trust the .NET development certificate.

This replaces one point of [[URL-ADR-005 - Next.js web app on Vercel|ADR-005]], "Locally, the AppHost runs the Next.js app as a JavaScript resource with a reference to the API". The rest of ADR-005 stands, and so does [[URL-ADR-001 - Orchestrate the solution with Aspire|ADR-001]] for the backend.

## Consequences

- Good: the web app can be given to someone else with an address and a key. Each developer can have a key of their own, which can be revoked alone.
- Good: both sides run locally as they will run in production: apart, joined by settings.
- Bad: until the API is deployed ([[URL-110]]), someone without the backend has no API to call.
- Bad: one trace no longer covers both sides by itself (NFR-002), and Aniki no longer practises JavaScript resources in Aspire here ([[URL Shortener - Brief|Brief]], open question 14).
- Not changed: in production the web app reads the links the API writes to Redis (NFR-005). The two still share that contract ([[URL Shortener - API Style Guide|API style guide]], §1.3).

## Confirmation

- Tried on 2026-12-28: a copy of the web repository with only an API address and a key created a link and followed it.
- An integration test fails when the API redirects plain HTTP in development.
- Before launch, the fresh-clone test of NFR-001 is done for each repository alone.

## Links

- [[URL-109]] · [[URL-113]] · [[URL Shortener - Brief]] · [[URL Shortener - Engineering Notes|Engineering Notes]]
