---
type: resource
idea: "[[Customer Win-Back Emails]]"
source: "[[Local Business Repo Playbook]]"
created: 2026-11-04
tags: [business-idea, prompts, customer-win-back-emails]
---
# Customer Win-Back Emails - Prompts

Copy-paste kit for [[Customer Win-Back Emails]], verbatim from [[Local Business Repo Playbook]]. Replace every `{PLACEHOLDER}` before running. Lead pulls and outreach shared by every idea from this source are in [[Local Business Repo Playbook - Shared Toolkit]].

> [!note] The buyers, prices and wording target US businesses. Adapt them (language, currency, channels like WhatsApp) under *My variants* and keep the originals intact.

## Claude Code setup prompt

```
Deploy the open-source ListMonk newsletter manager from https://github.com/knadh/listmonk for me using Docker on the cheapest cloud server that keeps it running around the clock. I'll paste my server login and my email sending service's SMTP details into a .env file. Never hardcode credentials.

Then set up a customer win-back system for a client called {CLIENT_NAME}:

1. Import their past customer list from {CSV_FILE} with columns: first name, email, last visit date, service bought.
2. Create a segment called "Lapsed" for everyone whose last visit was more than {MONTHS} months ago.
3. Write a 3-email comeback sequence in the client's voice using the details in {CLIENT_NOTES}:
   - Email 1 (day 0): "we miss you" plus one reason to come back now.
   - Email 2 (day 3): a specific offer: {OFFER}.
   - Email 3 (day 7): last call on the offer, with a direct booking link: {BOOKING_LINK}.
4. Every email must include an unsubscribe link and the business's physical address.
5. Set up bounce handling so bad addresses get removed automatically.
6. Create a reusable campaign template for the 2 campaigns a month to the full list.
7. Send every email to me at {MY_EMAIL} as a test before anything goes to customers.

Explain each step in plain English before you run it. I'm not a developer. Ask me before making any decision that costs money.
```

## treg lead prompt

```
Using treg, build me a lead list.

Companies: search Google Maps for dentists, HVAC companies, med spas, and gyms in {CITY}.
Filter: keep only businesses with 300 or more Google reviews.
People: at each business, find the owner or office manager.
For each person return: first name, last name, title, business name, website, Google review count, and a verified work email.

Show me the tools you'll use and the cost per record before you run it. Pull 100 records into a Google Sheet called "ListMonk Leads". Skip anyone without a verified email.
```

## Cold email

```
Subject: your {REVIEW_COUNT} reviews

Hi {FIRST_NAME},

{BUSINESS_NAME} has {REVIEW_COUNT} Google reviews. That usually means thousands of past customers sitting in your booking software.

Quick question: when did you last email them?

I run a simple win-back program. Three emails go to everyone who hasn't been in for a while, then two campaigns a month to your whole list. These people already know you and have already paid you, so they're the easiest bookings you'll get all year.

Want me to write the first comeback email so you can see what it'd look like? No cost. Just reply "yes."

{MY_NAME}
```

## My variants

%% Your adapted prompts, emails or WhatsApp messages. %%
