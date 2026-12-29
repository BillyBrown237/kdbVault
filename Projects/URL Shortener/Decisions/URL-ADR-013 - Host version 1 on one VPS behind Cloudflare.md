---
type: adr
project: "[[URL Shortener]]"
adr: "013"
status: proposed
date: 2026-12-29
deciders: [Aniki]
tags: [url-shortener, adr]
---
# ADR-013 · Host version 1 on one VPS behind Cloudflare

**Status:** proposed · **Date:** 2026-12-29 · **Deciders:** Aniki · [[URL Shortener - Decision Log|Decision log]]

> **Supersedes [[URL-ADR-008 - Host version 1 for free on Vercel, Render, Aiven and Upstash|ADR-008]] and [[URL-ADR-005 - Next.js web app on Vercel|ADR-005]].** Aniki decided the points under *Decided* on 2026-12-29. The points under *Proposed* are still his to accept.

## Context and problem

Since 2026-12-29 Aniki has a VPS. He dropped free hosting the same day: it "didn't make sense" for him. The server is new, runs Ubuntu 24.04 and hosts nothing yet. He owns the domain `dekoubrown.dev`.

[[QR Platform]] will run on the same server later. Its design already describes one server with Nginx behind Cloudflare ([[QR Platform - DD-006 Infrastructure and Deployment|DD-006]]). This ADR decides where each part of version 1 runs, at which address, and how a new version gets there.

## Decision drivers

