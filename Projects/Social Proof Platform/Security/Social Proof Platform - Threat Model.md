---
type: threat-model
project: "[[Social Proof Platform]]"
status: draft
version: 0.8
owner: Aniki
created: 2026-11-04
updated: 2027-01-01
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
| T6 | Owner account | Password guessing or reuse (Spoofing) | 3 | 4 | Rate limits, breached-password check, email verification, optional two-step sign-in, device list with sign-out at once, an email about every new device and every change of password, address or second step | Low with two-step sign-in, medium without |
| T7 | Manage link | Leaked or guessed link (Spoofing) | 2 | 3 | 256-bit random token, hash only, kept out of logs, button to confirm, can only reduce what is public | Low |
| T8 | Business | Invented testimonials (Spoofing, Repudiation) | 4 | 4 | The author's words cannot be replaced (T16), submission records kept, terms, report form, suspension | Medium: M1 cannot prove an author is a real customer and must not claim to |
| T9 | Consent | Author denies agreeing (Repudiation) | 2 | 4 | Versioned wording, time and language stored | Low |
| T10 | Snapshot | Private field published by mistake (Information disclosure) | 2 | 5 | Allowlist type, automated check for emails and unknown fields | Low |
| T11 | Snapshot | Withdrawn content comes back (Tampering) | 2 | 4 | Revision check, repair job, CDN purge, erasure replay after restore | Low |
| T12 | Collection page | Used for phishing under a business's name (Spoofing) | 3 | 4 | Text-only welcome message without links, verified email, reports, suspension | Medium |
| T13 | Operator | Misuse of access (Information disclosure, Repudiation) | 1 | 4 | Two-factor, logged access, named accounts | Low |
| T14 | Embedded form | Another website shows the form and tricks people into sending it (Tampering) | 2 | 3 | Shown only on websites the owner named, by `frame-ancestors`; every other page refuses frames; the message to the website holds a height and nothing typed | Low |
| T15 | Link to one testimonial | It outlives a withdrawal (Information disclosure) | 3 | 3 | Looked up on every visit, no index by search engines, a stopped link never returns, no photo in the preview picture. Previews already in chats stay, and the privacy notice says so | Low |
| T16 | Business | A correction or excerpt changes what the author meant (Tampering) | 3 | 4 | The original is never overwritten. Only spelling is shown without the author's agreement, always compared with the original, so steps do not add up; any other letter waits for the author; excerpts are whole sentences, marked, with the whole text one press away; the author can end it for good; every change is in the audit log | Medium: a comma or an accent can still shift a nuance, a chosen sentence can flatter, and we cannot email the author about it |
| T17 | Payment messages | Someone pretends to be the provider and says that a payment was made (Spoofing) | 3 | 4 | The message needs a signature, and even then only makes us ask the provider ourselves | Low |
| T18 | Payments | A payment counts twice, or for another price or plan (Tampering) | 3 | 3 | The price comes from our own list, never from the page; one row lock and one invoice per payment; an amount that does not fit stops for a person to look at | Low |
| T19 | Payment request | Ringing a stranger's phone again and again (Denial of service) | 3 | 2 | 5 an hour for each number and 10 for each business; the number is never shown again and erased when the payment ends | Low |
| T20 | Session cookie | A copied cookie keeps working after signing out (Spoofing) | 2 | 4 | Every request looks the session up; signing out, a new password or a new address ends it on the server; 14 days without a visit, 90 days in all | Low |
| T21 | Stolen copy of the database or a backup | The keys in it forge cookies and links into every account (Elevation) | 1 | 5 | The keys are encrypted with a secret that is only on the server; backups are encrypted; sessions are deleted after a restore | Low |
| T22 | Account emails | Filling a stranger's mailbox through our forms (Denial of service) | 3 | 2 | 5 an hour and 15 a day for each mailbox, whoever asks. Safety warnings are separate and cannot be held back | Low |
| T23 | Sign-in | Someone who knows an owner's address locks their sign-in with wrong passwords (Denial of service) | 2 | 2 | 15 minutes at most at a time, devices already signed in keep working, and a password reset ends it | Accepted |
| T24 | Limits for each business | Opening many businesses to avoid them (Denial of service) | 2 | 2 | 10 businesses for each account, and a limit on all requests of one person | Low |
| T25 | Administration page (SPP-042) | Somebody makes themselves an administrator, or uses an administrator's open computer (Elevation) | 1 | 4 | Only a command on the server adds one, and the application's database role cannot write that table; every change asks for the password and is in the administrator's activity | Low |
| T26 | Setup at sign-in (SPP-042) | While two-step sign-in is compulsory, a thief with the password sets it up with their own phone before the owner does (Spoofing) | 2 | 3 | Possible only for accounts that have none yet; the owner gets an email at once, and the operator can undo it after checking who they are | Medium until everybody has set it up |
| T27 | Quiz on the home page (SPP-043) | Somebody types another person's address, who then gets emails they never asked for (Denial of service) | 3 | 2 | At most 3 emails a day for each mailbox; the link in the email erases the address and stops them for good | Low |
| T28 | Quiz on the home page (SPP-043) | A flood of false answers and emails gives our address a bad name with mail services (Denial of service) | 2 | 3 | 30 in ten minutes for each network address, 500 an hour for everybody together, and a hidden trap field | Low |
| T29 | List of quiz addresses (SPP-043) | Guessing who is on the list, or who left it (Information disclosure) | 2 | 2 | The answer is the same for everybody; the application's database role cannot read who left; only administrators see the list | Low |
| T30 | Requests after the service (SPP-044) | A business uses us to write to strangers (Denial of service) | 3 | 3 | 50 addresses a day for a business, 3 a week for a mailbox, a refusal that counts for every business, no web addresses in the owner's texts, fixed subject and sender; suspension stops sending | Medium |
| T31 | Private feedback (SPP-046) | Private words are published by mistake (Information disclosure) | 2 | 4 | A table of its own that nothing public reads; a form's kind never changes; to show the words, the owner must ask the customer for a testimonial | Low |
| T32 | Imported screenshot (SPP-048) | A customer's private message becomes public (Information disclosure) | 2 | 4 | Only members of the business can open it; no public page, widget or private link gives its address; cut and covered before sending; erased with the testimonial | Low |

