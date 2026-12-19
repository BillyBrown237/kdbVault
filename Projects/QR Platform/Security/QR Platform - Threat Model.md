---
type: threat-model
project: "[[QR Platform]]"
status: in-review
version: 1.1
owner: Aniki
created: 2026-11-04
updated: 2026-12-19
tags: [qr-platform, security, threat-model]
---
# QR Platform - Threat Model

| | |
| --- | --- |
| **Status** | In review; re-reviewed before each milestone launch and after any SEV-1/2 security incident |
| **Owner** | Aniki |
| **Method** | Data-flow diagram with trust boundaries, STRIDE per element, likelihood × impact rating |
| **Scope** | M0–M2 system as designed in [[QR Platform - DD-001 System Architecture\|DD-001]]; abuse of the service by its users is covered in depth in [[QR Platform - DD-007 Trust and Safety\|DD-007]] |

## 1. Assets

| Asset | Why it matters |
| --- | --- |
| A1 Route integrity (where each short link goes) | Tampering redirects real printed codes to attacker sites at scale |
| A2 `SHORT_DOMAIN` reputation | If blocklisted, every legitimate code breaks |
| A3 User accounts and sessions | Takeover lets an attacker repoint a victim's codes |
| A4 Personal data (emails, analytics aggregates, page content) | Privacy promise and legal duties |
| A5 Secrets (database passwords, deploy keys, API keys for providers) | Lead to A1, A3, A4 |
| A6 Backups | Contain all of the above |
| A7 Availability of redirects | The core promise |

## 2. Actors