- No part sleeps, and no monthly allowance can stop the service
- One place to operate for one person
- Room for QR Platform on the same server, without a redesign
- The web app and the backend stay separate ([[URL-ADR-010 - Start the web app and the backend separately|ADR-010]])
- Aspire still describes the backend, in production too (NFR-009)
- An address that never has to change once links are shared

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| Everything on the VPS, behind Nginx and Cloudflare, deployed by GitHub Actions | Nothing sleeps. One server to look after. The same layout as QR Platform. The tests run before each deployment. Cloudflare's free plan has unmetered DDoS protection and sends the visitor's country | Security updates, backups and monitoring become Aniki's work. One server is a single point of failure. Cloudflare sees every request in clear |
| The same without Cloudflare, with certificates from Let's Encrypt | One provider fewer; nobody else sees the traffic | Floods reach the server directly, and its address is public. The statistics have no country without a location database |
| The web app on Vercel, the rest on the VPS | No change in the web app (ADR-005) | Vercel's limits still cap redirects, and its terms for this use were never checked. Two places to operate |
| Everything on the VPS, deployed with `aspire deploy` from Aniki's Mac ([[URL-ADR-003 - Deploy version 1 to Docker Compose with aspire deploy\|ADR-003]]) | One command; more practice with Aspire | Depends on one computer. Aspire's page describes `docker compose up` where the command runs, not on a remote server ([aspire.dev, Deploy to Docker Compose](https://aspire.dev/deployment/docker-compose/), read 2026-12-29) |
| Free hosting (ADR-008) | Costs nothing | The API sleeps, quotas can stop the service, four accounts. Aniki dropped it |

## Decision

**Decided by Aniki on 2026-12-29:**
- The web app, the API, PostgreSQL and Redis all run on the VPS.
- Short links are `https://go.dekoubrown.dev/<shortcode>`. The root of the domain stays free for something else.
- GitHub Actions deploys: a push to `main` runs the tests, builds the container images and updates the server.
- QR Platform will share the server.
- The API is at `https://go-api.dekoubrown.dev`, for key holders. It is not at `api.dekoubrown.dev`, because Aniki has other APIs to host on the domain.

**Proposed by Claude, for Aniki to accept or change:**
- **Cloudflare's free plan stands in front.** Aniki asked whether it is cheap: the plan costs $0 a month ([cloudflare.com/plans](https://www.cloudflare.com/plans/), read 2026-12-29).
- **Each project carries its own name:** `<project>.dekoubrown.dev` for its site and `<project>-api.dekoubrown.dev` for its API. The shortener follows it. A new API gets a new name, its own Compose project and one more route in Nginx; the others are not touched.
- The names stay one level deep, with a dash and not a second dot. Cloudflare's free certificate covers `go-api.dekoubrown.dev` but not `api.go.dekoubrown.dev`, which needs a paid add-on.
- Three separate Docker Compose projects: Nginx, the backend, the web app. Each is deployed alone. Nginx belongs to the server, not to the shortener, so QR Platform can join it later.
- Only Nginx publishes ports. PostgreSQL and Redis are on a network that only the backend uses.
- The web app calls the API inside the server, not through the internet.
- The backend's Compose file comes from the AppHost, with `aspire publish`.
- Images are kept in GitHub's container registry. A rollback starts the previous image again.

```mermaid
flowchart LR
  V[Visitor] -->|HTTPS| CF["Cloudflare<br/>free plan"]
  K[API client with a key] -->|HTTPS| CF
  GH["GitHub Actions<br/>tests, images"] -.->|"SSH, on a push to main"| VPS
  subgraph VPS["VPS, Ubuntu 24.04"]
    NG["Nginx"]
    WEB["Web app<br/>go.dekoubrown.dev"]
    API["API<br/>go-api.dekoubrown.dev"]
    PG[("PostgreSQL")]
    R[("Redis")]
    NG --> WEB
    NG --> API
    WEB --> API
    API --> PG
    API --> R
  end
  CF --> NG
```

**Carried over from ADR-005, unchanged:** the web app is in Next.js. The form submits to a server-side action, and the web app's API key never reaches a browser. The visitor's address is used only for the form's limit, as a salted hash (NFR-008).

## Consequences

- Good: no sleeping API, no quota, no 30-day or power-off rule. The "try again" page is only for a restart or a failure.
- Good: links have their final address from the first day.
- Good: Cloudflare hides the server's address, and gives the country the click records need ([[URL-ADR-006 - Click records store coarse, non-identifying fields only|ADR-006]]). ADR-006 expected a location database on a VPS; it is not needed. The web app reads Vercel's header today, so that line of code changes ([[URL-114]]).
- Bad: hosting is no longer free. NFR-006 changes.
- Bad: if the server fails, everything stops, and QR Platform with it. Its 99.9% target ([[URL-ADR-007 - QR Platform uses the URL Shortener API and keeps a link mapping table|ADR-007]]) has to be looked at again with one server in mind.
- Bad: backups are now Aniki's work. Without a copy kept outside the server, losing the server loses every link ([[URL-123]]).
- Bad: Cloudflare decrypts the traffic, so it can see visitors' addresses, the destinations typed in the form and the API keys sent by clients. The [[URL Shortener - Data Protection Impact Assessment|DPIA]] names it.
- Bad: a subdomain protects the rest of `dekoubrown.dev` only in part. Some blocklists list a whole domain when one link is abused (threat T2).
- Bad: browsers open a `.dev` address over HTTPS only ([get.dev](https://get.dev/), read 2026-12-29), so nothing works until the certificate does.

Facts read on 2026-12-29:

| Topic | What the official page says |
| --- | --- |
| Ubuntu | 24.04 has standard security updates until May 2029 ([ubuntu.com, release cycle](https://ubuntu.com/about/release-cycle)); Docker supports it ([docs.docker.com](https://docs.docker.com/engine/install/ubuntu/)) |
| Docker and the firewall | A port published by Docker "gets diverted before it goes through the ufw firewall settings" ([docs.docker.com](https://docs.docker.com/engine/network/packet-filtering-firewalls/)) |
| Cloudflare, free plan | "Standard, unmetered DDoS protection" ([DDoS](https://developers.cloudflare.com/ddos-protection/)); 1 rate-limit rule, counted by IP address over 10 seconds, blocking for 10 seconds ([rate limiting](https://developers.cloudflare.com/waf/rate-limiting-rules/)); certificates for the origin server, with no warning before they expire ([origin CA](https://developers.cloudflare.com/ssl/origin-configuration/origin-ca/)) |
| Cloudflare, the certificate | The free one covers the root domain and first-level subdomains only ([Universal SSL limitations](https://developers.cloudflare.com/ssl/edge-certificates/universal-ssl/limitations/)); deeper names need Advanced Certificate Manager, a "Paid add-on" ([plans](https://developers.cloudflare.com/ssl/edge-certificates/advanced-certificate-manager/)) |
| Cloudflare, the country | The header `CF-IPCountry` holds a two-letter code, `XX` when unknown and `T1` for Tor ([HTTP headers](https://developers.cloudflare.com/fundamentals/reference/http-headers/)) |
| GitHub | The container registry "is currently free" ([Packages](https://docs.github.com/en/billing/concepts/product-billing/github-packages)). A free account includes $12 of Actions a month, at $0.006 a minute on Linux: about 2,000 minutes for all private repositories ([Actions](https://docs.github.com/en/billing/concepts/product-billing/github-actions)) |

## Confirmation

- [[URL-122]], [[URL-110]], [[URL-123]] and [[URL-114]] are Done.
- From outside, the server answers only SSH; the two names answer through Cloudflare (NFR-014).
- A backup is restored into an empty database and a known link is in it (NFR-013).
- Revisit when QR Platform moves in, or when one server is no longer enough.

## Links

- Supersedes [[URL-ADR-008 - Host version 1 for free on Vercel, Render, Aiven and Upstash|ADR-008]] and [[URL-ADR-005 - Next.js web app on Vercel|ADR-005]]
- [[QR Platform - DD-006 Infrastructure and Deployment|QR Platform DD-006]] (the layout followed here) · [[URL Shortener - Threat Model|Threat model]] · [[URL Shortener - Brief]]
