---
type: resource
idea: "[[AI App Security Audits]]"
source: "[[Free Repo Offer Playbook]]"
created: 2026-11-04
tags: [business-idea, prompts, ai-app-security-audits]
---
# AI App Security Audits - Prompts

Copy-paste kit for [[AI App Security Audits]], verbatim from [[Free Repo Offer Playbook]]. Replace every `{PLACEHOLDER}` before running. Lead pulls and outreach shared by every idea from this source are in [[Free Repo Offer Playbook - Shared Toolkit]].

> [!note] The buyers, prices and wording target US businesses. Adapt them (language, currency, channels like WhatsApp) under *My variants* and keep the originals intact.

## Claude Code setup prompt

```
Install the open-source Cloudflare security audit skill from https://github.com/cloudflare/security-audit-skill into Claude Code. Read the README and tell me in plain English what each of its 6 phases checks.

Then run a security audit for a client called {CLIENT_NAME}:

1. Confirm that {WRITTEN_PERMISSION_FILE} exists before you do anything. If it doesn't, stop and tell me.
2. Audit only the codebase at {REPO_PATH_OR_URL} and the environments the client listed in {SCOPE_NOTES}. Never touch anything outside that scope.
3. Run all 6 phases of the skill. Only report findings you've verified. Mark anything you suspect but can't confirm as "needs review" instead of calling it a hole.
4. Write a plain-English report for a non-technical founder: a one-paragraph summary, then each confirmed hole with what it is, why it matters, how bad it is (high, medium, low), and the exact fix.
5. Save it as "{CLIENT_NAME} - Security Audit - {DATE}" and log the Claude usage cost of this audit so I can track my margin.

Explain each step in plain English before you run it. I'm not a developer.
```

## treg lead prompt

```
Using treg, build me a lead list.

Companies: find software companies and apps that launched in the last 12 months, with 1 to 10 staff and a live app with paying users. Prioritize apps built on Lovable, Bolt, Replit, or Cursor.
People: find the person whose title contains founder, CEO, or CTO.
For each person return: first name, last name, title, company, app URL, launch date, and a verified work email.

Show me the tools you'll use and the cost per record before you run it. Pull 100 records into a Google Sheet called "Security Audit Leads". Skip anyone without a verified email. Do not send any emails.
```

## Lead magnet: 7 holes in AI-built apps checklist

```
7 HOLES IN AI-BUILT APPS (check yours in 10 minutes)

1. API keys in the front end. Open your live site, view the page source, and search for "key" or "secret". If a paid API key shows up, anyone can use it on your bill.
2. An open database. Can a logged-out user read or write rows? Check your database's access rules for every table.
3. Admin pages with no login check. Try your admin URLs in a private browser window.
4. Users who can see each other's data. Log in as user A and change the ID in a URL or request to user B's.
5. Forms with no limits. Can someone submit your signup or contact form 1,000 times a minute?
6. Secrets committed to GitHub. Search your repo history for .env files and passwords.
7. Old packages with known holes. When did anyone last update your dependencies?

Found one? Reply and I'll walk you through the fix.
```

## Cold email

```
Subject: 7 holes in apps built on {PLATFORM}

Hi {FIRST_NAME},

Congrats on launching {APP_NAME}. Apps built fast with AI tools tend to ship with the same handful of security holes, so I put them on one page. It's below, free, and takes about 10 minutes to check.

{CHECKLIST}

If you'd rather have it done for you: I run a full audit and send back a plain-English report of every confirmed hole plus the exact fix. I never test a live app without written permission from you first.

Want me to send over what that looks like?

{MY_NAME}
```

## My variants

%% Your adapted prompts, emails or WhatsApp messages. %%
