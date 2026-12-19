---
type: design-doc
project: "[[QR Platform]]"
doc: DD-007
status: in-review
version: 1.1
owner: Aniki
created: 2026-11-04
updated: 2026-12-19
tags: [qr-platform, design-doc]
---
# QR Platform - DD-007 Trust and Safety

| | |
| --- | --- |
| **Status** | In review |
| **Author** | Aniki |
| **Reviewers** | Wanted: one experienced .NET or SRE reviewer outside the project |
| **Implements** | FR-070–FR-074 in [[QR Platform - PRD]]; [[QR-ADR-006 - Limits on creation never on scans\|ADR-006]], [[QR-ADR-011 - Automatic abuse thresholds\|ADR-011]] |
| **Related** | [[QR Platform - Decision Log\|Decisions]] · [[QR Platform - Glossary\|Glossary]] |

## 1. Context and scope

Free dynamic codes and hosted pages on a short domain are exactly what phishers, scammers and spammers look for: a trusted-looking link they can repoint after a filter has checked it. If abuse gets ahead of us, browsers, email providers and messaging apps start blocking `SHORT_DOMAIN`, and **every legitimate printed code breaks at once**. That makes abuse the platform's top existential risk ([[QR Platform - Risk Register]]). This design covers prevention, detection, enforcement, reporting, appeals and domain reputation, run by automated rules because there is one operator.

## 2. Goals and non-goals

**Goals**
- Keep codes blocked for abuse below 0.5% of codes created, and `SHORT_DOMAIN` off major blocklists.
- Stop known-bad destinations at save time; catch repointing to bad destinations within minutes.
- Never punish legitimate users' existing codes for platform-level limits; act on the abusive code or account.
- Every enforcement is explainable to the affected user and appealable.

**Non-goals**
- Content moderation of what destinations say (we judge safety: phishing, malware, scams, illegal content, not opinions).
- Manual review of every new account.

## 3. Threat taxonomy

| Abuse | Example | Primary controls |
| --- | --- | --- |
| Phishing | Code on a fake parking meter sticker leading to a card-capture page ("quishing") | Reputation checks on save and re-check; reports; warning page |
| Malware | Destination serving an APK or drive-by download | Reputation checks; file-extension signals on destinations |
| Bait and switch | Benign destination at creation, repointed later | Every edit re-checked; edit-rate limits; higher scrutiny for young accounts |
| Spam and SEO farms | Thousands of codes or pages pointing to spam | Creation limits by trust level; duplicate-destination detection |
| Hosted harmful content | Link-in-bio page impersonating a bank or carrying illegal images | Page content checks (links inside pages checked like destinations), reports, image hash scanning (§4.6) |
| Platform resource abuse | Bots hammering creation or the API | Rate limits, CAPTCHA on sign-up, email confirmation |
| Report abuse | Mass false reports against a competitor's code | Reports weighted by reporter signals; blocking by reports alone needs a threshold plus a check |

## 4. Design

### 4.1 Prevention: trust levels

| Level | Who | Allowances (starting values, all configuration) |
| --- | --- | --- |
| T0 Unconfirmed | Email not confirmed | Static library only; no dynamic codes or pages |
| T1 New | Confirmed, account < 7 days | 20 dynamic codes created/day, 3 pages, 50 destination edits/day |
| T2 Established | ≥ 7 days and no enforcement | 200 codes/day, 20 pages, 100 edits/hour |
| T3 Trusted | ≥ 90 days, codes with sustained real scans, no enforcement | Higher limits on request or automatically |
| R Restricted | Under review | Creation and edits paused; existing clean codes keep working |

### 4.2 Fair-use rules

Where this table and the trust levels in §4.1 both set a value, the trust level wins; the values below apply to T2 accounts.

Implements [[QR-ADR-006 - Limits on creation never on scans|ADR-006]] and [[QR-ADR-011 - Automatic abuse thresholds|ADR-011]]. All numbers live in the `FairUse` configuration section; the values below are starting points to tune.

| Rule | Starting value |
| --- | --- |
| Dynamic codes created per day, account younger than 7 days | 20 |
| Dynamic codes created per day, established account | 200 |
| Active dynamic codes per workspace (soft, raised on request or automatically with account age) | 1,000 |
| Destination edits per hour | 100 |
| Pages per workspace | 20 |
| Upload size / storage per workspace | 10 MB per file / 500 MB |
| Browser bulk batch | 5,000 rows |
| Redirect traffic | Never limited per code; Nginx and the redirect host limit per IP only for abusive rates (e.g. above 50 requests per second from one IP) |

**URL safety:** destinations are checked when saved (2-second timeout; if the checker is unavailable, the save succeeds and the check is queued), re-checked every 7 days and on sudden scan spikes. The worker keeps Google Safe Browsing's local hash-prefix lists, refreshed through the free Update API, and checks URLs against them locally. When it asks Google to confirm a prefix match, it sends only the hashed prefix, never the full destination URL ([[QR Platform - Data Protection Impact Assessment|DPIA]] §4). The free API is limited to non-commercial use; a donation-funded free platform should qualify, but confirm, and keep Google Web Risk as the fallback behind the same `IUrlReputationService` interface.

**Auto-flags:** several unsafe destinations from one account, the same destination across many new accounts, bursts of creation at the limit, many reports on one code. Effects: creation paused for the account, flagged destinations moved to the warning page, admin queue entry. Clean existing codes keep working.

### 4.3 Detection signals

