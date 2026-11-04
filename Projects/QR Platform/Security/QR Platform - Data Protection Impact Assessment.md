---
type: dpia
project: "[[QR Platform]]"
status: draft
version: 1.0
owner: Aniki
created: 2026-11-04
updated: 2026-11-04
tags: [qr-platform, privacy, dpia]
---
# QR Platform - Data Protection Impact Assessment

| | |
| --- | --- |
| **Status** | Draft; legal review needed before M2 launch (PRD Q4) |
| **Owner** | Aniki (controller) |
| **Implements** | NFR-006 in [[QR Platform - PRD]]; [[QR-ADR-009 - Privacy-first analytics with opt-in tracking\|ADR-009]] |
| **Frameworks** | Cameroon's 2024 law on personal data protection (verify text and implementing decrees); EU GDPR as the design baseline because the site is in English and French and reachable from the EU; other African laws (e.g. Nigeria's NDPA 2023) to check as markets grow |

> This is an engineering assessment, not legal advice. It describes what the system does with personal data so a qualified reviewer can confirm the legal analysis.

## 1. Processing overview

The platform offers free QR tools (no personal data), accounts that save codes and pages, dynamic codes whose scans are counted, and reports of abusive codes. Donations are handled entirely by external services and are out of scope except for the totals published on the costs page.

## 2. Data subjects

| Subject | Relationship |
| --- | --- |
| Users | Created an account; agreed to the terms |
| Scanners | Scanned a code; no relationship with the platform and usually unaware of it |
| Reporters | Reported a code |
| Page visitors | Opened a link-in-bio page |

## 3. Data inventory

| Data | Subject | Purpose | Lawful basis (GDPR terms) | Retention | Stored where | Access |
| --- | --- | --- | --- | --- | --- | --- |
| Email, password hash, display name | User | Account | Contract | Until account deletion | PostgreSQL `accounts` | User; operator for support |
| Google account id and email | User (if used) | Sign-in | Contract | Until deletion | `accounts` | Same |
| Session and security events (time, browser family, coarse country) | User | Security | Legitimate interest | 90 days | Audit log | Operator |
| Codes, destinations, history, page content, uploaded images | User | Service | Contract | Until the user deletes them | `codes`, `pages`, files | User; operator for abuse review |
| Scan event (time, short ID, country, device/OS/browser category, referrer host, daily visitor hash) | Scanner | Owner analytics | Legitimate interest of owner and platform; no raw IP stored | 30 days raw | `analytics.scan_events` | Aggregates only, to the owner |
| Daily aggregates | Scanner (aggregate) | Owner analytics, platform metrics | Not personal once aggregated (verify) | Life of the code | `analytics.scan_daily` | Owner |
| Precise location, third-party pixels (opt-in, M3) | Scanner | Owner's analytics or marketing | Consent of the scanner; owner is controller for pixel data | 30 days (location) | `scan_events`; pixel data never reaches us | Owner |
| Report text, daily reporter hash | Reporter | Abuse handling | Legitimate interest | 1 year after resolution | `safety.reports` | Operator |
| M2 waitlist email (M1 launch) | Visitor who opts in | One announcement when dynamic codes launch | Consent | Deleted after the announcement or on request | `platform` schema | Operator |
| Tool usage counts | None (no identifiers) | Product metrics | Not personal | Indefinite | `platform.tool_usage_daily` | Operator |
| IP address (transient) | All | Rate limiting, abuse, country | Legitimate interest | Memory only (rate-limit zones, visitor hash input); never written to disk | — | — |

*Note:* Nginx's log format deliberately omits the client address, so access logs (used for SLIs) contain no IPs. The cost is weaker forensics after an attack, accepted in the [[QR Platform - Threat Model|threat model]]; Cloudflare's dashboard keeps short-lived security analytics if an investigation needs them.

## 4. Recipients and processors

| Party | Data | Purpose | Transfer notes |
| --- | --- | --- | --- |
| Cloudflare | All HTTP traffic in transit | DNS, TLS, protection | Global network; check its data processing addendum |
| Email provider (TBD) | User email addresses, message content | Transactional email | Choose one with a DPA |
| Google (Sign-In) | Sign-in exchange | Authentication | User-initiated |
| Reputation provider (Google Safe Browsing) | Destination URLs (hashed prefixes in the Update API, full URL in Lookup API) | Safety | URLs may contain personal data in query strings; prefer the hash-prefix method (open question) |
| Backup storage (R2 or B2) | Encrypted dumps | Recovery | Encrypted before upload; provider can't read |
| GitHub | Source code only | Development | No production data |

## 5. Risks to individuals

| Risk | Likelihood | Severity | Mitigation | Residual |
| --- | --- | --- | --- | --- |
| Scanners tracked across codes or over time | L | M | Per-code, daily-salted hashes; no cookies by default; aggregates only | L |
| Owner learns a specific scanner's identity | L | M | No individual events exposed; minimum aggregation shown as counts only | L |
| Location tracking without awareness | L (opt-in only) | H | Consent page naming the owner; browser permission; declining still redirects | L |
| Breach of account data | L | M | Hashing, encryption at rest for backups, least privilege, threat model | L |
| Data kept after deletion | M | M | Cascading deletion, nightly verification job, backups expire within 6 months | L |
| Destination URLs containing personal data sent to a third party | M | L | Hash-prefix lookups where possible | L |

## 6. Data subject rights

| Right | How |
| --- | --- |
| Access and portability | Self-service export (FR-080) |
| Erasure | Self-service account deletion (FR-081); backups age out within 6 months |
| Rectification | Edit profile |
| Objection (scanners) | No personal profile exists to object to; opt-in features require consent |
| Contact | Privacy contact address on the privacy policy; answer within 30 days |

## 7. Conclusion

Residual risks are low with the designed controls. Before M2 launch: legal review of the Cameroon law's obligations (registration or declaration with the data protection authority, if required), the privacy policy text, and the choice of email provider.

## 8. Review log

| Date | Change |
| --- | --- |
| 2026-11-04 | First draft |
