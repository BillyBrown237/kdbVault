---
type: resource
idea: "[[Faster Invoice Collections]]"
source: "[[Free Repo Offer Playbook]]"
created: 2026-11-04
tags: [business-idea, prompts, faster-invoice-collections]
---
# Faster Invoice Collections - Prompts

Copy-paste kit for [[Faster Invoice Collections]], verbatim from [[Free Repo Offer Playbook]]. Replace every `{PLACEHOLDER}` before running. Lead pulls and outreach shared by every idea from this source are in [[Free Repo Offer Playbook - Shared Toolkit]].

> [!note] The buyers, prices and wording target US businesses. Adapt them (language, currency, channels like WhatsApp) under *My variants* and keep the originals intact.

## Claude Code setup prompt

```
Self-host the open-source Invoice Ninja platform from https://github.com/invoiceninja/invoiceninja on a small cloud server using Docker. Credentials and payment processor keys go in a .env file, never in code.

Then set up collections for a client called {CLIENT_NAME}:

1. Import their open invoices from {AR_EXPORT_FILE} and connect {PAYMENT_PROCESSOR} so every invoice has a payment link.
2. Set automatic reminders at 3, 7, 14, and 30 days past due, written in the client's tone using {TONE_NOTES}.
3. For anything still unpaid after 30 days, draft a firmer escalation email for the client to review. Never send an escalation without the client approving it.
4. Every Monday, email {OWNER_EMAIL} a short report: total outstanding, who owes what, how many days late, and what got paid last week.

Explain each step in plain English before you run it. I'm not a developer.
```

## treg lead prompt

```
Using treg, build me a lead list.

Companies: search job postings for "billing coordinator", "accounts receivable", or "collections specialist" at contractors, B2B service firms, manufacturers, and distributors.
Filter: keep only companies with 10 to 100 staff.
People: find the person whose title contains owner, controller, or office manager.
For each person return: first name, last name, title, company, website, industry, the job title they're hiring for, and a verified work email.

Show me the tools you'll use and the cost per record before you run it. Pull 100 records into a Google Sheet called "Invoice Ninja Leads". Skip anyone without a verified email. Do not send any emails.
```

## Cold email

```
Subject: AR over 60 days?

Hi {FIRST_NAME},

What's {COMPANY_NAME}'s accounts receivable over 60 days right now?

If the answer makes you wince, I set up a system that sends every invoice with a payment link, reminds late payers at 3, 7, 14, and 30 days, drafts the firmer emails for you to approve, and sends you a Monday report of who owes you what.

Reply with the number and I'll send you a sample reminder sequence built for {INDUSTRY}.

{MY_NAME}
```

## My variants

%% Your adapted prompts, emails or WhatsApp messages. %%
