---
type: threat-model
project: "[[URL Shortener]]"
status: draft
version: "0.15"
owner: Aniki
created: 2026-12-21
updated: 2026-12-28
tags: [url-shortener, threat-model, security]
---
# URL Shortener - Threat Model

| | |
| --- | --- |
| **Status** | Draft; reviewed again before version 1 goes public and after any security incident |
| **Owner** | Aniki |
| **Method** | Data-flow diagram, trust boundaries, STRIDE per element, likelihood × impact |
| **Scope** | Version 1 (M1 and M2) as designed in [[URL-ADR-008 - Host version 1 for free on Vercel, Render, Aiven and Upstash\|ADR-008]] and [[URL-ADR-005 - Next.js web app on Vercel\|ADR-005]]: a public form open to anyone, a public API for key holders, free hosting. Privacy of click records is in the [[URL Shortener - Data Protection Impact Assessment\|DPIA]] |
| **Upstream** | [[URL Shortener - Brief]] · [[URL Shortener - Decision Log\|Decisions]] · prior work: [[QR Platform - Threat Model]], [[QR Platform - DD-007 Trust and Safety\|QR Platform DD-007]] |

## 1. Assets

| Asset | Why it matters |
| --- | --- |
| A1 Link integrity (where each short code goes) | Tampering sends every visitor of a shared or printed link to an attacker's page |
| A2 Domain reputation | If the short domain is blocklisted by browsers, email filters or social networks, every link breaks. The domain is a `vercel.app` subdomain until one is bought |
| A3 Hosting accounts (GitHub, Vercel, Render, Aiven, Upstash, Cloudflare, Google Cloud) | Whoever controls them controls the code, the data and the deployments |
| A4 API keys (web app key, admin key, key holders' keys) | The web app key bypasses the form's protections; the admin key disables any link and, since [[URL-111]], issues and revokes keys |
| A5 Click records and destination URLs | Personal-data duties (DPIA); destinations can contain personal data |
| A6 Free-tier limits (Upstash 500K commands a month, Vercel 1,000,000 invocations, Aiven's 1 GB of storage and its power-off rule for services that look unused) | When a quota runs out, the service stops until the next period; a powered-off database stays off until Aniki powers it on ([[URL-ADR-008 - Host version 1 for free on Vercel, Render, Aiven and Upstash\|ADR-008]]) |
| A7 Availability of redirects | The core promise of a short link |

## 2. Actors

| Actor | Capability | Motivation |
| --- | --- | --- |
| Phisher or spammer | Scripts and bots, rotating IP addresses, many fresh destination URLs | A trusted-looking free short link that hides a phishing or malware page |
| Opportunistic attacker | Automated scanners, known exploits, leaked-credential lists | Any foothold, free compute, data |
| Quota attacker | Floods of requests to random codes or the form | Take the free service down, or just cause trouble |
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
  end
  subgraph TB1[Vercel]
    FW["Vercel firewall<br/>DDoS mitigation, 1 rate-limit rule"]
    WEB["Next.js web app<br/>form, redirect route"]
  end
  subgraph TB2[Render]
    API[ASP.NET Core API]
  end
  subgraph TB3[Data providers]
    PG[(Aiven PostgreSQL)]
    RD[(Upstash Redis)]
  end
  subgraph TB4[Third parties]
    TS[Cloudflare Turnstile]
    GSB[Google Safe Browsing]
    GH["GitHub<br/>source, CI, deploy triggers"]
  end
  V --> FW --> WEB
  X --> FW
  X -.->|"direct, bypasses Vercel"| API
  C --> API
  V -->|challenge| TS
  WEB -->|verify token| TS
  WEB -->|"web app key"| API
  API --> PG
  API --> RD
  API -->|"hash prefixes only"| GSB
  GH -->|deploy| WEB
  GH -->|deploy| API
```

Boundaries crossed by untrusted input:
- TB0→TB1: every visitor request.
- TB0→TB2: the API has a public address on Render, so anyone can call it without passing Vercel's firewall.
- TB1/TB2→TB3: database and cache connections cross the public internet, over TLS.
- TB4→TB1/TB2: deployments from GitHub.

## 4. STRIDE analysis

Rating: likelihood (L/M/H) × impact (L/M/H). **Residual** is the rating after the mitigations. Mitigations name the requirement or story that delivers them.

| # | Element | Threat (STRIDE) | L | I | Mitigations | Residual |
| --- | --- | --- | --- | --- | --- | --- |
| T1 | Form, API | Abuse: phishing or malware links created through the free form | H | H | Destination checked against Google Safe Browsing before a link is created; listed destinations refused (NFR-010, [[URL-116]]): built, and while Google cannot be reached no link is created. A page that Google does not list yet still gets a link, and a link is not checked again unless its destination changes: a change passes the same check, so a clean link cannot be turned into a listed one ([[URL-112]]). Turnstile challenge on the form (NFR-011, [[URL-117]]): built, and while Cloudflare cannot be reached the form creates nothing. Rate limit per visitor, 20 links an hour, counted by the API (NFR-008, [[URL-113]]); it is off while Redis is down, and someone with many addresses gets around it. Report link and abuse contact (FR-010, [[URL-115]]). Aniki blocks links ([[URL-108]]): built; visitors get the not-found page within 30 seconds, and the owner cannot undo it | M |
| T2 | Short domain | Abuse leading to blocklisting of the domain (A2) | M | H | T1's mitigations. Weekly manual check of the domain's Safe Browsing status (Google Transparency Report) until it is automated. Destinations on other URL shorteners refused, so a chain can't hide the real destination (NFR-010): built with a public list of 255 domains, which misses a shortener that is not on it | M |
| T3 | Redirect route, Redis, Vercel | **D**enial of service: floods of random codes or form posts exhaust free quotas (A6) or get the Vercel team paused | M | H | Vercel's automatic DDoS mitigation (all plans) and one firewall rate-limit rule on the redirect and form paths. An in-memory cache in the web app for hot and unknown codes cuts the calls to the API. Built in [[URL-106]]: 30 seconds, 5,000 codes at most. It helps when the same code is asked for again; a flood of different codes still costs one API call, one Redis read and one database query each, so the firewall rule is what stops that. Lookups have a rate limit of their own, 6,000 a minute (open question 7): beyond it every link the web app does not remember answers "try again", while the form keeps working. Upstash and Vercel usage alerts checked weekly ([[URL-114]]) | M |
| T4 | API | **S**poofing: calls without a valid key, or key guessing | M | H | Every call needs a key (FR-007). Keys are long random secrets, stored hashed, shown once. Unknown keys get `401` before any database work ([[URL-111]]) | L |
| T5 | API | **D**enial of service: direct floods to the public Render address, bypassing Vercel | M | M | Unauthenticated requests rejected cheaply. Per-key rate limits in the API ([[URL-111]]). Render's free tier sleeps rather than bills | M |
| T6 | Web app key | **E**levation: a leaked web app key creates links without the form's Turnstile and rate limit | L | H | Key only in Vercel's secret settings, never sent to browsers ([[URL-109]]). Per-key rate limit ([[URL-111]]). Destination checks still run in the API (NFR-010). Rotation documented (NFR-012) | L |
| T7 | Admin key | **E**levation: the admin key blocks any link. It cannot repoint one. Since [[URL-111]] it also issues and revokes keys through the API | L | H | Separate from the web app key; held only by Aniki; rotatable; never stored in the repository (NFR-012). A lost admin key is revoked from the command line, which needs the database credentials and not the key | L |
| T8 | API | **E**levation (IDOR): a key holder reads, changes or disables another holder's links | M | M | Every query filtered by the calling key; other holders' links answer `404` ([[URL-107]], [[URL-108]], [[URL-111]], [[URL-112]]). Built for reading a link and its statistics, for changing its destination and for disabling it. The web app's key gets `403` on all of them: if it leaks, it cannot open, redirect or stop the links of the form | L |
| T9 | Links, Redis | **T**ampering: leaked database or Upstash credentials let an attacker repoint links (A1) | L | H | Credentials only in Render's secret settings: the web app has none since [[URL-ADR-011 - The web app reaches Redis only through the API\|ADR-011]]. The API sends a visitor only to an `http` or `https` address, whatever Redis holds. Secret scanning on the repository (NFR-006). Rotate on any suspicion | L |
| T10 | Hosting accounts | **E**levation: takeover of GitHub, Vercel, Render, Aiven, Upstash, Cloudflare or Google Cloud (A3) | L | H | Two-factor authentication on every account; branch protection on the deployed branch; unique passwords from a password manager (NFR-012) | L |
| T11 | Supply chain | **T**ampering: a compromised npm or NuGet package, or CI action | M | H | Lockfiles committed, weekly dependency updates, critical vulnerabilities fixed within 72 hours ([[Engineering Standards]] §6). CI actions pinned to commit SHAs | M |
| T12 | Redirect route | **I**nformation disclosure: enumerating short codes to find links | M | L | Short links are public identifiers, not secrets; the web page says so. 7 random characters ([[URL-105]]) make guessing slow. The lookup answers the same for a code that never existed and for a link that is not active ([[URL-106]]). No listing endpoint | L |
| T13 | Destination input | Open redirect and script URLs: `javascript:`, `data:`, or loops through the shortener itself | M | M | Only absolute `http` and `https` destinations; the shortener's own domain refused, also when written with a final dot (FR-003, [[URL-105]]) | L |
| T14 | API | SSRF: the server fetching attacker-chosen URLs | L | H | Version 1 never fetches destination URLs: no previews, titles or screenshots. Any future feature that fetches gets its own review | L |
| T15 | Web app | Cross-site scripting through error messages or echoed URLs | L | M | React escapes output; strict Content-Security-Policy and security headers on the web app ([[URL-109]]). Built in [[URL-109]]: the four headers are sent, and the page shows a destination as text, never as a link. The policy allows this origin and, since [[URL-117]], Cloudflare's script and frame, but still allows inline scripts (open question 6) | L |
| T16 | Click records | **I**nformation disclosure: re-identifying visitors | L | M | Coarse fields only, no IP address or user agent stored, logged or traced (NFR-007, [[URL-ADR-006 - Click records store coarse, non-identifying fields only\|ADR-006]]). Built in [[URL-107]]: the API refuses any other field, and a value that looks like an address or a full user agent. Clicks are deleted after 12 months | L |
| T17 | Clicks | **T**ampering: inflated click counts by bots | M | L | Bot flag, from the package `isbot`; bots left out of statistics by default ([[URL-107]], built); the click endpoint only accepts the web app's key. Not stopped: a program that sends a browser's user agent, or a person who opens a link many times | L |
| T18 | Form-created links | **R**epudiation: nobody can tell who created an abusive anonymous link | H | M | Accepted (see §6): no IP addresses are kept, by design. Each link records how it was created (form or key) and when | M |
| T19 | Operator | Accidental deletion or exposure | M | M | No deletion of links (disable only, NFR-004). Aiven's backup checked before launch (open question 3) | M |

## 5. Security requirements

Delivered through the [[URL Shortener - Brief|Brief]]'s requirements:

- **NFR-010:** every new destination is checked before a link is created. Version 1 uses Safe Browsing v5 hash-prefix lookups, so only 4-byte hash prefixes leave the server. Listed destinations and destinations on other URL shorteners are refused. If the check can't run, creation is refused with "try again later".
- **NFR-011:** the form requires a Cloudflare Turnstile challenge, verified on the server before the API is called.
- **NFR-012:** two-factor authentication on every hosting and source account; separate, rotatable web app and admin keys; no secret in the repository.
- **FR-010:** anyone can report a short link from the site; Aniki reviews reports and disables links.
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
| Vercel firewall | Automatic DDoS mitigation free on all plans; Hobby gets 1 rate-limit rule per project, counted by IP or JA4 digest, with windows of 10 seconds to 10 minutes ([vercel.com/docs/vercel-firewall](https://vercel.com/docs/vercel-firewall), [rate limiting](https://vercel.com/docs/vercel-firewall/vercel-waf/rate-limiting)) |
| URLhaus (abuse.ch) | Free for not-for-profit use with an API key, under fair-use volume limits; commercial use may need a paid subscription ([urlhaus.abuse.ch/api](https://urlhaus.abuse.ch/api/), [abuse.ch terms](https://abuse.ch/terms-of-use/)). Not used in version 1 |

## 6. Accepted risks

| Risk | Why accepted | Revisit |
| --- | --- | --- |
| No IP addresses kept, so abusive anonymous links can't be traced to a person | Privacy over forensics; matches the [[URL Shortener - Data Protection Impact Assessment\|DPIA]] | After any abuse incident |
| Destinations are checked only at creation, not again later | Version 1 scope; a daily re-check needs a scheduled job | Before QR Platform depends on the service, or after a phishing report |
| An attacker can exhaust a free quota and stop the service until the next period | Zero budget; Vercel's DDoS mitigation is the main defence | When money allows a paid tier or a VPS |
| The domain is a `vercel.app` subdomain, so its reputation is partly outside Aniki's control | Aniki decided on 2026-12-22 to buy a domain; the risk stands until it is live | When the domain is live |
| One person holds every account and key | Solo project | When a second maintainer joins |

## Open questions

| # | Question | Owner | Needed by |
| --- | --- | --- | --- |
| 1 | Is version 1 non-commercial, so Safe Browsing's terms allow it? Any commercial use (ads, paid plans, use by a paid QR Platform) means switching to Web Risk; whether Web Risk needs a billing account was not checked. **Answered 2026-12-28:** yes, it is free (Aniki). Any income later, or use by a paid QR Platform, reopens this question | Aniki | Done |
| 2 | Does Turnstile set cookies that need a consent notice where visitors live? **Answered 2026-12-28:** no banner; the privacy notice explains Turnstile (Aniki). What is known, read on 2026-12-28: by default Turnstile gives a one-time token, and its cookie `cf_clearance` comes only with pre-clearance, which is off by default ([clearance](https://developers.cloudflare.com/cloudflare-challenges/concepts/clearance/)). With a test key, our page had no cookie and no stored data. What stays in doubt: no Cloudflare page says that Turnstile sets no cookie; Cloudflare also uses the signals to improve Turnstile ([privacy addendum](https://www.cloudflare.com/turnstile-privacy-policy/)), and the French regulator asks for consent when the provider of a captcha reuses the data for itself ([CNIL](https://www.cnil.fr/fr/cookies-et-autres-traceurs/regles/cookies/FAQ), question 17). The real widget is checked for cookies in [[URL-114]], and the legal review before launch covers the rest | Aniki | Done |
| 3 | Aiven's free plan includes a "Single backup only for disaster recovery". How long is it kept, and can Aniki restore it himself? Aiven's pages don't say (read 2026-12-22) | Aniki | [[URL-110]] |
| 4 | Can Upstash give the web app a credential with fewer rights (read links, write only rate-limit counters)? Since [[URL-113]] the names are known: links are under `link:`, counters under `limit:`. **Answered 2026-12-28:** not needed. The web app no longer uses Redis ([[URL-ADR-011 - The web app reaches Redis only through the API\|ADR-011]]) | Aniki | Done |
| 5 | Rate-limit values: links per visitor per hour on the form; requests per minute per key on the API. **Answered 2026-12-25, for the API:** 60 a minute for a key holder's key and the admin key, 600 for the web app's key. **Answered 2026-12-26, for the form:** 20 links an hour per visitor. While Redis is down the form works without this limit | Aniki | Done |
| 6 | T15 asks for a strict Content-Security-Policy. The one sent since [[URL-109]] allows inline scripts and styles (`'unsafe-inline'`): Next.js writes inline scripts into the pages it prerenders, and without that the page never becomes interactive (tried on 2026-12-26, also with Next.js's experimental subresource integrity). The stricter way is a nonce per response, which needs every page rendered per request and does not work with Cache Components, on in the web app (Next.js 16.5.3's own guide, *Content Security Policy*, read 2026-12-25). Accept this policy, or turn Cache Components off and use nonces? | Aniki | [[URL-114]] |
| 7 | The redirect's lookups and the form's link creations share the web app key's 600 calls a minute. A flood of more than 600 different unknown codes a minute would make the form answer "too many links" and links that are not in Redis answer "try again"; links in Redis keep working. Give lookups a limit of their own, or count on the firewall rule? **Answered 2026-12-28:** a limit of their own, needed now that every redirect asks the API ([[URL-ADR-011 - The web app reaches Redis only through the API\|ADR-011]]). Its value, 6,000 a minute, was chosen by Claude and is Aniki's to accept or change | Aniki | Done |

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
