---
type: dpia
project: "[[URL Shortener]]"
status: draft
version: "0.10"
owner: Aniki
created: 2026-12-21
updated: 2026-12-28
tags: [url-shortener, dpia]
---
# URL Shortener - Data Protection Impact Assessment

|                |                                                                                                                                                                                                                                   |
| -------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Status**     | Draft; legal review needed before launch                                                                                                                                                                                          |
| **Owner**      | Aniki (controller)                                                                                                                                                                                                                |
| **Frameworks** | Cameroon's 2024 law on personal data protection (verify text and implementing decrees); EU GDPR as the design baseline because the service is public and reachable from the EU; other users' countries to verify                  |
| **Upstream**   | [[URL Shortener - Brief]] · [[URL-ADR-006 - Click records store coarse, non-identifying fields only\|ADR-006]] (click records) · [[URL-ADR-008 - Host version 1 for free on Vercel, Render, Aiven and Upstash\|ADR-008]] (hosting) |

> Engineering assessment, not legal advice.

## 1. Processing overview

A public URL shortener. Anyone can create a short link with the web form, with no account. Anyone can follow a short link. Following a link that was created with an API key creates a click record of coarse fields only ([[URL-ADR-006 - Click records store coarse, non-identifying fields only|ADR-006]]). Following a link of the form creates none (Aniki, 2026-12-28). People and apps that Aniki gives an API key to, such as [[QR Platform]], create links and read statistics for their own links.

The web app and the redirects run on Vercel, the API on Render, PostgreSQL on Aiven, and Redis on Upstash ([[URL-ADR-008 - Host version 1 for free on Vercel, Render, Aiven and Upstash|ADR-008]]).

## 2. Data subjects

| Subject | Relationship |
| --- | --- |
| Link creators | Anonymous visitors who use the form |
| Visitors | People who open a short link |
| API key holders | People or apps Aniki issues a key to |
| People named in destination URLs | A URL can contain personal data (an email address in a query string, a profile page) |

## 3. Data inventory

