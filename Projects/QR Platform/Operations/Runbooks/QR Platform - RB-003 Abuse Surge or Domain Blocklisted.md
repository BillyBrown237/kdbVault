---
type: runbook
project: "[[QR Platform]]"
id: RB-003
status: draft
owner: Aniki
created: 2026-11-04
updated: 2026-11-04
tags: [qr-platform, operations, runbook]
---
# QR Platform - RB-003 Abuse Surge or Domain Blocklisted

| | |
| --- | --- |
| **Severity** | SEV-2 (SEV-1 if a major browser blocks SHORT_DOMAIN) |
| **Process** | [[QR Platform - Incident Response]] |
| **Last tested** | Not yet: exercise during M0 or the next game day |

## When to use
Abuse-rate guardrail spike; many reports; daily reputation check finds `SHORT_DOMAIN` on a blocklist; browsers show a warning for our links.

## Diagnose
1. Admin queue: which codes, accounts and destinations are involved? Shared destination domain, sign-up burst, same country?
2. Check listings: Google Safe Browsing site status for `SHORT_DOMAIN`, major DNS blocklists, email blocklists.

## Mitigate
1. Block the abusive codes and restrict the accounts (DD-007 ladder steps 3–4); confirm the warning page shows within one minute.
2. Temporarily tighten creation limits for T0/T1 accounts in the `FairUse` configuration (never scan limits).
3. If a destination domain is shared across accounts, add it to the internal deny list.
4. Request review/delisting from each blocklist with a description of the action taken.
5. If browsers block the whole domain for long: communicate on the status page; consider re-issuing the most affected legitimate users' links on a backup short domain only as a last resort (requires reprinting, so avoid).

## Verify and close
No new abusive codes for 24 hours; delisting confirmed; restore normal limits gradually; postmortem with new detection rules as action items.

## After
Record the timeline in the incident note; write a postmortem if SEV-1/2 ([[QR Platform - Postmortem Template]]); turn follow-ups into backlog stories.
