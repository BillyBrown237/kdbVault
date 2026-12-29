---
type: threat-model
project: "[[URL Shortener]]"
status: draft
version: "0.18"
owner: Aniki
created: 2026-12-21
updated: 2026-12-29
tags: [url-shortener, threat-model, security]
---
# URL Shortener - Threat Model

| | |
| --- | --- |
| **Status** | Draft; reviewed again before version 1 goes public and after any security incident |
| **Owner** | Aniki |
| **Method** | Data-flow diagram, trust boundaries, STRIDE per element, likelihood × impact |
| **Scope** | Version 1 (M1 and M2) as designed in [[URL-ADR-013 - Host version 1 on one VPS behind Cloudflare\|ADR-013]]: a public form open to anyone, a public API for key holders, one VPS behind Cloudflare. Since 2026-12-29 also the admin dashboard that comes after version 1 ([[URL-E05]]): planned, nothing of it is built. Privacy of click records is in the [[URL Shortener - Data Protection Impact Assessment\|DPIA]] |
| **Upstream** | [[URL Shortener - Brief]] · [[URL Shortener - Decision Log\|Decisions]] · prior work: [[QR Platform - Threat Model]], [[QR Platform - DD-007 Trust and Safety\|QR Platform DD-007]] |

## 1. Assets