| Data | Subject | Purpose | Lawful basis | Retention | Stored where | Access |
| --- | --- | --- | --- | --- | --- | --- |
| Destination URL and short code | Link creators; people named in the URL | Redirect | Legitimate interest | While the link exists; the short code is kept forever so it is never reused (NFR-004). The destination of a disabled link is kept (Aniki, 2026-12-28) | Aiven; Upstash (copy of active links) | Aniki; the key holder for their own links |
| Click record: time, country, device type, browser, OS, referrer domain, bot flag | Visitors | Statistics for key holders (FR-004) | Legitimate interest | 12 months, then deleted by the API, once a day and each time it starts (Aniki, 2026-12-28; [[URL-107]]). Aiven's backup may hold a deleted row longer: how long it is kept is not stated ([[URL Shortener - Threat Model\|threat model]], open question 3) | Aiven | Aniki; the key holder for their own links |
| Visitor IP address | Link creators, visitors | Rate limiting (NFR-008); Vercel derives the country from it | Legitimate interest | Raw IP only while Vercel handles the request: the web app makes a salted hash of it, and only the hash goes to the API. The hash is in Upstash until the rate-limit window ends, one hour after the first submission of the form ([[URL-113]]); never in the database, our logs or our traces | Vercel (processing); Render (hash, in transit); Upstash (hash) | Nobody (automated) |
| Key holder's name and contact | API key holders | Issuing and revoking keys; abuse contact | Contract or legitimate interest | While the key is active | Aiven | Aniki |
| API key hash | API key holders | Authentication (FR-007) | Contract | Until the key is revoked | Aiven | Automated |
| Language chosen on the website: `en` or `fr`, in the cookie `NEXT_LOCALE` ([[URL-119]]) | Visitors who use the language switch | Keep the site in the language they chose | Not decided (open question 6) | One year, or until the visitor deletes it | The visitor's browser; Vercel reads it with each request | Nobody (automated) |
| Hosting providers' request logs (may include IP addresses) | All | Operated by the providers | Providers' terms | Vercel Hobby runtime logs are kept 1 hour ([vercel.com/docs/plans/hobby](https://vercel.com/docs/plans/hobby)); others not checked | Each provider | Providers; Aniki through their dashboards |

## 4. Recipients and processors

| Party | Data | Purpose | Transfer notes |
| --- | --- | --- | --- |
| Vercel | All request data, including IP address and user agent while a request is handled | Web app and redirects | Region and data processing terms not checked (open question 2) |
| Render | Link data, click records and salted IP hashes in transit, key hashes | API | Region and terms not checked |
| Aiven | Links, click records, key holders, key hashes | Database | Aiven says it "is based in Finland", and its terms are under Finnish law. Its data processing addendum is part of the terms accepted at sign-up, and uses Standard Contractual Clauses when hosting is outside the EEA. The cloud and region of a free service are not stated, and Aiven may change them (open question 2). [Terms](https://aiven.io/terms) and [addendum](https://aiven.io/dpa) read 2026-12-22 |
| Upstash | Active links, salted IP hashes | Cache and rate limiting | Region chosen at database creation; terms not checked |
| Cloudflare (Turnstile) | IP address, TLS fingerprint, user agent, and the site the visitor is on ([privacy addendum](https://www.cloudflare.com/turnstile-privacy-policy/), read 2026-12-28), sent by the visitor's browser: its script loads with the page, and the check runs when the form is sent. Our server sends only the token | Bot protection on the form (NFR-011) | Cloudflare says Turnstile doesn't access, store or transmit form entries ([developers.cloudflare.com/turnstile](https://developers.cloudflare.com/turnstile/)); Cloudflare is our processor for the check, and a controller of its own when it uses the same signals to improve Turnstile. No cookie banner (Aniki, 2026-12-28); the doubt that stays is in the [[URL Shortener - Threat Model\|threat model]], open question 2. Where the data goes was not checked |
| Google (Safe Browsing) | 4-byte hash prefixes of destination URLs, never the full URL | Destination check (NFR-010) | Hash-prefix lookup chosen so full URLs, which may hold personal data, never leave the server |
| API clients such as [[QR Platform]] | Details and aggregated statistics of their own links only | Their own features | No raw click rows are shared ([[URL-ADR-007 - QR Platform uses the URL Shortener API and keeps a link mapping table\|ADR-007]]) |

## 5. Risks to individuals

| Risk | Likelihood | Severity | Mitigation | Residual |
| --- | --- | --- | --- | --- |
| A visitor is identified from click records | Low | Low | Coarse fields only, no IP address, user agent, city or visitor identifier (NFR-007); checked by review | Low |
| Personal data inside destination URLs is exposed | Medium | Medium | No public listing of links; only the owning key holder reads details; destinations are never logged | Low |
| Phishing or malware links harm visitors | Medium | High | Rate limit on the form (NFR-008); Aniki can block any link ([[URL-108]], built); abuse contact on the site; [[URL Shortener - Threat Model\|threat model]] to fill before launch | Medium until the threat model is done |
| Providers' logs hold IP addresses beyond our control | Certain | Low | Our own code never logs IP addresses; choose regions; read each processor's terms | Low |
| Database breach | Low | Low | No direct identifiers in click rows; API keys stored as hashes; secrets only in hosts' settings | Low |

## 6. Data subject rights

| Right | How |
| --- | --- |
| Access and portability | Click records hold no identifier, so they cannot be found per person; the privacy notice says so. Key holders get their own data through the API |
| Erasure | Anyone can ask, through the abuse and privacy contact, for a link to be disabled. That keeps its destination: how it is erased is open question 5. Key holders' contact details are deleted when their key is revoked |
| Objection | The privacy notice explains the click record and how to object |

## 7. Conclusion

Residual risk is low for privacy if [[URL-ADR-006 - Click records store coarse, non-identifying fields only|ADR-006]] holds. It is medium for abuse until the threat model is written.

Before version 1 goes public:
- a privacy notice and an abuse contact on the web page; the notice explains the click record and its 12 months, and Turnstile and links to Cloudflare's privacy addendum
- each processor's region and terms checked
- a legal review of the obligations under Cameroon's 2024 law (for example, whether a declaration to the authority is needed)

## Open questions

| # | Question | Owner | Needed by |
| --- | --- | --- | --- |
| 1 | How long are raw click rows kept before they are deleted or reduced to daily totals? **Answered 2026-12-28:** 12 months, then deleted, with no totals kept | Aniki | Done |
| 2 | Which regions for Vercel functions, Render, Aiven and Upstash; do their data processing terms fit? Aiven's pages don't say where a free service runs, so note the cloud and region shown when it is created | Aniki | [[URL-110]] |
| 3 | When a link is disabled, is its destination erased (keeping only the reserved short code)? **Answered 2026-12-28:** no, it is kept, to show what an abusive link pointed to and so that re-enabling stays possible | Aniki | Done |
| 4 | Does Cameroon's 2024 law require a declaration for this processing? | Aniki | Before launch |
| 5 | When a person asks for the erasure of a destination that holds their personal data, how is it erased? Disabling keeps it, and no endpoint erases it | Aniki | Before launch |
| 6 | The language cookie holds no identifier. Is naming it in the privacy notice enough, as for Turnstile, and is one year right? What the law asks for such a cookie was not checked | Aniki | Before launch |

## 8. Review log

| Date | Change |
| --- | --- |
| 2026-12-21 | First draft (template) |
| 2026-12-21 | Added Cloudflare Turnstile and Google Safe Browsing as recipients, from the [[URL Shortener - Threat Model\|threat model]] |
| 2026-12-21 | Filled from [[URL-ADR-006 - Click records store coarse, non-identifying fields only\|ADR-006]] and [[URL-ADR-004 - Host version 1 for free on Vercel, Render, Neon and Upstash\|ADR-004]]; open questions added |
| 2026-12-22 | Database processor changed from Neon to Aiven ([[URL-ADR-008 - Host version 1 for free on Vercel, Render, Aiven and Upstash\|ADR-008]]); Aiven's terms and data processing addendum read |
| 2026-12-26 | The visitor's IP address: the rate-limit window is one hour, as built in [[URL-113]] |
| 2026-12-28 | Turnstile is built ([[URL-117]]): what Cloudflare gets, its two roles, and what the privacy notice must say about it |
| 2026-12-28 | The API counts the links of each visitor, no longer the web app ([[URL-ADR-011 - The web app reaches Redis only through the API\|ADR-011]]): the salted hash of the address passes through Render. The address itself still never leaves Vercel |
| 2026-12-28 | [[URL-108]]: a disabled link keeps its destination (§3, §6). Open question 3 answered, 5 added |
| 2026-12-28 | [[URL-119]]: a cookie keeps the language a visitor chose (§3). Open question 6 added |
| 2026-12-28 | [[URL-107]]: clicks are recorded, for links created with an API key only, and deleted after 12 months (§1, §3, §7). Open question 1 answered |