## 5. Security requirements
- SR-1: every table holding workspace data has a row policy; CI fails if one is missing.
- SR-2: only the snapshot type may be published; adding a field to it needs a privacy review. SPP-038 added `full`, the whole text of an excerpt: the author agreed to its publication, so nothing new becomes public.
- SR-3: testimonial text, emails and tokens never appear in logs.
- SR-4: the key that publishes the widget script is separate from the application's keys.
- SR-5: we never display "verified" or an average rating in M1, because we cannot support either claim. The badge of SPP-034 keeps to this: it shows a number and who chose the testimonials, and imported ones do not count. The public page `/legal/{fr|en}/integrity` (SPP-039) says openly that we do not verify authors and never show an average.
- SR-6: if rewards are ever added, they may not depend on a positive testimonial. United States rules forbid that, and it would damage trust anywhere.

## 6. Accepted risks

| Risk | Why accepted | Revisit |
| --- | --- | --- |
| The widget runs as a script in the host page rather than an iframe | Better speed and fit; mitigated by T2 and T3 controls | If a site refuses scripts, or before M3 |
| No proof that an author is a real customer | Needs payment data or imports | M3 |
| Two-step sign-in is each person's choice until an administrator makes it compulsory (SPP-042) | Dexter decided on 2027-01-01 that it is a setting on both sides | If accounts are taken over |
| The legal pages allow small scripts in the page itself | They are the same for everybody and show nothing that a visitor typed | If that changes |

## 7. Review log

| Date | Scope | Outcome |
| --- | --- | --- |
| 2026-11-04 | Initial model | Template |
| 2026-12-29 | M1 design | First full draft; needs the owner's review |
| 2026-12-31 | First version as built, by Claude | Every address tried as another business. Fixed: limits by IPv6 connection, content security policy. New risks proposed in the [[Social Proof Platform - Production Readiness Review]]; needs the owner's review |
| 2026-12-31 | Link to one testimonial, badge and embedded form (SPP-034), by Claude | T14 and T15 added; needs the owner's review |
| 2026-12-31 | Corrections and excerpts (SPP-038), by Claude | T16 added, T8 reworded; needs the owner's review |
| 2026-12-31 | Plans and payments (SPP-036), by Claude | T17 to T19 added, with a pretend provider only. Review again when a real one is connected |
| 2027-01-01 | Accounts, sessions, limits, keys and browser rules, by Claude | Six weaknesses proved with tests and fixed. T20 to T24 added, T6 reworded. Still to do: a test by an outside specialist before paid launch, and the checks that need the real server; needs the owner's review |
| 2027-01-01 | Two-step sign-in for everybody and the administration page (SPP-042), by Claude | T25 and T26 added; the accepted risk about two-step sign-in reworded; needs the owner's review |
| 2027-01-01 | Quiz on the home page (SPP-043), by Claude | T27 to T29 added; needs the owner's review |
| 2027-01-01 | Requests after the service (SPP-044), by Claude | T30 added; needs the owner's review |
| 2027-01-01 | Several forms and private feedback (SPP-046), by Claude | T31 added; needs the owner's review |
| 2027-01-01 | Import page (SPP-048), by Claude | T32 added; needs the owner's review |

Source for SR-6: [FTC questions and answers](https://www.ftc.gov/business-guidance/resources/consumer-reviews-testimonials-rule-questions-answers), read 2026-12-29.
