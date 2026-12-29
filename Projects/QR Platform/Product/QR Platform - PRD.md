---
type: prd
project: "[[QR Platform]]"
status: in-review
version: 3.2
owner: Aniki
created: 2026-11-04
updated: 2026-12-29
supersedes: "Specification v2.3 (archived)"
tags: [qr-platform, product, prd]
---
# QR Platform - PRD

| | |
| --- | --- |
| **Status** | In review |
| **Owner** | Aniki |
| **Scope** | Milestones M1 (public tools) and M2 (accounts, dynamic codes, link-in-bio). Later milestones are summarized in [[QR Platform - Capability Map]] |
| **Upstream** | [[QR Platform - PRFAQ]] |
| **Downstream** | Design docs [[QR Platform - DD-001 System Architecture\|DD-001]]–[[QR Platform - DD-007 Trust and Safety\|DD-007]] · [[QR Platform - Backlog]] |
| **Supersedes** | Specification v2.1–v2.3 (in `Archive/QR Platform v1`) |

---

## 1. Problem

Dynamic QR codes, the kind whose destination can change after printing, are sold on subscription. Once a trial or plan ends, printed codes stop working until the owner pays. Logos, analytics, bulk creation and APIs are paywalled too. Prices are set for North American and European budgets, so small businesses, creators and organizations in Africa and other price-sensitive markets either pay a disproportionate share of their income or live with codes they can't change. The founder paid about $30 per month from Cameroon to keep a single social-links code alive.

The cost of the underlying service doesn't justify this: a redirect is a cache lookup, and generation can run entirely in the user's browser.

## 2. Goals and non-goals

### Goals
1. **G1 — Permanence:** a dynamic code keeps working for as long as its owner wants it, independent of any plan, limit or payment.
2. **G2 — Completeness for free:** the features people pay for elsewhere (dynamic codes, design, analytics, link-in-bio) are free for everyone, with no tiers.
3. **G3 — Built for constrained conditions:** fast on mid-range Android phones and slow mobile networks, in English and French.
4. **G4 — Trustworthy:** safe for scanners (abuse kept low), private by default, honest about money.
5. **G5 — Sustainable:** runs on donations by keeping the cost per scan very low and publishing finances.

### Non-goals (for M1–M2)
- Paid plans, advertising, or selling data — never.
- Teams, bulk creation, custom domains, API, barcodes (later milestones).
- Native mobile apps (a responsive web app and PWA first).
- Payment processing of any kind, including for donations.
- Precise location or third-party pixels (opt-in, M3).

## 3. Users

| Persona | Who | Needs | Constraints |
| --- | --- | --- | --- |
| **P1 Small business owner** ("Mama Ngono", runs a restaurant in Bonabéri) | Restaurants, shops, salons, market vendors | Menu or WhatsApp link on tables and posters that she can change herself; to know whether people scan | Mid-range Android, intermittent 3G/4G, limited time, French-speaking, very price-sensitive |
| **P2 Creator or freelancer** ("Kevin", designer and musician) | Shares several links: portfolio, socials, music | One code and one page with all his links, looking good | Mobile-first, design-conscious, English or French |
| **P3 Organizer** (event or NGO coordinator) | Events, campaigns, community programs | Codes on flyers and badges that can be updated after printing; scan counts to report | Prints in bulk later; reports to funders |
| **P4 Scanner** (anyone scanning a code) | The people who scan codes | Fast, safe, no surprises | Often on slow networks; never asked to create an account |
| **P5 Developer** (later) | Integrates QR generation | API, SDKs | Out of scope until M5 |

P1 is the primary persona: if the product works for her, it works for P2 and P3.

## 4. Key user journeys

| ID | Journey | Persona | Milestone |
| --- | --- | --- | --- |
| J1 | Create, design and download a static code without an account, on a phone, in under a minute | P1, P2 | M1 |
| J2 | Scan a code with the browser camera and see where it leads before opening | P4 | M1 |
| J3 | Sign up, create a dynamic code for a menu link, design it, print it | P1 | M2 |
| J4 | Change the menu link months later without reprinting; see scans by day | P1 | M2 |
| J5 | Build a link-in-bio page, publish it, get its QR code, see link clicks | P2 | M2 |
| J6 | Scan a dynamic code and reach the destination quickly, or a clear, safe page if it is paused, expired, deleted or unsafe | P4 | M2 |
| J7 | Export everything, then delete the account | P1, P2 | M2 |

```mermaid
journey
  title J3 + J4: Mama Ngono's menu code
  section Create (M2)
    Find the site from a search: 4: P1
    Sign up with Google: 4: P1
    Create dynamic code for menu link: 5: P1
    Add logo and frame "Menu": 5: P1
    Download and print table stickers: 5: P1
  section Months later
    Menu changes: 3: P1
    Edit destination from her phone: 5: P1
    Customers scan, see new menu: 5: P1, P4
    Checks scans per day: 4: P1
```

## 5. Functional requirements

