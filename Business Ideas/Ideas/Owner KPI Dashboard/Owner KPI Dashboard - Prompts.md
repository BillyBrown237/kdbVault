---
type: resource
idea: "[[Owner KPI Dashboard]]"
source: "[[Free Repo Offer Playbook]]"
created: 2026-11-04
tags: [business-idea, prompts, owner-kpi-dashboard]
---
# Owner KPI Dashboard - Prompts

Copy-paste kit for [[Owner KPI Dashboard]], verbatim from [[Free Repo Offer Playbook]]. Replace every `{PLACEHOLDER}` before running. Lead pulls and outreach shared by every idea from this source are in [[Free Repo Offer Playbook - Shared Toolkit]].

> [!note] The buyers, prices and wording target US businesses. Adapt them (language, currency, channels like WhatsApp) under *My variants* and keep the originals intact.

## Claude Code setup prompt

```
Deploy the open-source Metabase business intelligence tool from https://github.com/metabase/metabase on a small cloud server using Docker. Credentials go in a .env file, never in code.

Then build an owner dashboard for a client called {CLIENT_NAME}:

1. Connect these data sources: {QUICKBOOKS_EXPORT_OR_CONNECTION}, {CRM}, and {AD_ACCOUNTS}. If a source can't connect directly, set up a daily export to a Google Sheet or database that Metabase can read.
2. Build one dashboard with these key numbers: {KEY_NUMBERS} (for example cash on hand, close rate, gross margin, revenue this month vs last, ad spend vs leads).
3. Show each number with this week, last week, and the trend over 12 weeks.
4. Every Monday at 7am, email {OWNER_EMAIL} a short overview: each number, what changed, and the one thing worth looking at this week.
5. If any data source fails to update, email me at {MY_EMAIL} instead of sending stale numbers.

Explain each step in plain English before you run it. I'm not a developer.
```

## treg lead prompt

```
Using treg, build me a lead list.

Companies: search job postings for "reporting analyst", "business analyst", or "data analyst" at contractors, multi-location clinics, distributors, and manufacturers.
Filter: keep only companies with 20 to 100 staff, and $2M to $20M in revenue where available.
People: find the person whose title contains owner, CEO, COO, or controller.
For each person return: first name, last name, title, company, website, the job title they're hiring for, and a verified work email.

Show me the tools you'll use and the cost per record before you run it. Pull 100 records into a Google Sheet called "Metabase Leads". Skip anyone without a verified email. Do not send any emails.
```

## Cold email

```
Subject: your 5 Monday numbers

Hi {FIRST_NAME},

Saw {COMPANY_NAME} is hiring a {JOB_TITLE}. Quick question before you fill it: what are the 5 numbers you check every Monday?

Send them over and I'll mock up a dashboard with all 5 in one place, free. It pulls from QuickBooks, your CRM, and your ad accounts, and lands in your inbox every Monday morning.

{MY_NAME}
```

## My variants

%% Your adapted prompts, emails or WhatsApp messages. %%
