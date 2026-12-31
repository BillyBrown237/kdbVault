---
type: prd
project: "[[Social Proof Platform]]"
status: draft
version: 0.3
owner: Aniki
created: 2026-11-04
updated: 2026-12-31
tags: [social-proof-platform, prd]
---
# Social Proof Platform - PRD

| | |
| --- | --- |
| **Status** | Draft, for review |
| **Owner** | Aniki |
| **Scope** | M1 in full; M2 and M3 in outline |
| **Upstream** | [[Social Proof Platform - Competitor Research]] · [[Social Proof Platform - PRFAQ\|PR/FAQ]] (still blank) |
| **Downstream** | [[Social Proof Platform - DD-001 System Architecture\|DD-001]] · [[Social Proof Platform - Backlog]] |

> Statements marked **(assumption)** are proposals that no user has confirmed yet.

## 1. Problem

Small businesses receive praise in WhatsApp chats, calls and conversations, where future customers never see it. Asking for a testimonial, getting permission and putting it on a website takes several tools and some technical skill, so it is rarely done.

Existing products (Senja, Testimonial.to, Shapo, Trustmary) solve this for businesses that pay by card and reach their customers by email. The research found that Senja and Testimonial.to take cards only, and none of the four advertises collection built around WhatsApp. **(assumption)** That gap matters enough for businesses to switch or start.

## 2. Goals and non-goals
### Goals
1. **G1 — Fast first proof:** a new business has a first real testimonial live on its site without help.
2. **G2 — Easy for the author:** an author on a modest phone and a slow connection finishes in about two minutes, with no account.
3. **G3 — Trustworthy by design:** every published testimonial has recorded permission, unaltered words and a way out for its author.
4. **G4 — Safe on other people's sites:** a widget never slows down, breaks or exposes the site that hosts it.

### Non-goals (M1)
- Voice, video, imports, AI features, teams, billing and a public API.
- Sending messages through the WhatsApp API.
- Being a public review site. A business chooses which testimonials it shows, so we never present them as a complete or average rating.

## 3. Users

| Persona | Who | Needs | Constraints |
| --- | --- | --- | --- |
| **P1 Business owner** (primary) | Owner of a small service business in Cameroon (agency, trainer, coach, consultant) with a website and customers on WhatsApp. Chosen by Dexter on 2026-12-29; that they have a website is still an **(assumption)** | Turn existing goodwill into visible proof in minutes | Works mostly on a phone, little time, not technical, French or English |
| **P2 Author** | A customer of P1 | Say something nice quickly and stay in control of their name and photo | Limited data, no wish to create an account |
| **P3 Visitor** | A prospect on P1's website | Decide whether P1 can be trusted | Does not know our product |
| **P4 Site builder** | Freelancer or agency who runs P1's site | Paste one snippet and forget it | Many different site builders |

If it works for P1, it works for the rest. Choosing Cameroon first is about reaching real users quickly; nothing in the design prevents selling worldwide.

## 4. Key user journeys

| ID | Journey | Persona | Milestone |
| --- | --- | --- | --- |
| J1 | Sign up, add name, logo and colour, and get a ready-to-share collection page | P1 | M1 |
| J2 | Send a request to a customer through WhatsApp | P1 | M1 |
| J3 | Open the link, write a testimonial, give permission, submit | P2 | M1 |
| J4 | Get notified, read, approve | P1 | M1 |
| J5 | Put a widget on the site, or share the wall link | P1, P4 | M1 |
| J6 | Return later to withdraw or delete a testimonial | P2 | M1 |
| J7 | Record a voice note instead of typing | P2 | M2 |
| J8 | Pay for a plan by Mobile Money or card | P1 | M2 |
| J9 | Reply to a WhatsApp message with a testimonial | P2 | M3 |

## 5. Functional requirements

Priority is MoSCoW within M1. Every requirement is covered by at least one story in the backlog.

### 5.1 Accounts and workspace

| ID | Requirement | Priority |
| --- | --- | --- |
| FR-001 | A person can sign up with email and password, and must verify the email before publishing | Must |
| FR-002 | A user can sign in, sign out and reset a forgotten password | Must |
| FR-003 | A user can set the workspace's name, logo, accent colour and default language | Must |
| FR-004 | An owner can delete the workspace and account; public pages and widgets stop showing its data | Must |

