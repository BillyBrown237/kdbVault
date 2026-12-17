---
type: adr
project: "[[Site Checker]]"
adr: "002"
status: proposed
date: 2026-11-14
deciders: [Aniki]
tags: [site-checker, adr]
---
# ADR-002 · Passive checks for prospects, authorized checks only with a scope file

**Status:** proposed · **Date:** 2026-11-14 · **Deciders:** Aniki · [[Site Checker - Decision Log|Decision log]]

## Context and problem

The tool checks two kinds of sites: prospects, who have given no permission, and clients, who have. Some useful security checks (probing `/.env` or `/.git`, testing database access rules, trying admin pages) go beyond what a visitor's browser receives. Running those against a site without permission is unauthorized testing. The rule must hold even when Aniki is tired or in a hurry.

## Decision drivers

- Never test a site beyond what a visitor receives without written permission
- The rule should be enforced by the code, not by memory
- Passive findings should still be strong enough to open a conversation

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| Passive checks only, in every mode | Simplest; no risk of misuse | Can't deliver the security part of the fix pack or monthly care |
| A command-line flag to switch on authorized checks | Easy to build | One typo or habit away from testing a prospect without permission |
| Authorized checks need a scope file naming the target, the allowed checks, the approver and an expiry date | Permission recorded in writing and checked by the code; expires on its own | A little more work per client |

## Decision

We choose **authorized checks need a scope file**. Without a valid scope file listing the exact host, the tool sends only GET and HEAD requests for what the page itself references, and the robots.txt and sitemap.xml files. A found secret is never used or tested and is stored masked (first 6 characters at most).

## Consequences

- Good: the permission rule of [[AI App Security Audits#Issues to resolve|AI App Security Audits]] is enforced in code.
- Good: each client's scope file doubles as the written record of what was agreed.
- Bad: no source maps, `.env` or `.git` probing on prospects, so some findings are missed.

## Confirmation

- Unit tests in SCK-113: the authorized checks refuse to run with no scope file, an expired one, or a host not listed.
- Code review of every new check: is it passive? If not, it goes behind the scope file.

## Links

- [[Site Checker - Brief]]
- [[AI App Security Audits]]
