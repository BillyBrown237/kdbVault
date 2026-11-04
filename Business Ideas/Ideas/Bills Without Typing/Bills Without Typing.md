---
type: business-idea
idea: Bills Without Typing
summary: "Nobody types bills in anymore; a human just approves them."
status: Idea
my_fit:
my_setup_xaf:
my_monthly_xaf:
pricing: Retainer + usage
category: Finance operations
tool: Docling
repo: https://github.com/docling-project/docling
license: "MIT (models have their own licenses)"
src_setup_usd: 1500
src_monthly_usd: 300
src_price: "$1,500 setup + $300/mo for up to 300 docs, then $1 each"
delivery_cost: "The repo is free (source)"
source: "[[Local Business Repo Playbook]]"
source_pick: false
created: 2026-11-04
reviewed: 2026-11-04
tags: [business-idea, bills-without-typing, finance-operations]
---
# Bills Without Typing

**Status** `INPUT[inlineSelect(option(Idea), option(Shortlisted), option(Validating), option(Active), option(Parked), option(Dropped)):status]` · **My fit** `INPUT[inlineSelect(option(1), option(2), option(3), option(4), option(5)):my_fit]`
**My setup price (FCFA)** `INPUT[number:my_setup_xaf]` · **My monthly per client (FCFA)** `INPUT[number:my_monthly_xaf]`

> **The outcome:** Nobody types bills in anymore; a human just approves them.

> [!warning] 4 issues to check before selling: see [[#Issues to resolve]]. Tick each one when you've dealt with it.

From [[Local Business Repo Playbook]] · prompts in [[Bills Without Typing - Prompts]] · my tests in [[Bills Without Typing - Test Log]] · back to [[Business Ideas]]

## At a glance

| | |
| --- | --- |
| What you sell | Bills (PDFs, scans, phone photos) parsed, coded to vendor and account, and queued for the accounting software, with a human approving each one. |
| Who buys (source's target) | Contractors and companies with 10–100 staff hiring AP clerks or data entry staff, plus bookkeeping firms (who can resell it). Contact: controller, owner, managing partner. |
| Source's price (USD, YouTuber pitch) | $1,500 setup + $300/mo for up to 300 docs, then $1 each |
| Source's target math (not a result) | 8 clients = $2,400/mo + $12,000 setup |
| Delivery cost (source) | The repo is free (source) |
| My price | Set it above in FCFA; the hub works out how many clients reach 100,000 FCFA/month |
| Hook (first message) | Ask for 10 mock invoices and send back a Loom of the sheet filling itself in under 10 minutes. |
| Repo | https://github.com/docling-project/docling |
| License | MIT (models have their own licenses) |

## How it works

Docling (started by IBM Research, now in the LF AI & Data Foundation) turns PDFs, scans and photos into clean data. Each bill is extracted (vendor, number, dates, lines, tax, total), coded against the client's chart of accounts (or marked “needs review”), written to an approval sheet, and only approved bills are exported for import.

## Why it could work

Plenty of companies pay a full-time person to type bills. Selling to one bookkeeping firm can mean reselling to all its clients.

## Issues to resolve

Repo checked 2026-11-04: it exists, ~69.8k stars, license MIT (models have their own licenses). Each item below is a risk to clear before selling. Write what you found under it, then tick it.

- [ ] ⚠️ The source's “the repo is free” ignores the AI cost of coding each bill. Measure the cost per document during testing.
- [ ] ⚠️ QuickBooks is the source's target; check what software your buyers use.
- [ ] ⚠️ A human approves every bill; nothing is posted without approval (source rule 7).
- [ ] ⚠️ Never ask prospects for real invoices; use mock ones for the demo (source). Client financial documents are confidential.

## Getting started (from the source)

- [ ] Have Claude Code set up Docling and process 10 sample invoices into a review sheet (see [[Bills Without Typing - Prompts]])
- [ ] Record a Loom of the whole run, start to finish, as your demo asset
- [ ] Pull 100 leads hiring AP clerks or data entry staff, plus bookkeeping firms
- [ ] Offer every lead the 10-mock-invoice demo in your first email
- [ ] Then follow [[Local Business Repo Playbook - Shared Toolkit#Send your first 10|Send your first 10]]
- [ ] Log every test in [[Bills Without Typing - Test Log]]

## My notes

%% Your space: why this one, doubts, ideas, local variants. Claude: never overwrite this section. %%

## Open questions

| # | Question | Answer |
| --- | --- | --- |
| Q1 | Local fit: Cameroonian firms use the SYSCOHADA chart of accounts and software like Sage. Can the export match? | |
| Q2 | Partner with a cabinet comptable in Douala to resell it? | |

## Log

%% Decisions and status changes, newest first. Day-to-day test notes go in the Test Log. %%
- 2026-11-04: added from [[Local Business Repo Playbook]]