### 5.2 Collection

| ID | Requirement | Priority |
| --- | --- | --- |
| FR-010 | A working collection form exists as soon as the workspace is created | Must |
| FR-011 | The owner can edit the welcome message, up to 5 questions, and whether rating, photo, role and company are asked | Must |
| FR-012 | The collection page works in French and English and lets the author switch | Must |
| FR-013 | An author can submit written answers, an optional rating, a name, and optional photo, email, role and company | Must |
| FR-014 | Submitting requires explicit permission through an unticked box; the exact wording, version, language and time are stored | Must |
| FR-015 | After submitting, the author gets a private link to view, withdraw or delete the testimonial | Must |
| FR-016 | Automated and repeated junk submissions are blocked without an account or puzzle for ordinary authors | Must |
| FR-017 | If the connection drops, what the author typed is kept and a retry never creates a duplicate | Should |
| FR-018 | An author can record a voice note of up to two minutes instead of typing; the owner can switch this off (M2) | Should |

### 5.3 Requests and onboarding

| ID | Requirement | Priority |
| --- | --- | --- |
| FR-020 | The owner can copy the collection link, share it to WhatsApp with a ready-made message, or download a QR code | Must |
| FR-021 | The owner can create a request for one named customer and see whether it was opened and answered | Should |
| FR-022 | A checklist guides a new owner from sign-up to the first testimonial on a live page | Must |
| FR-024 | A named customer who has not answered is reminded by email at most twice, if the owner gives an address; either of them can stop it (M2) | Should |
| FR-023 | The dashboard, emails and public pages are available in French and English | Must |

### 5.4 Review

| ID | Requirement | Priority |
| --- | --- | --- |
| FR-030 | The owner sees all testimonials, filtered by status | Must |
| FR-031 | The owner can approve, reject or unpublish; nothing is public before approval | Must |
| FR-032 | The owner cannot change the author's words | Must |
| FR-033 | The owner is emailed when a testimonial arrives | Must |
| FR-034 | The owner can export all testimonials as CSV | Should |
| FR-035 | The owner can organise testimonials with private tags, which never appear in public (M2) | Should |
| FR-036 | The owner can filter testimonials by status, tag, rating and language together (M2) | Should |

### 5.5 Display

| ID | Requirement | Priority |
| --- | --- | --- |
| FR-040 | Each workspace has a public wall of approved testimonials that the owner can switch off | Must |
| FR-041 | The owner can create widgets in three layouts: grid, carousel, single quote | Must |
| FR-042 | The owner can choose which approved testimonials a widget shows, and its colour and theme, with a live preview | Must |
| FR-043 | A widget is installed with one copy-paste snippet that never needs replacing | Must |
| FR-044 | Approving, unpublishing, withdrawing or deleting is reflected on walls and widgets within 5 minutes | Must |
| FR-045 | Walls and widgets carry a small "Powered by" link | Should |

### 5.6 Safety

| ID | Requirement | Priority |
| --- | --- | --- |
| FR-050 | Anyone can report a public page or testimonial | Must |
| FR-051 | The operator can suspend a workspace, which hides its public pages and widgets | Must |

## 6. Non-functional requirements

Targets are starting points, to be adjusted from beta measurements.

| ID | Category | Requirement | Verified by |
| --- | --- | --- | --- |
| NFR-001 | Widget weight | Script at most 15 KB compressed, loaded without blocking the host page | CI size check |
| NFR-002 | Low bandwidth | First load of the collection page transfers at most 200 KB and is usable within 5 s at 400 kbps with 400 ms latency | Throttled browser test in CI |
| NFR-003 | Availability | Published widgets 99.9% and the application 99.5% per rolling 30 days | External probes |
| NFR-004 | Independence | Published widgets keep working while the application is down | Failure test before launch |
| NFR-005 | Isolation | No request can read or change another workspace's data | Automated isolation suite on every pull request |
| NFR-006 | Privacy | Emails, private links and unapproved content never appear in public pages, snapshots or logs | Automated snapshot and log checks |
| NFR-007 | Erasure | Deleted data leaves live systems within 24 hours and backups within 35 days | Test plus backup retention setting |
| NFR-008 | Accessibility | WCAG 2.2 level AA on the collection page, wall and widgets | Automated checks plus a manual keyboard and screen reader pass |
| NFR-009 | Recovery | Lose at most 24 hours of data; restore within 4 hours | Restore exercise before launch |
| NFR-010 | Browsers | Last two versions of Chrome, Safari, Edge and Firefox, and Chrome on Android 9 or later | End-to-end tests |