| Signal | Source | Weight |
| --- | --- | --- |
| Destination on Safe Browsing / Web Risk lists | Reputation provider | Decisive: block code |
| Newly registered destination domain (< 30 days) | Domain age lookup (cached) | Medium |
| Destination shares a domain with blocked codes | Internal | High |
| Same destination across many new accounts | Internal | High |
| Lookalike of a known brand in destination or page text (e.g. bank names with `login`) | Keyword lists per market (EN/FR, Mobile Money operators, banks in Cameroon, Nigeria…) | Medium |
| Burst of edits right after scans start | Internal | Medium |
| Reports from distinct reporters | Report endpoint | Medium, rising with count |
| Scan spike from many countries on a young account | Analytics aggregates | Low (alone) |

Signals combine into a risk score per code and per account; thresholds in configuration decide the action. Every decision records which signals fired.

### 4.4 Enforcement ladder

| Step | Trigger | Effect on scanners | Effect on owner |
| --- | --- | --- | --- |
| 1 Flag | Score above review threshold | None | None (queued for operator) |
| 2 Warn | Medium-high score, or several reports | Warning interstitial with "Continue anyway" (route mode 2 with the safety-warning flag; the choice sets a cookie scoped to the code and route version, DD-002 §4.2) | Notified, can appeal |
| 3 Block code | Decisive signal or high score | Warning page, no link to the destination | Notified with reason, can appeal |
| 4 Restrict account | Several blocked codes, or coordinated abuse | Account's clean codes keep working | Creation and edits paused |
| 5 Suspend account | Confirmed malicious account | All its codes show the warning page | Notified; data deleted after the appeal window |

### 4.5 Reporting and appeals

- Every system page, interstitial and link-in-bio page has a **Report** link: reason, optional details, CAPTCHA. No account needed.
- The operator queue groups reports by code, shows signals, and offers block (state `blocked`), warn (mode 2 with the safety-warning flag) or clear (back to the normal mode). Blocking takes effect within one minute (route state change).
- Owners appeal from the dashboard; the operator answers within 7 days. Automated blocks from reputation lists are lifted automatically when a re-check comes back clean twice in 24 hours.
- Legal requests (court orders, law enforcement) are logged and handled manually; a public transparency count is published yearly.

### 4.6 Hosted content

- Links inside link-in-bio pages are checked like destinations.
- Uploaded images are re-encoded and served from `SHORT_DOMAIN`; image hash scanning for known child sexual abuse material is enabled through Cloudflare's CSAM Scanning Tool (availability and terms to confirm in M2), with matches blocked and reported as the law requires.

### 4.7 Domain reputation monitoring

Daily job checks `SHORT_DOMAIN` against Google Safe Browsing status, major DNS blocklists and email blocklists; any listing pages the operator as SEV-2 ([[QR Platform - RB-003 Abuse Surge or Domain Blocklisted|RB-003]]).

## 5. Alternatives considered

| Decision | Options | Choice and reason |
| --- | --- | --- |
| Review model | Manual review of new accounts; fully automated rules with an appeal queue | **Automated + queue** ([[QR-ADR-011 - Automatic abuse thresholds\|ADR-011]]); manual review doesn't scale for one operator |
| Gate on dynamic codes | None; email confirmation; phone verification | **Email confirmation.** Phone verification adds cost and excludes users; email stops most automated abuse |
| Interstitial for every new account's codes | Yes; only when risky | **Only when risky.** A blanket interstitial hurts legitimate small businesses most |
| Reputation provider | Safe Browsing Lookup API (full URL sent; free, non-commercial terms); Safe Browsing Update API (hash-prefix lookups, local list); Web Risk (paid beyond free quota); open feeds (PhishTank, URLhaus) | **Safe Browsing Update API with hash-prefix lookups**, with open feeds as extra signals, behind `IUrlReputationService` so Web Risk can replace it: full destination URLs can contain personal data in query strings (DPIA §4) |
| Separate short domain | Same domain as the app; separate domain | **Separate** ([[QR-ADR-015 - Separate short domain for redirects and user content\|ADR-015]]): if it is ever blocklisted, the website, dashboard and email keep working |

## 6. Cross-cutting concerns

| Concern | Approach |
| --- | --- |
| Fairness | Reasons always shown; appeals; automatic unblock on clean re-checks |
| Privacy | Reports store the reporter's message and a one-day hash, not their IP |
| Reliability | Safety checks never sit on the redirect path; the redirect only reads a state |
| Metrics | Abuse rate, reports per 10,000 scans, time to block after first report, appeal overturn rate — reviewed weekly |

## 7. Testing and rollout

Rule engine unit tests with recorded signal fixtures; integration tests for block → warning page within one minute; a red-team exercise before M2 launch (create, repoint and report test codes using the Safe Browsing test URLs).

## 8. Open questions

| # | Question | Status |
| --- | --- | --- |
| 1 | Safe Browsing terms for this use | Open (PRD Q3); the API method is decided: hash-prefix Update API (§4.2) |
| 2 | Brand keyword lists per market: who maintains them? | Operator, quarterly |
| 3 | Cloudflare CSAM tool availability on our plan | Confirm in M2 |

## 9. Change log

| Version | Date | Change |
| --- | --- | --- |
| 1.0 | 2026-11-04 | New design doc; absorbs TAS §13 (archived) |
| 1.1 | 2026-12-19 | Mapped Warn to route mode 2 with the safety-warning flag; chose hash-prefix Safe Browsing Update API; clarified operator warn and clear |
