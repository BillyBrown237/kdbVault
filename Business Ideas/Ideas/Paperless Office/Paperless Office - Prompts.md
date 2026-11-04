---
type: resource
idea: "[[Paperless Office]]"
source: "[[Free Repo Offer Playbook]]"
created: 2026-11-04
tags: [business-idea, prompts, paperless-office]
---
# Paperless Office - Prompts

Copy-paste kit for [[Paperless Office]], verbatim from [[Free Repo Offer Playbook]]. Replace every `{PLACEHOLDER}` before running. Lead pulls and outreach shared by every idea from this source are in [[Free Repo Offer Playbook - Shared Toolkit]].

> [!note] The buyers, prices and wording target US businesses. Adapt them (language, currency, channels like WhatsApp) under *My variants* and keep the originals intact.

## Claude Code setup prompt

```
Deploy the open-source Paperless-ngx document system from https://github.com/paperless-ngx/paperless-ngx on a small cloud server using Docker. Credentials go in a .env file, never in code. Set up nightly backups to a separate location so the archive survives if the server dies.

Then set it up for a client called {CLIENT_NAME}:

1. Create tags and document types that match how they file things today: {CURRENT_FILING_CATEGORIES}.
2. Set up a scan inbox at {SCAN_INBOX} so every new scan gets read, tagged, and filed automatically.
3. Import the first batch of scanned files from {BULK_SCAN_FOLDER} and report how many were filed, and how many need a human to check the tags.
4. Build a simple way for the client to ask Claude questions across the whole archive, like "find the 2021 lease for 14 Main St" or "which clients sent engagement letters last March", with a link to the source document in every answer.
5. Never delete an original file.

Explain each step in plain English before you run it. I'm not a developer.
```

## treg lead prompt

```
Using treg, build me a lead list in two tabs.

Tab one: search job postings for "file clerk", "records clerk", or "document clerk" at CPA firms, law firms, property managers, and title companies.
Tab two: search Google Maps for CPA firms, law firms, and property managers in {CITY}.
Filter both tabs to companies with 5 to 50 staff.
People: find the person whose title contains managing partner or office manager.
For each person return: first name, last name, title, company, website, and a verified work email.

Show me the tools you'll use and the cost per record before you run it. Pull 50 records per tab into a Google Sheet called "Paperless Leads". Skip anyone without a verified email. Do not send any emails.
```

## Cold email

```
Subject: a file from 2021

Hi {FIRST_NAME},

Quick question: how long does it take your team to find a file from 2021?

{MY_NAME}

---

(Reply to send when they answer)

That's what I hear from most {FIRM_TYPE} offices. Here's a 2-minute video of a demo archive where any file comes up in about 10 seconds, and you can ask it questions in plain English: {LOOM_LINK}

I can get your old files digitized, new files filed automatically, and the whole archive searchable within 30 days. Worth a quick call?
```

## My variants

%% Your adapted prompts, emails or WhatsApp messages. %%
