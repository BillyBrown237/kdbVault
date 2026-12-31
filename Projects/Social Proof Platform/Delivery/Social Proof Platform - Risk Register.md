---
type: risk-register
project: "[[Social Proof Platform]]"
status: draft
version: 0.2
owner: Aniki
created: 2026-11-04
updated: 2026-12-29
tags: [social-proof-platform, risk-register]
---
# Social Proof Platform - Risk Register

| | |
| --- | --- |
| **Status** | Draft, for review; scores are first judgements |
| **Owner** | Aniki |
| **Review** | Monthly and at each milestone exit |
| **Scale** | Likelihood and impact 1–5; score = L × I; ≥ 15 critical |

| ID | Risk | L | I | Score | Mitigation | Early warning | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| R1 | Scope grows back towards the 204 features | 4 | 4 | 16 (critical) | Capability map is the gate; adding to M1 means removing something | M1 points rise after it starts | Open |
| R2 | One person holds all knowledge and access | 4 | 4 | 16 (critical) | Documents, automated deployment, shared emergency access | Work stops for a week | Open |
| R3 | Chosen customer does not need or will not pay for this | 3 | 5 | 15 (critical) | Interview 5 to 10 businesses before M1 stories start; ask about price before M2 | Beta members invite fewer than 2 authors each | Open |
| R4 | Data protection rules block hosting or launch | 3 | 5 | 15 (critical) | Legal review before real data; movable containers | No legal answer by the end of M0 | Open |
| R5 | Fake testimonials damage the product's reputation | 3 | 4 | 12 | No editing, reports, suspension, no 'verified' claim | Reports per 100 testimonials | Open |
| R6 | Meta verification or WhatsApp rules delay M3 | 4 | 3 | 12 | Start verification in M1; share links work without it | No answer after 6 weeks | Open |
| R7 | Speech recognition is poor for Pidgin or local accents | 4 | 3 | 12 | Test samples during M1; always let the author check the text | High correction rate in samples | Open |
| R8 | Mobile Money provider is unreliable | 3 | 4 | 12 | Trial two; keep payment code behind one interface | Failed payment rate in trial | Open |
| R9 | Widget breaks or endangers customers' sites | 2 | 5 | 10 | ADR-003, widget suite, staged release, quick rollback | Any error report from a host site | Open |
| R10 | Data leak between workspaces | 2 | 5 | 10 | Two isolation layers and tests | Isolation test failure | Open |
| R11 | WhatsApp message costs exceed revenue | 3 | 3 | 9 | Model costs with real volumes before M3; prefer messages started by the author | Cost per testimonial in the pilot | Open |
| R12 | A single server fails | 3 | 3 | 9 | Widgets independent; tested restore; external probes | Restore exercise over 4 hours | Open |

## Change log

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-11-04 | First draft (template) |
| 0.2 | 2026-12-29 | First full draft, written for the owner's review |
