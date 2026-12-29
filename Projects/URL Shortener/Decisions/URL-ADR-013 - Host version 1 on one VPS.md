---
type: adr
project: "[[URL Shortener]]"
adr: "013"
status: accepted
date: 2026-12-29
deciders: [Aniki]
tags: [url-shortener, adr]
---
# ADR-013 · Host version 1 on one VPS

**Status:** accepted · **Date:** 2026-12-29 · **Deciders:** Aniki · [[URL Shortener - Decision Log|Decision log]]

> **Supersedes [[URL-ADR-008 - Host version 1 for free on Vercel, Render, Aiven and Upstash|ADR-008]] and [[URL-ADR-005 - Next.js web app on Vercel|ADR-005]].** Aniki decided the points under *Decided* on 2026-12-29, and accepted those under *Proposed* the same day.
>
> **Changed on 2026-12-29, before it was accepted:** the first version put Cloudflare's free plan in front of the server. Aniki decided against it the same day, and this record was rewritten and renamed. The other way is kept in [[VPS - Cloudflare Alternative]].

## Context and problem

Since 2026-12-29 Aniki has a VPS. He dropped free hosting the same day: it "didn't make sense" for him. The server is new, runs Ubuntu 24.04 and hosts nothing yet. He owns the domain `dekoubrown.dev`.

[[QR Platform]] will run on the same server later. Its design describes one server with Nginx, behind Cloudflare ([[QR Platform - DD-006 Infrastructure and Deployment|DD-006]]). This ADR decides where each part of version 1 runs, at which address, and how a new version gets there.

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
| Everything on the VPS, behind Nginx, with certificates from Let's Encrypt, deployed by GitHub Actions | Nothing sleeps. One server to look after. The tests run before each deployment. The domain and its email records stay as they are. No company between the visitors and the server sees the traffic | Security updates, backups and monitoring become Aniki's work. One server is a single point of failure. A flood of ordinary requests reaches the server, and its address is public. The country of a visitor needs a location database |
| The same behind Cloudflare's free plan | Unmetered DDoS protection. It sends the visitor's country. The layout QR Platform plans | Cloudflare sees every request in clear. The domain's DNS has to move, and Namecheap's email forwarding stops with it. One more company that can take every site down |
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
- No Cloudflare in front of the server. The domain's DNS stays at Namecheap.

**Proposed by Claude, accepted by Aniki on 2026-12-29:**
- **Nginx gets the certificates from Let's Encrypt** and renews them by itself, with its own ACME module. Port 80 stays open for this, and sends everyone else to HTTPS.
- **Floods are held back in two places:** Contabo's DDoS protection, which is included, and a limit per address in Nginx.
- **Contabo's firewall,** also included, lets in ports 22, 80 and 443 only. It filters before the server, so a port that a container opens by mistake stays closed.
- **The country comes from a file on the server,** a location database that the web app reads. The address is looked up in memory and never leaves the request, as [[URL-ADR-006 - Click records store coarse, non-identifying fields only|ADR-006]] asks. Which database: [[URL-114]]. Proposal: DB-IP Lite.
- **Each project carries its own name:** `<project>.dekoubrown.dev` for its site and `<project>-api.dekoubrown.dev` for its API. The shortener follows it. A new API gets a new name, its own Compose project and one more route in Nginx; the others are not touched.
- The names stay one level deep, with a dash and not a second dot. One rule for every project, and Cloudflare's free certificate, which covers one level only, stays possible later.
- Three separate Docker Compose projects: Nginx, the backend, the web app. Each is deployed alone. Nginx belongs to the server, not to the shortener, so QR Platform can join it later.
- Only Nginx publishes ports. PostgreSQL and Redis are on a network that only the backend uses.
- The web app calls the API inside the server, not through the internet.
- The backend's Compose file comes from the AppHost, with `aspire publish`.
- Images are kept in GitHub's container registry. A rollback starts the previous image again.

```mermaid
flowchart LR
  V[Visitor] -->|HTTPS| FW["Contabo's firewall<br/>and DDoS protection"]
  K[API client with a key] -->|HTTPS| FW
  GH["GitHub Actions<br/>tests, images"] -.->|"SSH, on a push to main"| VPS
  subgraph VPS["VPS, Ubuntu 24.04"]
    NG["Nginx<br/>certificates, limit per address"]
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
  FW --> NG
```

**Carried over from ADR-005, unchanged:** the web app is in Next.js. The form submits to a server-side action, and the web app's API key never reaches a browser. The visitor's address is used only for the form's limit, as a salted hash (NFR-008).

## Consequences

