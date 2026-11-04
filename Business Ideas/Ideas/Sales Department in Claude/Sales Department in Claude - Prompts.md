---
type: resource
idea: "[[Sales Department in Claude]]"
source: "[[Free Repo Offer Playbook]]"
created: 2026-11-04
tags: [business-idea, prompts, sales-department-in-claude]
---
# Sales Department in Claude - Prompts

Copy-paste kit for [[Sales Department in Claude]], verbatim from [[Free Repo Offer Playbook]]. Replace every `{PLACEHOLDER}` before running. Lead pulls and outreach shared by every idea from this source are in [[Free Repo Offer Playbook - Shared Toolkit]].

> [!note] The buyers, prices and wording target US businesses. Adapt them (language, currency, channels like WhatsApp) under *My variants* and keep the originals intact.

## Claude Code setup prompt

```
Clone Anthropic's open-source knowledge work plugins from https://github.com/anthropics/knowledge-work-plugins and show me what the sales plugin includes.

Then customize the sales plugin for a client called {CLIENT_NAME}, running on their own Claude {TEAM_OR_ENTERPRISE} plan:

1. Connect it to their CRM: {HUBSPOT_OR_CLOSE}.
2. Load their sales playbook from {PLAYBOOK_FILE}: who they sell to, their offers and pricing, common objections, and how they qualify.
3. Call prep: before every meeting on a rep's calendar, write a one-page brief on the company and the person, the deal's CRM history, and 3 questions to ask.
4. Follow-ups: after every call, draft a follow-up email from the rep's notes for the rep to review and send. Never send anything on its own.
5. Monday pipeline review: every Monday at 7am, summarize every open deal for {SALES_LEADER_EMAIL}: stage, last touch, next step, and which deals are stalling.

Explain each step in plain English before you run it. I'm not a developer.
```

## treg lead prompt

```
Using treg, build me a lead list.

Companies: use a tech stack lookup to find companies using HubSpot or Close as their CRM. Prioritize SaaS, MSPs, logistics, staffing, and startups.
Filter: keep only companies with 20 to 200 staff that are hiring SDRs or account executives right now.
People: find the person whose title contains VP of Sales, Head of Sales, or Revenue Operations.
For each person return: first name, last name, title, company, website, CRM, the sales role they're hiring for, and a verified work email.

Show me the tools you'll use and the cost per record before you run it. Pull 100 records into a Google Sheet called "Sales Plugin Leads". Skip anyone without a verified email. Do not send any emails.
```

## Cold email

```
Subject: call brief on {COMPANY_NAME}

Hi {FIRST_NAME},

Saw you're hiring {ROLE}s. Below is the call brief your reps would get before a meeting with a company like yours. I wrote it about {COMPANY_NAME}.

{SAMPLE_CALL_BRIEF}

I set this up inside Claude, wired into {CRM} and your playbook: a brief like this before every call, a follow-up drafted after, and a pipeline review every Monday. Prep goes from 20 minutes to about 2.

Worth 15 minutes to see it on one of your real deals?

{MY_NAME}
```

## My variants

%% Your adapted prompts, emails or WhatsApp messages. %%
