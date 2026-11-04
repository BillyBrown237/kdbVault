---
type: resource
idea: "[[Bills Without Typing]]"
source: "[[Local Business Repo Playbook]]"
created: 2026-11-04
tags: [business-idea, prompts, bills-without-typing]
---
# Bills Without Typing - Prompts

Copy-paste kit for [[Bills Without Typing]], verbatim from [[Local Business Repo Playbook]]. Replace every `{PLACEHOLDER}` before running. Lead pulls and outreach shared by every idea from this source are in [[Local Business Repo Playbook - Shared Toolkit]].

> [!note] The buyers, prices and wording target US businesses. Adapt them (language, currency, channels like WhatsApp) under *My variants* and keep the originals intact.

## Claude Code setup prompt

```
Install IBM's open-source Docling document parser from https://github.com/docling-project/docling on this machine.

Then build me an invoice entry workflow for a client called {CLIENT_NAME}:

1. Watch the folder {INBOX_FOLDER} for new bills (PDFs, scans, and phone photos).
2. Run each one through Docling and extract: vendor, invoice number, invoice date, due date, line items, subtotal, tax, and total.
3. Code each bill to a vendor and an expense account using the chart of accounts in {CHART_OF_ACCOUNTS_FILE}. If you're not sure, mark it "needs review" instead of guessing.
4. Write every bill to a Google Sheet called "{CLIENT_NAME} - Bill Review" with a column called "Approved".
5. Only after a human marks a bill "Approved", prepare it in a format QuickBooks can import. Never post anything to QuickBooks without approval.
6. Count the documents processed each month so I can bill $1 per document over 300.

Explain each step in plain English before you run it. I'm not a developer.
```

## treg lead prompt

```
Using treg, build me two lead lists.

List one: companies with 10 to 100 employees posting jobs for "accounts payable clerk", "AP clerk", or "data entry". Prioritize contractors and construction companies.
List two: bookkeeping and accounting firms in {REGION}.
People: title contains controller, owner, or managing partner.
For each person return: first name, last name, title, company, website, the job title they're hiring for (list one only), and a verified work email.

Show me the tools you'll use and the cost per record before you run it. Pull 50 records per list into a Google Sheet called "Docling Leads" with one tab per list. Skip anyone without a verified email.
```

## Cold email

```
Subject: your AP clerk posting

Hi {FIRST_NAME},

Saw you're hiring for {JOB_TITLE}. Before you fill it, can I show you something?

I set up a system that reads your bills (PDFs, scans, even phone photos), codes each one to the right vendor and account, and queues it for your approval before it goes into QuickBooks. A human still signs off on every bill. Nobody types them in anymore.

Send me 10 mock invoices (not real ones) and I'll send back a video of a fully filled-out sheet in under 10 minutes.

{MY_NAME}
```

## My variants

%% Your adapted prompts, emails or WhatsApp messages. %%