- Good: no sleeping API, no quota, no 30-day or power-off rule. The "try again" page is only for a restart or a failure.
- Good: links have their final address from the first day.
- Good: no company between the visitors and the server decrypts the traffic: one processor fewer in the [[URL Shortener - Data Protection Impact Assessment|DPIA]].
- Good: nothing moves at Namecheap, so the domain's email records keep working.
- Bad: hosting is no longer free. NFR-006 changes.
- Bad: if the server fails, everything stops, and QR Platform with it. Its 99.9% target ([[URL-ADR-007 - QR Platform uses the URL Shortener API and keeps a link mapping table|ADR-007]]) has to be looked at again with one server in mind.
- Bad: backups are now Aniki's work. Without a copy kept outside the server, losing the server loses every link ([[URL-123]]).
- Bad: a flood of requests that look normal reaches Nginx. Contabo says nothing about this kind, and promises nothing for the others.
- Bad: the server's address is public, in the DNS. Closed ports, keys and updates are what protects it.
- Bad: the web app reads Vercel's header for the country today. It has to look the address up instead, in a file that must be kept fresh ([[URL-114]]). ADR-006 expected this for a VPS.
- Bad: Cloudflare Access is no longer possible for the admin dashboard, which moves to a private network ([[URL-ADR-017 - Put the admin dashboard on a private network with Tailscale|ADR-017]]). Turnstile, the check on the form, works without the rest of Cloudflare and stays (NFR-011).
- Bad: a subdomain protects the rest of `dekoubrown.dev` only in part. Some blocklists list a whole domain when one link is abused (threat T2).
- Bad: browsers open a `.dev` address over HTTPS only ([get.dev](https://get.dev/), read 2026-12-29), so nothing works until the certificate does. Nobody warns when a renewal fails: the dates are looked at every month.

Facts read on 2026-12-29:

| Topic | What the official page says |
| --- | --- |
| Ubuntu | 24.04 has standard security updates until May 2029 ([ubuntu.com, release cycle](https://ubuntu.com/about/release-cycle)); Docker supports it ([docs.docker.com](https://docs.docker.com/engine/install/ubuntu/)) |
| Docker and the firewall | A port published by Docker "gets diverted before it goes through the ufw firewall settings" ([docs.docker.com](https://docs.docker.com/engine/network/packet-filtering-firewalls/)) |
| Let's Encrypt | 50 certificates a week for one domain; 5 failed checks an hour for one name ([limits](https://letsencrypt.org/docs/rate-limits/)). The check Nginx uses "can only be done on port 80" ([checks](https://letsencrypt.org/docs/challenge-types/)). Certificates last 90 days, 64 from 2027-02-10 and 45 from 2028-02-16 ([shorter certificates](https://letsencrypt.org/2025/12/02/from-90-to-45)). No email before they expire since June 2025 ([end of the emails](https://letsencrypt.org/2025/06/26/expiration-notification-service-has-ended/)) |
| Nginx's ACME module | Part of the official image `nginx:1.30-alpine`, not loaded by default (looked at in the image). Tried on the Mac with a stand-in for Let's Encrypt: a certificate was obtained, renewed, and kept after a restart. A known bug can make the first check fail just after a reload ([issue 257](https://github.com/nginx/nginx-acme/issues/257)) |
| Contabo | The firewall comes "free of charge" and blocks all incoming traffic that no rule allows ([firewall](https://help.contabo.com/en/support/solutions/articles/103000390430-firewall-what-is-it-and-how-does-it-protect-my-vps-vds-)). DDoS protection is active for all servers, and "cannot provide a guarantee" against every attack ([DDoS](https://help.contabo.com/en/support/solutions/articles/103000269957-does-my-server-come-with-a-ddos-protection-)) |
| Country databases | DB-IP Lite: CC BY 4.0, no account, monthly, 8 MB, a link to DB-IP on the pages that use it ([DB-IP](https://db-ip.com/db/download/ip-to-country-lite)). ip-location-db, lesser known: a public-domain set, no link, daily, whose sources have no clear licence in part ([GitHub](https://github.com/sapics/ip-location-db)). IPLocate: CC BY-SA 4.0, no account, daily ([IPLocate](https://www.iplocate.io/free-databases)). IPinfo Lite: CC BY-SA 4.0, needs a token ([IPinfo](https://ipinfo.io/developers/ipinfo-lite-database)). GeoLite: account, and old copies deleted within 30 days ([MaxMind](https://dev.maxmind.com/geoip/geolite2-free-geolocation-data/)) |
| GitHub | The container registry "is currently free" ([Packages](https://docs.github.com/en/billing/concepts/product-billing/github-packages)). A free account includes $12 of Actions a month, at $0.006 a minute on Linux: about 2,000 minutes for all private repositories ([Actions](https://docs.github.com/en/billing/concepts/product-billing/github-actions)) |

## Confirmation

- [[URL-122]], [[URL-110]], [[URL-123]] and [[URL-114]] are Done.
- From outside, only SSH and Nginx answer, on ports 22, 80 and 443 (NFR-014).
- A backup is restored into an empty database and a known link is in it (NFR-013).
- Revisit when QR Platform moves in, or when one server is no longer enough.

## Links

- Supersedes [[URL-ADR-008 - Host version 1 for free on Vercel, Render, Aiven and Upstash|ADR-008]] and [[URL-ADR-005 - Next.js web app on Vercel|ADR-005]]
- [[QR Platform - DD-006 Infrastructure and Deployment|QR Platform DD-006]] (the layout followed here) · [[URL Shortener - Threat Model|Threat model]] · [[URL Shortener - Brief]]
