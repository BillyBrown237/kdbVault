---
type: dpia
project: "[[URL Shortener]]"
status: draft
version: "0.17"
owner: Aniki
created: 2026-12-21
updated: 2026-12-29
tags: [url-shortener, dpia]
---
# URL Shortener - Data Protection Impact Assessment

|                |                                                                                                                                                                                                                                   |
| -------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Status**     | Draft; legal review needed before launch                                                                                                                                                                                          |
| **Owner**      | Aniki (controller)                                                                                                                                                                                                                |
| **Frameworks** | Cameroon's 2024 law on personal data protection (verify text and implementing decrees); EU GDPR as the design baseline because the service is public and reachable from the EU; other users' countries to verify                  |
| **Upstream**   | [[URL Shortener - Brief]] · [[URL-ADR-006 - Click records store coarse, non-identifying fields only\|ADR-006]] (click records) · [[URL-ADR-013 - Host version 1 on one VPS\|ADR-013]] (hosting) |

> Engineering assessment, not legal advice.

## 1. Processing overview

A public URL shortener. Anyone can create a short link with the web form, with no account. Anyone can follow a short link. Following a link that was created with an API key creates a click record of coarse fields only ([[URL-ADR-006 - Click records store coarse, non-identifying fields only|ADR-006]]). Following a link of the form creates none (Aniki, 2026-12-28). People and apps that Aniki gives an API key to, such as [[QR Platform]], create links and read statistics for their own links.

Everything runs on one VPS rented by Aniki: the web app and the redirects, the API, PostgreSQL and Redis ([[URL-ADR-013 - Host version 1 on one VPS|ADR-013]]).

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
| Destination URL and short code | Link creators; people named in the URL | Redirect | Legitimate interest | While the link exists; the short code is kept forever so it is never reused (NFR-004). The destination of a disabled link is kept (Aniki, 2026-12-28) | PostgreSQL and Redis (copy of active links) on the VPS; the backup | Aniki; the key holder for their own links |
| Click record: time, country, device type, browser, OS, referrer domain, bot flag | Visitors | Statistics for key holders (FR-004) | Legitimate interest | 12 months, then deleted by the API, once a day and each time it starts (Aniki, 2026-12-28; [[URL-107]]). The backup holds a deleted row longer (open question 7) | PostgreSQL on the VPS; the backup | Aniki; the key holder for their own links |
| Visitor IP address | Link creators, visitors | Rate limiting (NFR-008); the web app looks up the country from it, in a database in its own memory ([[URL-ADR-018 - Look up the country in the web app with DB-IP Lite\|ADR-018]]). DB-IP, which publishes the database, receives nothing about visitors; Nginx counts the requests of each address in its memory, against floods ([[URL-114]]) | Legitimate interest | Raw IP only while Nginx and the web app handle the request: the web app makes a salted hash of it, and only the hash goes to the API. The hash is in Redis until the rate-limit window ends, one hour after the first submission of a form. The form that creates links and the one that reports a link count apart ([[URL-113]], [[URL-115]]); never in the database, our logs or our traces | The VPS (processing, and the hash in Redis) | Nobody (automated) |
| Abuse report: the link, a reason chosen in a list, the time, and when it was dismissed ([[URL-115]]) | Nobody: it says nothing about who sent it, and there is no box to write in (Aniki, 2026-12-29) | Stop abusive links (FR-010) | Not personal data | No end date | PostgreSQL on the VPS; the backup | Aniki |
| Key holder's name and contact | API key holders | Issuing and revoking keys; abuse contact | Contract or legitimate interest | While the key is active | PostgreSQL on the VPS; the backup | Aniki |
| API key hash | API key holders | Authentication (FR-007) | Contract | Until the key is revoked | PostgreSQL on the VPS; the backup | Automated |
| Language chosen on the website: `en` or `fr`, in the cookie `NEXT_LOCALE` ([[URL-119]]) | Visitors who use the language switch | Keep the site in the language they chose | Not decided (open question 6) | One year, or until the visitor deletes it | The visitor's browser; the web app reads it with each request | Nobody (automated) |
| Request logs that may include IP addresses | All | Our Nginx writes none in its access log (NFR-007, [[URL-122]]). Its error log would, so it is turned down for the shortener ([[URL-114]]; to be copied to the server). The VPS provider's logs are its own | Providers' terms | Not checked | Each provider | Providers; Aniki through their dashboards |

