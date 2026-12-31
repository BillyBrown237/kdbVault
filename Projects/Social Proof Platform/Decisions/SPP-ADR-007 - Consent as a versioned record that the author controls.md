---
type: adr
project: "[[Social Proof Platform]]"
adr: "SPP-ADR-007"
status: accepted
owner: Aniki
created: 2026-12-29
updated: 2026-12-29
tags: [social-proof-platform, adr]
---
# SPP-ADR-007: Consent as a versioned record that the author controls

**Status:** Accepted 2026-12-29 · Back to [[Social Proof Platform - Decision Log|Decision Log]]

## Context
The product publishes people's names, words and faces. Permission has to be provable and reversible.

## Options considered

| Option | For | Against |
| --- | --- | --- |
| A. Separate consent record, plus a private manage link | Provable; the author can act without an account or our help | Slightly more to build |
| B. A yes/no field on the testimonial | Trivial | Cannot prove what was agreed |
| C. Author accounts | Strong identity | Kills completion rates |

## Decision
**A.** The record stores the exact text version, language, time and purposes. Withdrawal is final and overrides the business's approval.

## Consequences
- A business cannot republish a withdrawn testimonial; it has to ask again
- The manage link is a secret, so only its hash is stored
- If the author gave no email and lost the link, they use the report form and support checks the request
