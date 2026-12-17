---
type: brief
project: "[[Site Checker]]"
status: draft
version: 0.2
owner: Aniki
created: 2026-11-14
updated: 2026-11-14
tags: [site-checker, brief]
---
# Site Checker - Brief

| | |
| --- | --- |
| **Status** | Draft |
| **Owner** | Aniki |
| **Client / sponsor** | Internal tool for [[AI-Built Site Fixes]] |
| **Downstream** | [[Site Checker - Backlog]] |

## 1. Problem and goal

Finding prospects for [[AI-Built Site Fixes]] means checking each site by hand: compare the HTML the server sends with the rendered page, look at titles, sitemap and robots.txt, find a way to contact the owner, then write a message. On 2026-11-14 that took one browser session per site. Prospecting is planned at 1.5 hours a day.

**Goal:** paste a list of URLs and get, for each site, verified findings, a qualified yes or no, the owner's contact routes and a draft first message. Later (M2), re-check client sites for monthly care.

## 2. Scope

**In scope (M1)**
- Server HTML and rendered-page measurements, and the render gap between them
- Sitemap and robots.txt checks
- Contact routes published on the site
- Passive security checks (see [[SCK-ADR-002 - Passive checks for prospects, authorized checks only with a scope file|ADR-002]])
- Qualification, a plain-English finding, report files and a draft first message

**Out of scope**
- Finding the prospects' URLs (stays manual or done with Claude)
- Sending messages: the tool drafts, Aniki sends
- Authorized security testing: M2, and only with a scope file
- A web dashboard: after M1, if the command line proves too slow to use

## 3. Requirements

| ID | Requirement | Priority | Verified by |
| --- | --- | --- | --- |
| FR-001 | Read URLs from a text file or the command line; normalize them (scheme, trailing slash) and remove duplicates | Must | Unit tests |
| FR-002 | Measure the server HTML: visible word count, link count, H1 count, structured-data blocks, title and its length, meta description and its length, canonical, social image | Must | Unit tests on saved HTML samples |
| FR-003 | Render the page in a headless browser, take the same measurements, and report the render gap | Must | Integration test on a local client-rendered sample page |
| FR-004 | Check `/sitemap.xml` (status, URL count) and `/robots.txt` (status) | Must | Unit tests with a stub HTTP server |
| FR-005 | List the contact routes published on the rendered page: contact page, email link, LinkedIn, X, Instagram, YouTube | Must | Unit tests on saved HTML samples |
| FR-006 | Passive security checks: secret-key patterns in the page's own scripts, security headers, HTTPS redirect, mixed content, source maps referenced by the page's scripts | Should | Unit tests with planted fake keys and headers |
| FR-007 | Qualify each site with explicit rules and write a plain-English finding that claims no more than was measured | Must | Unit tests on rule inputs; manual review of 10 findings |
| FR-008 | Write a summary CSV and one Markdown report per site. Rows reach the vault Leads note only after Aniki has verified them | Must | Manual check of the CSV; verified rows paste into the vault Leads note |
| FR-009 | Fill the first-message template with the site's finding and owner details | Should | Manual review |
| FR-010 | Run authorized checks only when a valid scope file names the target | Could (M2) | Unit tests: refuses without a scope file, an expired one, or a target not listed |
| NFR-001 | Fetch politely: one request at a time per host, a short delay between requests, an honest User-Agent with a contact address, and no fetch of a path robots.txt disallows | Must | Unit tests; request log review |
| NFR-002 | Send only GET and HEAD requests to sites without a scope file; never use, test or store a found secret in full (show at most its first 6 characters) | Must | Unit tests; code review |
| NFR-003 | Check 20 sites in under 10 minutes on Aniki's laptop (target, not measured) | Should | Timed run |
| NFR-004 | Store only the contact routes a site publishes; no personal data in logs (see [[Site Checker - Data Protection Impact Assessment\|DPIA]]) | Must | Code review; log review |

## 4. Constraints and assumptions

- **Deadline / budget:** M1 in about 2 days of Aniki's 4 daily hours (Claude's proposal, not agreed), alongside 5 messages a day. Cost: zero apart from time.
- **Technology:** C# on .NET 11 (Aniki's new PC), Playwright for .NET, AngleSharp, per [[SCK-ADR-001 - Version 1 is a .NET command-line tool using Playwright|ADR-001]]. Code follows the [[Engineering Standards]].
- **Assumptions:** the prospects' sites are public and need no login; the checks that found the two qualified prospects on 2026-11-14 ([[AI-Built Site Fixes - Leads]]) are the ones worth automating.

## 5. Success criteria

- Run on prospects L1 and L2, the tool reproduces the manual findings of 2026-11-14: server HTML with 0 words and 0 links; 513 and 782 words after rendering.
- Aniki's daily prospecting stays within 1.5 hours while producing 5 qualified prospects.
- No complaint from a site owner about the tool's traffic.

## Open questions

| # | Question | Owner | Needed by |
| --- | --- | --- | --- |
| 1 | Which .NET version? **Answered 2026-11-14:** .NET 11, on the new PC | Aniki | Done |
| 2 | Where do results go? **Answered 2026-11-14:** CSV first; verified rows then go to the vault | Aniki | Done |
| 3 | Is 2 days for M1 realistic alongside the daily messages? | Aniki | Now |
| 4 | Is the vault's git backup pushed to a remote? **Answered 2026-11-14:** local for now; will be pushed later (see the DPIA) | Aniki | Done |

## Change log

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-11-14 | First draft, written with Claude |
| 0.2 | 2026-11-14 | Open questions 1, 2 and 4 answered; FR-008: CSV first, vault after verification; .NET 11 |