| Asset | Why it matters |
| --- | --- |
| A1 Link integrity (where each short code goes) | Tampering sends every visitor of a shared or printed link to an attacker's page |
| A2 Domain reputation | If the short domain is blocklisted by browsers, email filters or social networks, every link breaks. Short links are on `go.dekoubrown.dev`; some lists block a whole domain, which would reach everything else on `dekoubrown.dev` |
| A3 Accounts and server access (GitHub, the VPS provider, the domain's registrar, Cloudflare, Google Cloud; the SSH keys) | Whoever controls them controls the code, the data and the deployments. With the dashboard, the Cloudflare account also opens the door to it (T24) |
| A4 API keys (web app key, admin key, key holders' keys) | The web app key bypasses the form's protections; the admin key disables any link and, since [[URL-111]], issues and revokes keys. The dashboard will hold an admin key of its own on the server, and the admin key will read one link at a time ([[URL-129]]) |
| A5 Click records and destination URLs | Personal-data duties (DPIA); destinations can contain personal data |
| A6 The VPS (processor, memory, disk) | Every part runs on it, and QR Platform will share it. When it is full or down, everything stops ([[URL-ADR-013 - Host version 1 on one VPS behind Cloudflare\|ADR-013]]) |
| A7 Availability of redirects | The core promise of a short link |

## 2. Actors

| Actor | Capability | Motivation |
| --- | --- | --- |
| Phisher or spammer | Scripts and bots, rotating IP addresses, many fresh destination URLs | A trusted-looking free short link that hides a phishing or malware page |
| Opportunistic attacker | Automated scanners, known exploits, leaked-credential lists, password guessing on SSH | Any foothold, a server to misuse, data |
| Flooder | Floods of requests to random codes or the form | Take the service down, or just cause trouble |
| Curious key holder | A valid API key | Read or change other key holders' links |
| Compromised dependency | Code in the npm or NuGet supply chain, or a CI action | Run code in the build or at runtime |
| Operator mistake | Full access to every account | Accidental exposure or deletion |

## 3. Data flow and trust boundaries

```mermaid
flowchart LR
  subgraph TB0[Internet - untrusted]
    V[Visitor browser]
    C[API client with a key]
    X[Attacker or bot]
    A["Aniki's browser"]
  end
  subgraph TB1[Cloudflare]
    CF["Proxy<br/>DDoS protection, 1 rate-limit rule"]
    CA["Access<br/>sign-in, planned"]
  end
  subgraph TB2[VPS]
    NG["Nginx<br/>limit per address"]
    WEB["Next.js web app<br/>form, redirect"]
    API[ASP.NET Core API]
    D["Admin dashboard<br/>planned"]
    subgraph TB3[Data network]
      PG[(PostgreSQL)]
      RD[(Redis)]
    end
  end
  subgraph TB4[Third parties]
    TS[Cloudflare Turnstile]
    GSB[Google Safe Browsing]
    GH["GitHub<br/>source, CI, images"]
    BK["Backups<br/>place not chosen"]
    NT["ntfy<br/>planned"]
  end
  V --> CF
  C --> CF
  X --> CF
  A --> CA
  CA -->|"signed token"| NG
  X -.->|"SSH, or 80 and 443 past Cloudflare"| TB2
  CF --> NG
  NG --> WEB
  NG --> API
  NG --> D
  D -->|"its own admin key"| API
  API -->|"a report arrived"| NT
  V -->|challenge| TS
  WEB -->|verify token| TS
  WEB -->|"web app key"| API
  API --> PG
  API --> RD
  API -->|"hash prefixes only"| GSB
  GH -->|"deploy over SSH"| TB2
  PG -->|"encrypted copy, nightly"| BK
```

Boundaries crossed by untrusted input:
- TB0→TB1: every visitor request and every call to the API.
- TB0→TB2: the server has a public address. SSH answers there; ports 80 and 443 must accept Cloudflare only (T22).
- TB1→TB2: Cloudflare decrypts the traffic and encrypts it again for Nginx.
- TB2→TB3: only the API reaches PostgreSQL and Redis. Neither has a public port.
- TB4→TB2: deployments from GitHub, over SSH.
- TB0→TB2, for the dashboard (planned): only through Access, whose token the dashboard checks again. A reported destination comes from a stranger and is shown to Aniki.
- TB2→TB4, to ntfy (planned): a reason, and nothing about the link or the visitor.

## 4. STRIDE analysis

Rating: likelihood (L/M/H) × impact (L/M/H). **Residual** is the rating after the mitigations. Mitigations name the requirement or story that delivers them.

| # | Element | Threat (STRIDE) | L | I | Mitigations | Residual |
| --- | --- | --- | --- | --- | --- | --- |
| T1 | Form, API | Abuse: phishing or malware links created through the free form | H | H | Destination checked against Google Safe Browsing before a link is created; listed destinations refused (NFR-010, [[URL-116]]): built, and while Google cannot be reached no link is created. A page that Google does not list yet still gets a link, and a link is not checked again unless its destination changes: a change passes the same check, so a clean link cannot be turned into a listed one ([[URL-112]]). Turnstile challenge on the form (NFR-011, [[URL-117]]): built, and while Cloudflare cannot be reached the form creates nothing. Rate limit per visitor, 20 links an hour, counted by the API (NFR-008, [[URL-113]]); it is off while Redis is down, and someone with many addresses gets around it. Report page (FR-010, [[URL-115]]): built, behind the same challenge, with 10 reports an hour per visitor; nothing tells Aniki that a report arrived, so the list must be looked at. The abuse contact is still to add. Aniki blocks links ([[URL-108]]): built; visitors get the not-found page within 30 seconds, and the owner cannot undo it | M |
| T2 | Short domain | Abuse leading to blocklisting of the domain (A2) | M | H | T1's mitigations. Weekly manual check of the domain's Safe Browsing status (Google Transparency Report) until it is automated. Destinations on other URL shorteners refused, so a chain can't hide the real destination (NFR-010): built with a public list of 255 domains, which misses a shortener that is not on it | M |
| T3 | Redirect route, form, Redis | **D**enial of service: floods of random codes or form posts fill the server (A6) | M | H | Cloudflare's DDoS protection, its one rate-limit rule, and a limit per address in Nginx ([[URL-114]], not built). An in-memory cache in the web app for hot and unknown codes cuts the calls to the API. Built in [[URL-106]]: 30 seconds, 5,000 codes at most. It helps when the same code is asked for again; a flood of different codes still costs one API call, one Redis read and one database query each, so the limits in front are what stops that. Lookups have a rate limit of their own, 6,000 a minute (open question 7): beyond it every link the web app does not remember answers "try again", while the form keeps working. Each container has a memory limit, so that one cannot take the others down ([[URL-110]], not built) | M |
| T4 | API | **S**poofing: calls without a valid key, or key guessing | M | H | Every call needs a key (FR-007). Keys are long random secrets, stored hashed, shown once. Unknown keys get `401` before any database work ([[URL-111]]) | L |
| T5 | API | **D**enial of service: direct floods to `go-api.dekoubrown.dev` | M | M | The same limits in front as T3. Unauthenticated requests rejected cheaply. Per-key rate limits in the API ([[URL-111]]) | M |
| T6 | Web app key | **E**levation: a leaked web app key creates links without the form's Turnstile and rate limit | L | H | Key only in the web app's settings file on the server, never sent to browsers ([[URL-109]]). Per-key rate limit ([[URL-111]]). Destination checks still run in the API (NFR-010). Rotation documented (NFR-012) | L |
| T7 | Admin key | **E**levation: the admin key blocks any link. It cannot repoint one. Since [[URL-111]] it also issues and revokes keys through the API | L | H | Separate from the web app key; held only by Aniki; rotatable; never stored in the repository (NFR-012). A lost admin key is revoked from the command line, which needs the database credentials and not the key. **Planned with the dashboard:** a second admin key, for the dashboard alone, in a settings file on the server that only root can read (NFR-016, [[URL-132]]); and the admin key reads one link at a time, never a list, with each reading logged ([[URL-129]]). Open question 8 asks whether an admin key should work from the internet at all | L |
| T8 | API | **E**levation (IDOR): a key holder reads, changes or disables another holder's links | M | M | Every query filtered by the calling key; other holders' links answer `404` ([[URL-107]], [[URL-108]], [[URL-111]], [[URL-112]]). Built for reading a link and its statistics, for changing its destination and for disabling it. The web app's key gets `403` on all of them: if it leaks, it cannot open, redirect or stop the links of the form | L |
| T9 | Links, Redis | **T**ampering: leaked database or Redis credentials let an attacker repoint links (A1) | L | H | Neither has a public port, so a password alone is not enough (NFR-014). Credentials only in the backend's settings file on the server: the web app has none since [[URL-ADR-011 - The web app reaches Redis only through the API\|ADR-011]]. The API sends a visitor only to an `http` or `https` address, whatever Redis holds. Secret scanning on the repository (NFR-006). Rotate on any suspicion | L |
| T10 | Accounts | **E**levation: takeover of GitHub, the VPS provider, the registrar, Cloudflare or Google Cloud (A3) | L | H | Two-factor authentication on every account; branch protection on the deployed branch; unique passwords from a password manager (NFR-012) | L |
| T11 | Supply chain | **T**ampering: a compromised npm or NuGet package, or CI action | M | H | Lockfiles committed, weekly dependency updates, critical vulnerabilities fixed within 72 hours ([[Engineering Standards]] §6). CI actions pinned to commit SHAs | M |
| T12 | Redirect route | **I**nformation disclosure: enumerating short codes to find links | M | L | Short links are public identifiers, not secrets; the web page says so. 7 random characters ([[URL-105]]) make guessing slow. The lookup answers the same for a code that never existed and for a link that is not active ([[URL-106]]). No listing endpoint | L |
| T13 | Destination input | Open redirect and script URLs: `javascript:`, `data:`, or loops through the shortener itself | M | M | Only absolute `http` and `https` destinations; the shortener's own domain refused, also when written with a final dot (FR-003, [[URL-105]]) | L |
| T14 | API | SSRF: the server fetching attacker-chosen URLs | L | H | Version 1 never fetches destination URLs: no previews, titles or screenshots. Any future feature that fetches gets its own review | L |
| T15 | Web app | Cross-site scripting through error messages or echoed URLs | L | M | React escapes output; strict Content-Security-Policy and security headers on the web app ([[URL-109]]). Built in [[URL-109]]: the four headers are sent, and the page shows a destination as text, never as a link. The policy allows this origin and, since [[URL-117]], Cloudflare's script and frame, but still allows inline scripts (open question 6) | L |
| T16 | Click records | **I**nformation disclosure: re-identifying visitors | L | M | Coarse fields only, no IP address or user agent stored, logged or traced (NFR-007, [[URL-ADR-006 - Click records store coarse, non-identifying fields only\|ADR-006]]). Built in [[URL-107]]: the API refuses any other field, and a value that looks like an address or a full user agent. Clicks are deleted after 12 months | L |
| T17 | Clicks | **T**ampering: inflated click counts by bots | M | L | Bot flag, from the package `isbot`; bots left out of statistics by default ([[URL-107]], built); the click endpoint only accepts the web app's key. Not stopped: a program that sends a browser's user agent, or a person who opens a link many times | L |
| T18 | Form-created links | **R**epudiation: nobody can tell who created an abusive anonymous link | H | M | Accepted (see §6): no IP addresses are kept, by design. Each link records how it was created (form or key) and when | M |
| T19 | Operator, server | Accidental deletion or exposure, or loss of the whole server | M | H | No deletion of links (disable only, NFR-004). An encrypted copy outside the server every night, and a restore tested before launch (NFR-013, [[URL-123]], not built) | M |
| T20 | VPS | **E**levation: a login by guessed password or stolen key, or an unpatched hole, gives the whole server | M | H | Keys only, no root login, repeated failures blocked, automatic security updates, only SSH and Nginx reachable (NFR-014, [[URL-122]], not built). Containers run without root rights where the image allows it | M |
| T21 | Deployment | **E**levation: the key GitHub uses to deploy, or a changed workflow, puts an attacker's code on the server | L | H | The key can only start a deployment ([[URL-110]], not built). `main` is protected; actions pinned to commits (T11); two-factor authentication on GitHub (NFR-012) | L |
| T22 | Nginx | **S**poofing: someone who finds the server's address goes around Cloudflare, and invents the headers that carry the visitor's address and country | M | M | Ports 80 and 443 accept Cloudflare only, and Nginx believes those headers from Cloudflare only (NFR-014, [[URL-122]], [[URL-114]], not built). `ufw` alone does not do this for a port Docker publishes | L |
| T23 | Admin dashboard | **S**poofing: someone reaches the dashboard without passing Access: at the server's own address, from another container, or because the Access application is missing or too wide | M | H | The dashboard checks Access's token itself, on each page and each action: signature, issuer, application, dates and Aniki's address. Without its settings it does not start (NFR-015, [[URL-ADR-014 - Protect the admin dashboard with Cloudflare Access\|ADR-014]], [[URL-126]], not built). The name is added only once Access protects it ([[URL-132]]). Ports accept Cloudflare only (T22) | L |
| T24 | Admin dashboard | **E**levation: whoever takes Aniki's Cloudflare account, or an unlocked phone with an open session, can block any link, issue keys and look up links. Nothing unblocks a link today, so a wrong block stays. A link cannot be sent elsewhere from the dashboard | L | H | Two-factor authentication on the account (NFR-012), a second step in Access, a session of 8 hours ([[URL-126]], [[URL-132]], not built). The dashboard's key is revoked from the command line without touching another key. The API's log says which key did what | M |
| T25 | Admin dashboard | **T**ampering: a hostile page or a hostile destination acts through Aniki's browser: a forged action, the dashboard inside a frame, a script hidden in a destination, or a click that opens a harmful page | M | H | An action needs a valid token and the dashboard's own origin. No framing, and a Content-Security-Policy that runs the dashboard's own scripts only ([[URL-125]], not built). A destination is shown as text, never as a link; a decision asks for a confirmation that names the link ([[URL-127]], [[URL-130]], not built) | L |
| T26 | Admin dashboard | **I**nformation disclosure: a key that was just issued, or a destination, stays in a log, a cache or the browser's history | L | H | Nothing is cached, and a new key is shown once and never put in an address ([[URL-128]], not built). The dashboard logs neither keys nor destinations | L |
| T27 | Alerts | **S**poofing and **I**nformation disclosure: someone who learns the ntfy channel's name reads the alerts or sends false ones | L | L | The name is long, random and kept as a secret. The message holds a reason and nothing about the link; one alert in 10 minutes at most ([[URL-ADR-016 - Alert Aniki about abuse reports with ntfy\|ADR-016]], [[URL-131]], not built). The list of reports is the truth, not the alert | L |

## 5. Security requirements

Delivered through the [[URL Shortener - Brief|Brief]]'s requirements:

- **NFR-010:** every new destination is checked before a link is created. Version 1 uses Safe Browsing v5 hash-prefix lookups, so only 4-byte hash prefixes leave the server. Listed destinations and destinations on other URL shorteners are refused. If the check can't run, creation is refused with "try again later".
- **NFR-011:** the form requires a Cloudflare Turnstile challenge, verified on the server before the API is called.
- **NFR-012:** two-factor authentication on every hosting and source account; separate, rotatable web app and admin keys; no secret in the repository.
- **NFR-015 and NFR-016,** for the admin dashboard: only Aniki opens it, checked by Cloudflare Access and again by the dashboard; its admin key stays on the server and can be revoked alone.
- **FR-010:** anyone can report a short link from the site; Aniki reviews reports, then blocks the link or dismisses them.
- **Existing requirements:** FR-003 (destination rules), FR-007 (keys), NFR-006 (secrets), NFR-007 (no personal data in logs) and NFR-008 (form rate limit).
- **Design rules without their own ID:**
  - The API never fetches destination URLs (T14).
  - Unauthenticated API calls are rejected before any database work (T4, T5).
  - Production health endpoints report status only, with no details.
  - Security headers on the web app: HSTS, CSP, `X-Content-Type-Options`, `Referrer-Policy`.

Facts behind these choices (read 2026-12-21):

| Service | What the official page says |
| --- | --- |
| Google Safe Browsing | v4 is deprecated and v5 is current ([developers.google.com/safe-browsing/reference](https://developers.google.com/safe-browsing/reference)). Use is non-commercial unless there is a separate agreement with Google ([terms](https://developers.google.com/safe-browsing/terms)). The URL lookup sends raw URLs, which Google may share; the hash lookup sends only a 4-byte prefix |
| Google Web Risk (the commercial alternative) | Lookup API free up to 100,000 calls a month, then $0.50 per 1,000; Update API free without limit ([cloud.google.com/web-risk/pricing](https://cloud.google.com/web-risk/pricing)) |
| Cloudflare Turnstile | Free plan: unlimited challenges, up to 20 widgets; works without Cloudflare DNS; "does not access, store, or transmit … form entries" ([developers.cloudflare.com/turnstile/plans](https://developers.cloudflare.com/turnstile/plans/), [overview](https://developers.cloudflare.com/turnstile/)) |
| Cloudflare, free plan | Unmetered DDoS protection; 1 rate-limit rule, counted by IP address over 10 seconds, blocking for 10 seconds. Read on 2026-12-29, sources in [[URL-ADR-013 - Host version 1 on one VPS behind Cloudflare\|ADR-013]] |
| URLhaus (abuse.ch) | Free for not-for-profit use with an API key, under fair-use volume limits; commercial use may need a paid subscription ([urlhaus.abuse.ch/api](https://urlhaus.abuse.ch/api/), [abuse.ch terms](https://abuse.ch/terms-of-use/)). Not used in version 1 |

## 6. Accepted risks

| Risk | Why accepted | Revisit |
| --- | --- | --- |
| No IP addresses kept, so abusive anonymous links can't be traced to a person | Privacy over forensics; matches the [[URL Shortener - Data Protection Impact Assessment\|DPIA]] | After any abuse incident |
| Destinations are checked only at creation, not again later | Version 1 scope; a daily re-check needs a scheduled job | Before QR Platform depends on the service, or after a phishing report |
| One server runs everything, so its failure stops the service until it is repaired or rebuilt | One person, one budget; the backup keeps the data (NFR-013) | Before QR Platform depends on the service |
| Cloudflare sees the traffic in clear, API keys and destinations included | It hides the server and absorbs floods, on a free plan. Proposed on 2026-12-29, for Aniki to accept with ADR-013 | If Cloudflare's terms do not fit the [[URL Shortener - Data Protection Impact Assessment\|DPIA]] |
| One person holds every account and key | Solo project | When a second maintainer joins |

## Open questions

| # | Question | Owner | Needed by |
| --- | --- | --- | --- |
| 1 | Is version 1 non-commercial, so Safe Browsing's terms allow it? Any commercial use (ads, paid plans, use by a paid QR Platform) means switching to Web Risk; whether Web Risk needs a billing account was not checked. **Answered 2026-12-28:** yes, it is free (Aniki). Any income later, or use by a paid QR Platform, reopens this question | Aniki | Done |
| 2 | Does Turnstile set cookies that need a consent notice where visitors live? **Answered 2026-12-28:** no banner; the privacy notice explains Turnstile (Aniki). What is known, read on 2026-12-28: by default Turnstile gives a one-time token, and its cookie `cf_clearance` comes only with pre-clearance, which is off by default ([clearance](https://developers.cloudflare.com/cloudflare-challenges/concepts/clearance/)). With a test key, our page had no cookie and no stored data. What stays in doubt: no Cloudflare page says that Turnstile sets no cookie; Cloudflare also uses the signals to improve Turnstile ([privacy addendum](https://www.cloudflare.com/turnstile-privacy-policy/)), and the French regulator asks for consent when the provider of a captcha reuses the data for itself ([CNIL](https://www.cnil.fr/fr/cookies-et-autres-traceurs/regles/cookies/FAQ), question 17). The real widget is checked for cookies in [[URL-114]], and the legal review before launch covers the rest | Aniki | Done |
| 3 | Aiven's free plan includes a "Single backup only for disaster recovery". How long is it kept, and can Aniki restore it himself? Aiven's pages don't say (read 2026-12-22). **Closed 2026-12-29:** Aiven is not used. The backup is [[URL-123]] | Aniki | Done |
| 4 | Can Upstash give the web app a credential with fewer rights (read links, write only rate-limit counters)? Since [[URL-113]] the names are known: links are under `link:`, counters under `limit:`. **Answered 2026-12-28:** not needed. The web app no longer uses Redis ([[URL-ADR-011 - The web app reaches Redis only through the API\|ADR-011]]) | Aniki | Done |
| 5 | Rate-limit values: links per visitor per hour on the form; requests per minute per key on the API. **Answered 2026-12-25, for the API:** 60 a minute for a key holder's key and the admin key, 600 for the web app's key. **Answered 2026-12-26, for the form:** 20 links an hour per visitor. While Redis is down the form works without this limit | Aniki | Done |
| 6 | T15 asks for a strict Content-Security-Policy. The one sent since [[URL-109]] allows inline scripts and styles (`'unsafe-inline'`): Next.js writes inline scripts into the pages it prerenders, and without that the page never becomes interactive (tried on 2026-12-26, also with Next.js's experimental subresource integrity). The stricter way is a nonce per response, which needs every page rendered per request and does not work with Cache Components, on in the web app (Next.js 16.5.3's own guide, *Content Security Policy*, read 2026-12-25). Accept this policy, or turn Cache Components off and use nonces? | Aniki | [[URL-114]] |
| 7 | The redirect's lookups and the form's link creations share the web app key's 600 calls a minute. A flood of more than 600 different unknown codes a minute would make the form answer "too many links" and links that are not in Redis answer "try again"; links in Redis keep working. Give lookups a limit of their own, or count on the firewall rule? **Answered 2026-12-28:** a limit of their own, needed now that every redirect asks the API ([[URL-ADR-011 - The web app reaches Redis only through the API\|ADR-011]]). Its value, 6,000 a minute, was chosen by Claude and is Aniki's to accept or change | Aniki | Done |
| 8 | An admin key works from anywhere on `go-api.dekoubrown.dev`, so a stolen one can be used from the internet. Once the dashboard calls the API inside the server, should the public address refuse admin keys? Proposal: yes. Blocking a link shares its path with the key holders' disabling, so Nginx alone cannot tell them apart and the API has to: that would be one more story in the API's repository | Aniki | [[URL-132]] |

## 7. Review log

| Date | Scope | Outcome |
| --- | --- | --- |
| 2026-12-21 | Initial model | Draft |
| 2026-12-21 | Version 1 on free hosting: 19 threats, 4 new requirements (FR-010, NFR-010 to NFR-012), 3 new stories | Draft; review again before going public |
| 2026-12-22 | Accepted risk on the `vercel.app` domain updated: Aniki will buy a domain | Draft; no threat changed |
| 2026-12-22 | Database host changed from Neon to Aiven ([[URL-ADR-008 - Host version 1 for free on Vercel, Render, Aiven and Upstash\|ADR-008]]): assets A3 and A6, the diagram, T10, T19 and open question 3 updated | Draft; no threat added |
| 2026-12-25 | [[URL-111]]: Aniki chose admin endpoints to issue and revoke keys, next to the command line. Asset A4 and T7 say so. T4's mitigation is built: unknown keys are refused from memory. Open question 5 answered for the API | Draft; T7 is wider, its ratings were not reassessed |
| 2026-12-26 | [[URL-109]]: the web app's security headers are built (T15). Its Content-Security-Policy is weaker than the "strict" one T15 names: inline scripts are allowed. Open question 6 added | Draft; T15's ratings were not reassessed |
| 2026-12-26 | [[URL-106]]: the redirect is built. T3's in-memory cache exists, and the row says what it does not stop. T12 updated. The API's traces held the caller's address and user agent, against NFR-007: fixed before the first deployment. What Redis or the API answers is checked before a visitor is sent there: `http` and `https` only | Draft; ratings were not reassessed |
| 2026-12-26 | Review of the code. Fixed before the first deployment: the own-domain rule let the domain with a final dot through (T13); the web app's traces held the visitor's query string; in development, the API's page for an unexpected error repeated the caller's API key. Open question 7 added (T3) | Draft; ratings were not reassessed |
| 2026-12-26 | [[URL-113]]: the form's limit per visitor is built (T1). Open question 5 answered | Draft; ratings were not reassessed |
| 2026-12-28 | [[URL-117]]: the Turnstile challenge is built (T1), and the Content-Security-Policy allows Cloudflare's script and frame (T15). Open question 2 answered | Draft; ratings were not reassessed |
| 2026-12-28 | [[URL-ADR-011 - The web app reaches Redis only through the API\|ADR-011]]: the web app reaches Redis only through the API. One arrow less in the diagram, T3 and T9 updated, open questions 4 and 7 answered | Draft; ratings were not reassessed |
| 2026-12-28 | [[URL-116]]: the check of destinations is built (T1, T2), with what it does not stop. Open question 1 answered | Draft; ratings were not reassessed |
| 2026-12-28 | [[URL-108]]: links can be stopped (T1, T7, T8) | Draft; ratings were not reassessed |
| 2026-12-28 | [[URL-107]]: clicks are recorded and read (T8, T16, T17), with what the bot flag does not stop | Draft; ratings were not reassessed |
| 2026-12-28 | [[URL-112]]: a destination can be changed, with the same check as a new one (T1, T8) | Draft; ratings were not reassessed |
| 2026-12-29 | Version 1 moves to Aniki's VPS ([[URL-ADR-013 - Host version 1 on one VPS behind Cloudflare\|ADR-013]]): assets A2, A3 and A6, the diagram and the boundaries redrawn, T3, T5, T6, T9, T10 and T19 updated, T20 to T22 added, two accepted risks replaced, open question 3 closed | Draft; the ratings of T19 to T22 are proposals; none of the new mitigations is built yet |
| 2026-12-29 | [[URL-115]]: the report page and the list of reports are built (T1), with what they do not do | Draft; ratings were not reassessed |
| 2026-12-29 | The admin dashboard is planned ([[URL-E05]], [[URL-ADR-014 - Protect the admin dashboard with Cloudflare Access\|ADR-014]], [[URL-ADR-015 - Run the admin dashboard as its own app on the VPS\|ADR-015]], [[URL-ADR-016 - Alert Aniki about abuse reports with ntfy\|ADR-016]]): assets A3 and A4, the diagram and the boundaries, T7, new threats T23 to T27, open question 8 | Draft; the ratings of T23 to T27 are proposals; nothing of it is built |