Priority uses MoSCoW within the milestone: **Must** (milestone doesn't ship without it), **Should** (expected, can slip one release), **Could**. Each requirement is traced to stories in [[QR Platform - Backlog]].

### 5.1 Public tools (M1)

| ID | Requirement | Priority |
| --- | --- | --- |
| FR-001 | Visitors can generate static codes for URL, text, Wi-Fi, contact (vCard), email, phone, SMS, WhatsApp and location, without an account | Must |
| FR-002 | Content is validated as the user types, with clear errors in the user's language | Must |
| FR-003 | Colors: solid, gradient, transparent background | Must |
| FR-004 | Module shapes and corner (eye) shapes and colors | Must |
| FR-005 | Logo in the center; error correction adjusts automatically | Must |
| FR-006 | Frames with editable call-to-action text | Should |
| FR-007 | Every design is checked for scannability; failing designs show why and need explicit confirmation to download | Must |
| FR-008 | Download as PNG (chosen size) and SVG | Must |
| FR-009 | Scan codes with the camera or from an image | Must |
| FR-010 | Scanned content is shown in full (including the whole URL) before anything is opened | Must |
| FR-011 | Inspect a code made elsewhere: type, version, error correction, parsed fields, problems | Could |
| FR-012 | All public pages and tools in English and French | Must |
| FR-013 | Support page with external donation links | Must |
| FR-014 | Monthly costs and donations page | Should |
| FR-015 | Privacy policy and terms of use | Must |
| FR-016 | Anonymous tool usage counting without identifiers or cookies | Should |

### 5.2 Accounts and workspaces (M2)

| ID | Requirement | Priority |
| --- | --- | --- |
| FR-020 | Register and sign in with email and password, with email confirmation and password reset | Must |
| FR-021 | Sign in with Google | Should |
| FR-022 | Two-factor authentication (authenticator app) with recovery codes | Should |
| FR-023 | Every user has a private workspace; nothing in one workspace is visible to another | Must |

### 5.3 Code library (M2)

| ID | Requirement | Priority |
| --- | --- | --- |
| FR-030 | Save codes with their design, a name and notes | Must |
| FR-031 | Organize codes in folders; search and filter by name, type, status | Must |
| FR-032 | Change the design of a saved code without changing what it encodes | Should |

### 5.4 Dynamic codes (M2)

| ID | Requirement | Priority |
| --- | --- | --- |
| FR-040 | Create dynamic codes whose encoded content is a short link | Must |
| FR-041 | Change a dynamic code's destination; the next scan uses the new one | Must |
| FR-042 | See the history of destinations and restore a previous one | Should |
| FR-043 | Pause and resume a code | Must |
| FR-044 | Schedule start and expiry; optional scan limit chosen by the owner; optional custom fallback page | Should |
| FR-045 | Paused, expired, deleted, blocked and unknown codes show a clear page instead of an error | Must |
| FR-046 | A short link, once issued, is never given to anyone else | Must |

### 5.5 Link-in-bio pages (M2)

| ID | Requirement | Priority |
| --- | --- | --- |
| FR-050 | Create a page with photo, title, bio, links and social icons, from a choice of themes | Must |
| FR-051 | Edit a draft, preview it exactly as published, then publish | Must |
| FR-052 | Each page has a short link and a QR code designed with the same tools | Must |

### 5.6 Analytics (M2)

| ID | Requirement | Priority |
| --- | --- | --- |
| FR-060 | Per code: scans over time, distinct visitors per day, country, device type, OS, browser | Must |
| FR-061 | Per page: views and clicks per link | Should |
| FR-062 | Export analytics as CSV | Should |

### 5.7 Trust and safety (M2)

| ID | Requirement | Priority |
| --- | --- | --- |
| FR-070 | Destinations are checked against phishing and malware lists when saved and regularly afterwards; unsafe ones show a warning page | Must |
| FR-071 | Anyone can report a code or page | Must |
| FR-072 | The operator can review reports and block or clear a code | Must |
| FR-073 | Fair-use limits apply to creating and editing, never to scans; reaching a limit is explained and never affects existing codes | Must |
| FR-074 | The scanner checks a link's reputation before offering to open it | Could |

### 5.8 Data rights (M2)

| ID | Requirement | Priority |
| --- | --- | --- |
| FR-080 | Export all of one's data (codes, history, pages, analytics, images) | Must |
| FR-081 | Delete one's account: warning with the number of active codes and pages, export offered, everything deleted, codes show a neutral page afterwards | Must |

## 6. Non-functional requirements

| ID | Category | Requirement | Verified by |
| --- | --- | --- | --- |
| NFR-001 | Availability | Redirects meet their SLO: 99.9% of valid requests succeed per 30 days | [[QR Platform - SLOs and Error Budgets]] |
| NFR-002 | Latency | Redirect p95 < 20 ms and p99 < 100 ms at the origin on cache hits | Load test (k6), Nginx logs |
| NFR-003 | Resilience | Redirects continue during API, website or worker outages; recently scanned codes continue during database or cache outages | Failure-injection tests |
| NFR-004 | Performance | Generator page: ≤ 200 KB JavaScript on first load; LCP ≤ 2.5 s on a mid-range Android over 4G | Lighthouse CI, real-device test |
| NFR-005 | Performance | Link-in-bio pages ≤ 50 KB excluding images, no JavaScript by default | CI page-weight check |
| NFR-006 | Privacy | No raw IP address stored; raw scan events kept ≤ 30 days; no third-party trackers on platform pages | [[QR Platform - Data Protection Impact Assessment]] |
| NFR-007 | Accessibility | WCAG 2.2 AA for public tools, pages' default themes and dashboard | axe in CI, manual screen-reader pass |
| NFR-008 | Localization | 100% of user-facing text in English and French | Build fails on missing keys |
| NFR-009 | Security | Authentication and session management meet OWASP ASVS 5.0 Level 2; user-generated content served from a separate site | [[QR Platform - Threat Model]] |
| NFR-010 | Durability | Data loss ≤ 24 hours (RPO); service restored within 4 hours (RTO) after total server loss | Monthly restore drill |
| NFR-011 | Cost | Infrastructure cost per million scans measured monthly and published | Costs page |
| NFR-012 | Compatibility | Latest two versions of Chrome, Safari (iOS), Firefox, Samsung Internet; Chrome on Android 9+ | Playwright, device checks |

## 7. Success metrics

Every metric is computed from aggregate counts the platform already needs; none requires tracking individuals.

| Type | Metric | Definition | Source |
| --- | --- | --- | --- |
| **North star** | Live codes | Dynamic codes and pages with ≥ 1 scan or view in the trailing 7 days | `analytics.scan_daily` |
| Input | Tool completion rate | Downloads ÷ generator sessions, per day | Usage counters |
| Input | Sign-up rate | New accounts ÷ generator sessions, per week (aggregate ratio) | Accounts, usage counters |
| Input | Activation | Share of new accounts whose first dynamic code or page is scanned within 7 days | Accounts, scans |
| Input | Creator retention | Share of accounts active (any edit or scan of their codes) in week 4 after sign-up | Accounts, scans |
| Guardrail | Redirect SLO attainment | Per [[QR Platform - SLOs and Error Budgets]] | Nginx logs |
| Guardrail | Abuse rate | Codes blocked ÷ codes created, per week; reports per 10,000 scans | Safety module |
| Guardrail | Donation coverage | Donations ÷ infrastructure costs, rolling 3 months | Ledger |
| Guardrail | Page weight | p95 transferred bytes for generator and link-in-bio pages | Lighthouse CI |

**Targets:** baselines are measured during the first 4 weeks after M1; numeric targets for M2 are set then and recorded in [[QR Platform - Roadmap]]. Fixed from the start: abuse rate below 0.5% of codes created, and redirect SLO met every month.

## 8. Release scope

| Milestone | Delivers | Journeys |
| --- | --- | --- |
| M0 Foundations | Repositories, stacks, CI/CD, backups, monitoring | — |
| M1 Public tools | FR-001–FR-016 | J1, J2 |
| M2 Dynamic codes and pages | FR-020–FR-081 | J3–J7 |
| M3+ | See [[QR Platform - Capability Map]] | — |

## 9. Assumptions, constraints, dependencies

- **Constraints:** one developer working part-time; one VPS (4 vCPU, 8 GB, 145 GiB); brand and domains not chosen yet (configuration placeholders).
- **Dependencies:** Cloudflare (DNS, TLS, protection); a URL reputation provider (Google Safe Browsing, terms to confirm); external donation services (Buy Me a Coffee, Selar; payouts to Cameroon to confirm); an SMTP provider; Google OAuth.
- **Assumptions to validate:** see the PR/FAQ's riskiest assumptions and [[QR Platform - Risk Register]].

## 10. Open questions

| # | Question | Owner | Needed by |
| --- | --- | --- | --- |
| Q1 | Brand name and the two domains (three hostnames: `APP_DOMAIN`, `API_DOMAIN`, `SHORT_DOMAIN`) | Aniki | Before M1 launch |
| Q2 | Do Buy Me a Coffee and Selar pay out to Cameroon? | Aniki | Before M1 launch |
| Q3 | Google Safe Browsing terms for a donation-funded service, or budget for Web Risk | Aniki | Before M2 beta |
| Q4 | Legal structure for receiving donations; obligations under Cameroon's personal data law and the GDPR | Aniki | Before M2 launch |
| Q5 | Weekly hours available, to turn milestone sizes into dates | Aniki | Now |

## 11. Change log

| Version | Date | Change |
| --- | --- | --- |
| 3.0 | 2026-11-04 | Rewritten as a PRD with personas, journeys, traceable requirements and metrics; replaces Specification v2.3 |
| 3.1 | 2026-12-19 | NFR-009 uses OWASP ASVS 5.0; Q1 states two domains and three hostnames |
| 3.2 | 2026-12-29 | The server's disk is 145 GiB, not 200 GB (measured on the server). No requirement changed |
