---
type: threat-model
project: "[[Social Proof Platform]]"
status: draft
version: 0.2
owner: Aniki
created: 2026-11-04
updated: 2026-12-31
tags: [social-proof-platform, threat-model]
---
# Social Proof Platform - Threat Model

| | |
| --- | --- |
| **Status** | Draft, for review |
| **Owner** | Aniki |
| **Method** | Data-flow diagram, trust boundaries, STRIDE per element, likelihood × impact |
| **Scope** | M1 as described in [[Social Proof Platform - DD-001 System Architecture\|DD-001]] |

## 1. Assets

| Asset | Why it matters |
| --- | --- |
| A1 Author identity (name, photo, voice, email) | Personal data of people who are not our customers |
| A2 Consent records | Proof that publishing is allowed |
| A3 Unapproved and withdrawn testimonials | Must never become public |
| A4 Widget script and snapshots | Run on other people's sites; one compromise reaches all of them |
| A5 Owner accounts | Control what is published under a business's name |
| A6 Trust in the testimonials | The product has no value without it |

## 2. Actors

| Actor | Capability | Motivation |
| --- | --- | --- |
| Junk sender | Automated submissions | Advertising links, nuisance |
| Dishonest business | Valid account | Invent praise, hide who wrote it |
| Curious or hostile customer | Valid account, guesses identifiers | See competitors' customers |
| Outside attacker | Public endpoints, stolen passwords | Data theft, reaching many sites through the widget |
| Upset author or rival | Public links | Disruption, false reports |

## 3. Data flow and trust boundaries

```mermaid
flowchart LR
  subgraph TB0["Internet, untrusted"]
    A["Author"]
    O["Owner"]
    H["Host site with widget"]
  end
  subgraph TB1["Our application"]
    N["Next.js"] --> P["API"]
    K["Worker"]
  end
  subgraph TB2["Our data"]
    D[("PostgreSQL")]
    S[("Private storage")]
  end
  subgraph TB3["Published, public"]
    C["CDN: script, snapshots, photos"]
  end
  A --> N
  O --> N
  P --> D
  P --> S
  K --> D
  K --> C
  H --> C
```

The boundary into TB3 matters most: only the worker writes there, and only allowlisted public fields may cross.

## 4. STRIDE analysis

L and I are likelihood and impact from 1 to 5, before mitigation.

| # | Element | Threat (STRIDE) | L | I | Mitigations | Residual |
| --- | --- | --- | --- | --- | --- | --- |
| T1 | API | Reading another workspace's data (Information disclosure) | 3 | 5 | Database row policies, application filters, isolation suite, same answer for missing and forbidden | Low |
| T2 | Widget | Script injected through a testimonial runs on a customer's site (Tampering, Elevation) | 4 | 5 | Text-only insertion, `https` links only, hostile-content tests, shadow root | Low |
| T3 | Widget script | Attacker replaces the script (Tampering) | 2 | 5 | Publishing only from CI with a separate key, two-factor on suppliers, alert if the file changes unexpectedly, one-step rollback | Medium |
| T4 | Collection page | Mass junk submissions (Denial of service) | 4 | 2 | Limits, hidden field, minimum time, challenge, nothing public before approval | Low |
| T5 | Photo or voice upload | Malicious or huge file (Tampering, Denial of service) | 3 | 4 | Size and dimension limits, decode and re-encode (a recording is checked piece by piece and only its sound is kept), private until approval | Low |
| T6 | Owner account | Password guessing or reuse (Spoofing) | 3 | 4 | Rate limits, breached-password check, email verification, session list; optional two-factor in M2 | Medium |
| T7 | Manage link | Leaked or guessed link (Spoofing) | 2 | 3 | 256-bit random token, hash only, kept out of logs, button to confirm, can only reduce what is public | Low |
| T8 | Business | Invented testimonials (Spoofing, Repudiation) | 4 | 4 | Words cannot be edited, submission records kept, terms, report form, suspension | Medium: M1 cannot prove an author is a real customer and must not claim to |
| T9 | Consent | Author denies agreeing (Repudiation) | 2 | 4 | Versioned wording, time and language stored | Low |
| T10 | Snapshot | Private field published by mistake (Information disclosure) | 2 | 5 | Allowlist type, automated check for emails and unknown fields | Low |
| T11 | Snapshot | Withdrawn content comes back (Tampering) | 2 | 4 | Revision check, repair job, CDN purge, erasure replay after restore | Low |
| T12 | Collection page | Used for phishing under a business's name (Spoofing) | 3 | 4 | Text-only welcome message without links, verified email, reports, suspension | Medium |
| T13 | Operator | Misuse of access (Information disclosure, Repudiation) | 1 | 4 | Two-factor, logged access, named accounts | Low |

## 5. Security requirements
- SR-1: every table holding workspace data has a row policy; CI fails if one is missing.
- SR-2: only the snapshot type may be published; adding a field to it needs a privacy review.
- SR-3: testimonial text, emails and tokens never appear in logs.
- SR-4: the key that publishes the widget script is separate from the application's keys.
- SR-5: we never display "verified" or an average rating in M1, because we cannot support either claim.
- SR-6: if rewards are ever added, they may not depend on a positive testimonial. United States rules forbid that, and it would damage trust anywhere.

## 6. Accepted risks

| Risk | Why accepted | Revisit |
| --- | --- | --- |
| The widget runs as a script in the host page rather than an iframe | Better speed and fit; mitigated by T2 and T3 controls | If a site refuses scripts, or before M3 |
| No proof that an author is a real customer | Needs payment data or imports | M3 |
| Two-factor sign-in not offered to owners in M1 | Small closed beta | M2, before paid launch |

## 7. Review log

| Date | Scope | Outcome |
| --- | --- | --- |
| 2026-11-04 | Initial model | Template |
| 2026-12-29 | M1 design | First full draft; needs the owner's review |
| 2026-12-31 | First version as built, by Claude | Every address tried as another business. Fixed: limits by IPv6 connection, content security policy. New risks proposed in the [[Social Proof Platform - Production Readiness Review]]; needs the owner's review |

Source for SR-6: [FTC questions and answers](https://www.ftc.gov/business-guidance/resources/consumer-reviews-testimonials-rule-questions-answers), read 2026-12-29.