## 4. Recipients and processors

| Party | Data | Purpose | Transfer notes |
| --- | --- | --- | --- |
| Contabo (VPS provider) | Everything stored: links, click records, key holders, key hashes; all request data in transit | Hosting | Region: European Union, as its panel says. Its blog says that its EU servers are in Lauterbourg, France ([Contabo](https://contabo.com/blog/contabo-eu-data-centers-latency-gdpr/)), not confirmed for this one. Contabo is our processor only once a data processing agreement is concluded in its customer portal; without one it assumes that no personal data of other people is processed ([terms](https://contabo.com/en/legal/terms-and-conditions/) of December 2025, read 2026-12-29). **To conclude before launch** (open question 2) |
| Backup storage (not chosen) | An encrypted copy of the database | Recovery (NFR-013) | Chosen in [[URL-123]] |
| Cloudflare (Turnstile) | IP address, TLS fingerprint, user agent, and the site the visitor is on ([privacy addendum](https://www.cloudflare.com/turnstile-privacy-policy/), read 2026-12-28), sent by the visitor's browser: its script loads with the page, and the check runs when the form is sent. Our server sends only the token | Bot protection on the form (NFR-011) | Cloudflare says Turnstile doesn't access, store or transmit form entries ([developers.cloudflare.com/turnstile](https://developers.cloudflare.com/turnstile/)); Cloudflare is our processor for the check, and a controller of its own when it uses the same signals to improve Turnstile. No cookie banner (Aniki, 2026-12-28); the doubt that stays is in the [[URL Shortener - Threat Model\|threat model]], open question 2. Where the data goes was not checked |
| Google (Safe Browsing) | 4-byte hash prefixes of destination URLs, never the full URL | Destination check (NFR-010) | Hash-prefix lookup chosen so full URLs, which may hold personal data, never leave the server |
| Tailscale (planned, with the admin dashboard) | About Aniki only: the account's name, the devices, their addresses, and when they connect to the dashboard. It cannot read the traffic, so it sees no link, report or key | The private network ([[URL-ADR-017 - Put the admin dashboard on a private network with Tailscale\|ADR-017]]) | It processes data in Canada, Germany, the United States and the United Kingdom ([privacy policy](https://tailscale.com/privacy-policy), read 2026-12-29). No data of visitors or key holders goes there |
| ntfy (built, not on the server yet, [[URL-131]]) | About visitors and key holders: nothing. How many reports arrived and for which reasons, never the link or its destination. It sees the address of our server, and Aniki's phone receives from it | Tell Aniki that a link was reported ([[URL-ADR-016 - Alert Aniki about abuse reports with ntfy\|ADR-016]]) | It keeps messages for 12 hours by default, up to 14 days in its database backups, and IP addresses in its logs. The iPhone app receives through Google's Firebase and Apple ([privacy](https://docs.ntfy.sh/privacy/), read 2026-12-29) |
| API clients such as [[QR Platform]] | Details and aggregated statistics of their own links only | Their own features | No raw click rows are shared ([[URL-ADR-007 - QR Platform uses the URL Shortener API and keeps a link mapping table\|ADR-007]]) |

## 5. Risks to individuals

| Risk | Likelihood | Severity | Mitigation | Residual |
| --- | --- | --- | --- | --- |
| A visitor is identified from click records | Low | Low | Coarse fields only, no IP address, user agent, city or visitor identifier (NFR-007); checked by review | Low |
| Personal data inside destination URLs is exposed | Medium | Medium | No public listing of links; only the owning key holder reads details; destinations are never logged | Low |
| Phishing or malware links harm visitors | Medium | High | Rate limit on the form (NFR-008); Aniki can block any link ([[URL-108]], built); anyone can report a link on the site ([[URL-115]], built); abuse contact on the site; [[URL Shortener - Threat Model\|threat model]] to fill before launch | Medium until the threat model is done |
| Providers' logs hold IP addresses beyond our control | Certain | Low | Our own code never logs IP addresses; choose regions; read each processor's terms | Low |
| Database breach | Low | Low | No direct identifiers in click rows; API keys stored as hashes; the database has no public port (NFR-014); backups encrypted (NFR-013); secrets only on the server | Low |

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
- the data processing agreement with Contabo concluded, in its customer portal
- each processor's region and terms checked
- a legal review of the obligations under Cameroon's 2024 law (for example, whether a declaration to the authority is needed)

## Open questions

| # | Question | Owner | Needed by |
| --- | --- | --- | --- |
| 1 | How long are raw click rows kept before they are deleted or reduced to daily totals? **Answered 2026-12-28:** 12 months, then deleted, with no totals kept | Aniki | Done |
| 2 | Which provider and region is the VPS in, and do its data processing terms fit? Before 2026-12-29 this question was about Vercel, Render, Aiven and Upstash. **Answered in part 2026-12-29:** Contabo, in the European Union (§4). Still open: conclude Contabo's data processing agreement and read it; find out what Contabo does with the data when the contract ends, which its terms were not found to say. Cloudflare is not part of this question: requests do not pass through it. It is used for Turnstile only (§4), and its terms are checked with the other processors' (§7) | Aniki | Before launch |
| 3 | When a link is disabled, is its destination erased (keeping only the reserved short code)? **Answered 2026-12-28:** no, it is kept, to show what an abusive link pointed to and so that re-enabling stays possible | Aniki | Done |
| 4 | Does Cameroon's 2024 law require a declaration for this processing? | Aniki | Before launch |
| 5 | When a person asks for the erasure of a destination that holds their personal data, how is it erased? Disabling keeps it, and no endpoint erases it | Aniki | Before launch |
| 6 | The language cookie holds no identifier. Is naming it in the privacy notice enough, as for Turnstile, and is one year right? What the law asks for such a cookie was not checked | Aniki | Before launch |
| 7 | How long are backups kept? A copy made on the last day of a click record's 12 months still holds it after its deletion. The privacy notice must say the total | Aniki | [[URL-123]] |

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
| 2026-12-29 | Version 1 moves to Aniki's VPS ([[URL-ADR-013 - Host version 1 on one VPS\|ADR-013]]): §1, §3 and §4 rewritten for one server behind Cloudflare; Vercel, Render, Aiven and Upstash removed. Cloudflare now sees all traffic. Open question 2 reworded, 7 added |
| 2026-12-29 | [[URL-115]]: abuse reports are stored, with nothing about who sent them (§3, §5). The hash of the visitor counts them for an hour, as for links |
| 2026-12-29 | The VPS provider is Contabo, in the European Union (Aniki): §4 filled in from its terms, and its data processing agreement added to what must be done before launch (§7). Open question 2 answered in part |
| 2026-12-29 | Cloudflare no longer sees the requests ([[URL-ADR-013 - Host version 1 on one VPS\|ADR-013]]): §1, §3 and §4 changed, open question 2 shorter. It stays a processor for Turnstile. The country will be looked up on the server. Tailscale added for the planned dashboard, with Aniki's own data only ([[URL-ADR-017 - Put the admin dashboard on a private network with Tailscale\|ADR-017]]) |
| 2026-12-29 | Open question 2 reworded: it still asked about Cloudflare as if every request passed through it. Cloudflare is used for Turnstile only; nothing else changes |
| 2026-12-29 | [[URL-114]]: where the country is looked up, the count per address in Nginx, and Nginx's error log (§3) |
| 2026-12-29 | [[URL-131]]: ntfy added to the recipients (§4). It gets no personal data of visitors or key holders |