| Actor | Capability | Motivation |
| --- | --- | --- |
| Phisher / scammer | Creates accounts at scale, uses free tools, rents bots | Trusted-looking links for quishing and fraud |
| Opportunistic attacker | Automated scanners, known exploits, credential stuffing | Any foothold, resources, data |
| Targeted attacker | Skilled, patient | Take over a popular code (e.g. a large restaurant chain's) |
| Malicious page author | Controls page content and uploads | XSS against visitors or the dashboard, hosting illegal content |
| Compromised dependency | Code running in our build or runtime | Supply-chain access |
| Operator mistake | Full access | Accidental data loss or exposure |

## 3. Data flow and trust boundaries

```mermaid
flowchart LR
  subgraph TB0[Internet - untrusted]
    V[Visitor browser]
    S[Scanner phone]
    OP[Operator browser]
  end
  subgraph TB1[Cloudflare]
    CF[Proxy, TLS, WAF]
  end
  subgraph TB2[VPS edge network qrp-edge]
    NG[Nginx]
    WEB[web]
    API[api]
    RED[redirect]
  end
  subgraph TB3[Backend internal network]
    WK[worker]
    PG[(PostgreSQL)]
    RD[(Redis)]
    FS[(Files)]
  end
  subgraph TB4[Third parties]
    GSB[Reputation API]
    SMTP[Email provider]
    GH[GitHub Actions / GHCR]
    BK[(Off-site backups)]
  end
  V --> CF
  S --> CF
  OP --> CF
  CF --> NG
  NG --> WEB
  NG --> API
  NG --> RED
  WEB --> API
  API --> PG
  API --> RD
  API --> FS
  RED --> RD
  RED --> PG
  WK --> PG
  WK --> RD
  WK --> GSB
  WK --> SMTP
  GH -->|SSH deploy| TB2
  PG -.->|encrypted dump| BK
```

Boundaries crossed by untrusted input: TB0→TB1→TB2 (all HTTP), TB4→TB2 (deploy pipeline), user content rendered on `SHORT_DOMAIN` back to TB0.

## 4. STRIDE analysis

Rating: likelihood (L/M/H) × impact (L/M/H). **Residual** is the rating after mitigations. Mitigations reference design docs or delivery stories.

| # | Element | Threat (STRIDE) | L | I | Mitigations | Residual |
| --- | --- | --- | --- | --- | --- | --- |
| T1 | Accounts | **S**poofing: credential stuffing against sign-in | H | H | Rate limits per IP and account, lockout, breached-password check, 2FA, new-sign-in emails ([[QR Platform - DD-005 Identity and Access\|DD-005]]) | M |
| T2 | Sessions | **S**poofing: session theft via XSS | M | H | HttpOnly cookies, strict CSP, user content only on `SHORT_DOMAIN` | L |
| T3 | API | **T**ampering: CSRF changing a destination | M | H | SameSite=Lax + antiforgery header + CORS allow-list | L |
| T4 | API | **E**levation: accessing another workspace's codes (IDOR) | M | H | Workspace check in services + EF query filter + generated cross-workspace tests | L |
| T5 | Routes | **T**ampering: direct modification of `routing.routes` | L | H | DB roles: redirect read-only; API only via application code; DB not exposed; audit log of route changes | L |
| T6 | Redirect | **D**enial of service: request floods | M | H | Cloudflare DDoS protection, per-IP limits at Nginx, cache layers, no per-code caps | M |
| T7 | Redirect | **I**nformation disclosure: enumerating short IDs or guessing custom slugs to discover links | M | L | 7-char random IDs; custom slugs 6–32 characters are public identifiers chosen by the owner (not secrets, and the UI says so); 404-burst limits per IP; no listing endpoints | L |
| T8 | Pages | **T**ampering/XSS: malicious page content attacking visitors | M | M | No user JavaScript, escaping, CSP, separate site from dashboard | L |
| T9 | Uploads | Malicious files (polyglots, SVG with script, illegal images) | M | H | Type sniffing, re-encode raster images, reject uploaded SVG, `nosniff`, hash scanning (DD-007 §4.6) | M |
| T10 | Worker / API | **I**nformation disclosure via SSRF when fetching user URLs | M | H | Guarded HTTP client blocking private, loopback and link-local ranges; limited redirects; timeouts | L |
| T11 | Service | **R**epudiation: owner disputes a destination change | L | M | Destination history with timestamps and actor; audit log | L |
| T12 | Abuse | Phishing via dynamic codes; domain blocklisting (A2) | H | H | [[QR Platform - DD-007 Trust and Safety\|DD-007]] full program; separate short domain | M |
| T13 | CI/CD | **T**ampering: compromised dependency or Action | M | H | Pinned Action SHAs, Dependabot, lockfiles, minimal deploy-key permissions, images built in CI only | M |
| T14 | Secrets | **I**nformation disclosure: secret committed or leaked | M | H | `.env` only on server, secret scanning on repositories, rotation runbook ([[QR Platform - RB-006 Leaked Secret\|RB-006]]) | L |
| T15 | Backups | **I**nformation disclosure from backup storage | L | H | Encrypted with `age` before upload; key stored offline; bucket credentials write-only from the server | L |
| T16 | Host | **E**levation: SSH compromise | L | H | Key-only SSH, fail2ban, non-root deploy user, unattended upgrades, firewall | L |
| T17 | Admin area | **E**levation: operator account takeover | L | H | Mandatory 2FA, separate routes, short session lifetime, alerts on admin sign-in | L |
| T18 | Analytics | **I**nformation disclosure: re-identifying scanners | L | M | No raw IPs, daily salts, per-code hashes, aggregates only ([[QR Platform - DD-004 Scan Analytics and Privacy\|DD-004]]) | L |
| T19 | Operator | Accidental destructive command | M | H | Backups + restore drills, migrator-only DDL, deletion permission off by default on servers, runbooks | M |

## 5. Security requirements (summary)

- OWASP ASVS 5.0 Level 2 for V2 (validation and business logic), V5 (file handling), V6 (authentication), V7 (session management), V8 (authorization), V13 (configuration).
- Security headers on all hosts: HSTS (preload after M2 stabilizes), CSP, `X-Content-Type-Options`, `Referrer-Policy`, `Permissions-Policy`.
- Dependency updates weekly; critical CVEs patched within 72 hours.
- Weekly OWASP ZAP baseline scan; authenticated scan before each milestone launch.

## 6. Accepted risks

| Risk | Why accepted | Revisit |
| --- | --- | --- |
| Single VPS: total outage if the host fails | Cost; RTO 4 h with tested restore | Migration stage 3 |
| No WAF beyond Cloudflare's free rules | Cost | If attacks increase |
| No client IPs in access logs (privacy promise) limits forensics | Privacy over investigation; Cloudflare security analytics as a partial substitute | After any security incident |
| One operator with full access | Solo project | When a second maintainer joins |

## 7. Review log

| Date | Scope | Outcome |
| --- | --- | --- |
| 2026-11-04 | Initial model for M0–M2 | In review |
| 2026-12-19 | Added custom slugs to T7; updated to OWASP ASVS 5.0 | In review |
