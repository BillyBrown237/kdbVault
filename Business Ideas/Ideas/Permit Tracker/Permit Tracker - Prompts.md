---
type: resource
idea: "[[Permit Tracker]]"
source: "[[Local Business Repo Playbook]]"
created: 2026-11-04
tags: [business-idea, prompts, permit-tracker]
---
# Permit Tracker - Prompts

Copy-paste kit for [[Permit Tracker]], verbatim from [[Local Business Repo Playbook]]. Replace every `{PLACEHOLDER}` before running. Lead pulls and outreach shared by every idea from this source are in [[Local Business Repo Playbook - Shared Toolkit]].

> [!note] The buyers, prices and wording target US businesses. Adapt them (language, currency, channels like WhatsApp) under *My variants* and keep the originals intact.

## Claude Code setup prompt

```
Install the open-source browser-use AI browser agent from https://github.com/browser-use/browser-use on a small cloud server. API keys and any portal logins go in a .env file. Never hardcode them, and never print them in logs.

Then build a permit tracker for a client called {CLIENT_NAME}:

1. Read the list of active permits from a Google Sheet called "{CLIENT_NAME} - Permits" with columns: permit number, address, city or county, portal URL, current status, last checked.
2. Every day at 7am, visit each portal, log in if needed, look up each permit, and read its current status plus any new inspection results or comments.
3. Update the sheet with the new status and the time it was checked.
4. If any status changed, text the project manager at {PM_PHONE} with the address, permit number, old status, new status, and what to do next.
5. If a portal is down or the bot can't find a permit, flag it in the sheet and text me at {MY_PHONE} instead of guessing.
6. Only read. Never submit, edit, or pay for anything on a portal.

Explain each step in plain English before you run it. I'm not a developer.
```

## treg lead prompt

```
Using treg, build me a lead list.

Companies: search job postings for "permit coordinator", "permit technician", or "permit runner" at home builders, remodelers, solar installers, and pool builders.
People: at each company, find the owner or operations manager.
For each person return: first name, last name, title, company, website, the cities they build in if listed, and a verified work email.

Show me the tools you'll use and the cost per record before you run it. Pull 100 records into a Google Sheet called "Permit Tracker Leads". Skip anyone without a verified email.
```

## Cold email

```
Subject: hours on permit portals?

Hi {FIRST_NAME},

Quick question: how many hours a week does your team spend refreshing city and county permit portals?

Saw you're hiring a {JOB_TITLE}, so I'm guessing it's a lot.

I set up a bot that checks every portal you work in each morning, updates one spreadsheet, and texts your PM the moment a permit clears or an inspection result posts. Inspections get booked the same day, and jobs start sooner.

Worth a 15-minute look?

{MY_NAME}
```

## My variants

%% Your adapted prompts, emails or WhatsApp messages. %%
