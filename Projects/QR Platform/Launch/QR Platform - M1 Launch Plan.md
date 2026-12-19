---
type: launch-plan
project: "[[QR Platform]]"
status: draft
version: 1.1
owner: Aniki
created: 2026-11-04
updated: 2026-12-19
tags: [qr-platform, launch]
---
# QR Platform - M1 Launch Plan

| | |
| --- | --- |
| **Status** | Draft; dates once M1 is two-thirds done |
| **Owner** | Aniki |
| **Scope** | M1 public tools ([[QR Platform - Roadmap#M1 · Public tools|Roadmap]]) |
| **Gate** | [[QR Platform - Production Readiness Review]] (M1 items) signed off |

## 1. Objectives

1. Real people complete J1 and J2 on their own phones, in both languages.
2. Establish metric baselines (tool completion rate, page weight, scans of downloaded codes reported informally) to set M2 targets.
3. Identify small businesses and creators for the M2 beta from soft-launch contacts.
4. Test whether people donate when nothing is withheld.

## 2. Phases

| Phase | Duration | Audience | Success signal | Go to next when |
| --- | --- | --- | --- | --- |
| Internal | 1 week | Founder, 3–5 friends | No blocking bugs; codes print and scan | All J1/J2 paths work on 3 devices |
| Soft launch | 2 weeks | 10–20 local businesses in Bonabéri/Douala, a few creators | They print and use codes; feedback collected in person | No SEV-1/2; top 5 feedback items triaged |
| Public | Ongoing | Search, social channels, word of mouth | Tool completion rate stable; Lighthouse budgets hold under real traffic | — |

## 3. Communication

- **Message:** "Free QR codes with your logo, no account, no trial. Works on your phone." Origin story on the about page.
- **Channels:** WhatsApp groups and status, LinkedIn, Facebook pages of local business associations, developer communities in Cameroon; French and English versions.

## 4. Risks during launch

| Risk | Response |
| --- | --- |
| A design that doesn't scan in print | Hotfix the engine rule; contact affected soft-launch users personally |
| Traffic spike | Static pages cached by Cloudflare; no server dependency for tools |
| Negative feedback on French wording | Native-speaker review before public phase |

## 5. Post-launch review (4 weeks after public)

Metrics baselines recorded in the roadmap; feedback themes; M2 scope adjustments as ADRs or PRD changes; retrospective notes in the vault.

## 6. Change log

| Version | Date | Change |
| --- | --- | --- |
| 1.0 | 2026-11-04 | First version |
| 1.1 | 2026-12-19 | Removed the M2 email waitlist; it had no PRD requirement or story |
