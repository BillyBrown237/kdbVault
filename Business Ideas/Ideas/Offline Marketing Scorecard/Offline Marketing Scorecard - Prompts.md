---
type: resource
idea: "[[Offline Marketing Scorecard]]"
source: "[[Free Repo Offer Playbook]]"
created: 2026-11-04
tags: [business-idea, prompts, offline-marketing-scorecard]
---
# Offline Marketing Scorecard - Prompts

Copy-paste kit for [[Offline Marketing Scorecard]], verbatim from [[Free Repo Offer Playbook]]. Replace every `{PLACEHOLDER}` before running. Lead pulls and outreach shared by every idea from this source are in [[Free Repo Offer Playbook - Shared Toolkit]].

> [!note] The buyers, prices and wording target US businesses. Adapt them (language, currency, channels like WhatsApp) under *My variants* and keep the originals intact.

## Claude Code setup prompt

```
Help me set up Dub (https://github.com/dubinc/dub.link) for offline marketing tracking. I'm using Dub's cloud plan, not self-hosting. API keys go in a .env file, never in code.

For a client called {CLIENT_NAME}, a {BUSINESS_TYPE} in {SERVICE_AREA}:

1. Create one short link and QR code per offline channel in {CHANNEL_LIST} (each mailer drop, each yard sign batch, each truck), all pointing to {LANDING_PAGE_OR_BOOKING_LINK}.
2. Name every link so I can tell exactly where it was printed: {CLIENT_SHORT_NAME}-{CHANNEL}-{MONTH}.
3. Export the QR codes as print-ready files to {OUTPUT_FOLDER}.
4. On the 1st of every month, pull clicks and conversions per link and write a one-page report: which channels drove calls or bookings, what each cost from {SPEND_SHEET}, and which to cut or double.

Explain each step in plain English before you run it. I'm not a developer.
```

## treg lead prompt

```
Using treg, build me a lead list.

Companies: run a Google Maps search for HVAC, roofing, and plumbing companies in {METRO_AREA}. Add a second tab for real estate teams in the same area.
Filter: keep only companies with 10 to 50 staff.
People: find the person whose title contains owner or marketing manager.
For each person return: first name, last name, title, company, website, and a verified work email.

Show me the tools you'll use and the cost per record before you run it. Pull 100 records into a Google Sheet called "Dub Leads". Skip anyone without a verified email. Do not send any emails.
```

## Cold email

```
Subject: your last 3 mailers

Hi {FIRST_NAME},

Which of {COMPANY_NAME}'s last 3 mailers made money?

Most owners I ask can't say. The phone rings and nobody knows if it was the truck, the mailer, or the yard sign.

I put a unique QR code or link on every mailer, sign, and truck wrap, then send you a one-page report every month showing which ones bring in calls. You cut what doesn't work and double what does.

If you knew which mailer made money, would you spend differently?

{MY_NAME}
```

## My variants

%% Your adapted prompts, emails or WhatsApp messages. %%