## 7. Success metrics

| Type | Metric | Definition | Source |
| --- | --- | --- | --- |
| **North star** | Workspaces showing live proof | Workspaces with at least one approved testimonial whose wall or widget was viewed in the last 7 days | Database and daily view counts |
| Input | Activation | Share of new workspaces with a first approved testimonial within 7 days | Database |
| Input | Author completion | Submissions divided by collection page starts | Anonymous counts |
| Input | Requests per active workspace | Requests or shares per week | Database |
| Guardrail | Withdrawal rate | Published testimonials withdrawn within 30 days | Database |
| Guardrail | Widget errors | Failed snapshot loads divided by all loads | CDN statistics |

How each one is counted, as built on 2026-12-30 (SPP-028). Weeks run from Monday to Sunday, UTC:
- **Live proof:** the page or widget was opened while it showed an approved testimonial. Openings by a signed-in owner do not count.
- **Activation:** looks at the businesses that signed up in the week before the reported one, so that each has had its full 7 days.
- **Author completion:** a start is one opening of the page on a screen. Without an identifier, someone who opens it twice counts twice.
- **Requests:** copying, sending or saving the collection link, per active business. Active means that the owner did something or a customer wrote.
- **Withdrawal rate:** out of the testimonials first published 30 to 60 days earlier. Deletion by the author counts too.
- **Widget errors:** not measured until the CDN is in use.

No targets are set until the beta gives a baseline.

## 8. Release scope

| Milestone | Delivers | Journeys |
| --- | --- | --- |
| M0 Foundations | Running skeleton with sign-in, isolation, deployment and monitoring | — |
| M1 First version | Collect, approve, embed. Free closed beta | J1–J6 |
| M2 Paid launch | Voice notes with transcription, reminders, tags, plans, Mobile Money and card billing | J7, J8 |
| M3 Reach | WhatsApp inbound, video, imports, teams, public API | J9 |

## 9. Assumptions, constraints, dependencies
- **Constraints:** very small team; must run cheaply; personal data of authors in several countries.
- **Dependencies (M1):** a domain name, a hosting account, a CDN and object storage account, a transactional email provider.
- **Dependencies (later):** Meta Business verification (M3), a Mobile Money provider (M2).
- **Assumptions to validate during the beta:**
  1. P1 has a website, or is happy with the hosted wall alone.
  2. Sharing a link through WhatsApp gets answers without automatic reminders.
  3. Authors accept publishing their name and photo.
  4. P1 would pay, and roughly how much. Ask before building M2.

## Open questions

| # | Question | Owner | Needed by |
| --- | --- | --- | --- |
| 1 | ~~Who is the first customer?~~ Decided 2026-12-29: small service businesses in Cameroon. Interviews still need to confirm the need and willingness to pay | Aniki | Before M1 stories start |
| 2 | What is the product's name and domain? Public links depend on it | Aniki | End of M0 |
| 3 | Which 5 to 10 businesses will join the beta? | Aniki | Middle of M1 |
| 4 | What do free and paid plans include, and at what price? | Aniki | Before M2 |
| 5 | What do recommendations, references and endorsements (159–161) mean exactly? | Aniki | Before M3 |

## Change log

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-11-04 | First draft (template) |
| 0.2 | 2026-12-29 | First full draft, written for the owner's review |
| 0.3 | 2026-12-31 | Added FR-018, FR-035 and FR-036 for the M2 work already built in [[SPP-030]] (voice notes) and [[SPP-031]] (tags and filters). FR-024 ([[SPP-032]], reminders) had been added without an entry here |
