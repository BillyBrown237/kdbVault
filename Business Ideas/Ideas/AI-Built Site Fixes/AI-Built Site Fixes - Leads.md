---
type: resource
idea: "[[AI-Built Site Fixes]]"
created: 2026-11-14
updated: 2026-11-16
tags: [business-idea, leads, ai-built-site-fixes]
---
# AI-Built Site Fixes - Leads

Prospects for [[AI-Built Site Fixes]], one file per day in `Leads/`, named `AI-Built Site Fixes - Leads YYYY-MM-DD`. A prospect is **qualified** only when I've seen a defect on the site myself. Messages sent and replies go in the [[AI-Built Site Fixes - Test Log]].

## Days

| Day | Checked | Qualified | Maybe | Messages |
| --- | --- | --- | --- | --- |
| [[AI-Built Site Fixes - Leads 2026-11-14\|2026-11-14]] | 7 | 3 (L1, L2, L4) | 1 (L3) | L1, L2 sent 2026-11-15 |
| [[AI-Built Site Fixes - Leads 2026-11-15\|2026-11-15]] | 4 | 1 (L5) | 0 | L5 sent 2026-11-15 |
| [[AI-Built Site Fixes - Leads 2026-11-16\|2026-11-16]] | 15 | 8 (L6–L13; 2 verified in Chrome, 6 to verify) | 0 | L6–L13 sent 2026-11-16 |

## Where each prospect stands

Lead numbers (L1, L2…) run across all days and are never reused.

| # | Site | Found | Status | Follow-up due |
| --- | --- | --- | --- | --- |
| L1 | disruptorconfessions.com | [[AI-Built Site Fixes - Leads 2026-11-14\|2026-11-14]] | Sent 2026-11-15 (contact form) | 2026-11-19 |
| L2 | podcast.thekamclub.com | [[AI-Built Site Fixes - Leads 2026-11-14\|2026-11-14]] | Sent 2026-11-15 (LinkedIn) | 2026-11-19 |
| L3 | alpine.vc | [[AI-Built Site Fixes - Leads 2026-11-14\|2026-11-14]] | Maybe | — |
| L4 | eateryhealth.com | [[AI-Built Site Fixes - Leads 2026-11-14\|2026-11-14]] | To verify by hand | — |
| L5 | thatnomadhandyman.com | [[AI-Built Site Fixes - Leads 2026-11-15\|2026-11-15]] | Sent 2026-11-15 (email) | 2026-11-19 |
| L6 | wagsmytail.com | [[AI-Built Site Fixes - Leads 2026-11-16\|2026-11-16]] | Sent 2026-11-16 | 2026-11-20 |
| L7 | perfectlysimplesweets.yolasite.com | [[AI-Built Site Fixes - Leads 2026-11-16\|2026-11-16]] | Sent 2026-11-16 | 2026-11-20 |
| L8 | goodallsllc.squarespace.com | [[AI-Built Site Fixes - Leads 2026-11-16\|2026-11-16]] | Sent 2026-11-16 | 2026-11-20 |
| L9 | teddysdoghouse.com | [[AI-Built Site Fixes - Leads 2026-11-16\|2026-11-16]] | Sent 2026-11-16 | 2026-11-20 |
| L10 | roeserscakes.com | [[AI-Built Site Fixes - Leads 2026-11-16\|2026-11-16]] | Sent 2026-11-16 | 2026-11-20 |
| L11 | completeplumbingdayton.com | [[AI-Built Site Fixes - Leads 2026-11-16\|2026-11-16]] | Sent 2026-11-16 | 2026-11-20 |
| L12 | auroralandscapenw.com | [[AI-Built Site Fixes - Leads 2026-11-16\|2026-11-16]] | Sent 2026-11-16 | 2026-11-20 |
| L13 | stanart-lawn-care.skipsites.com | [[AI-Built Site Fixes - Leads 2026-11-16\|2026-11-16]] | Sent 2026-11-16 | 2026-11-20 |

When a message goes out, set its status to *Sent YYYY-MM-DD* and the follow-up date to 4 days later.

## Adding a day

1. Create `Leads/AI-Built Site Fixes - Leads YYYY-MM-DD.md` with the same sections as the existing days (Qualified, Maybe, Checked not a fit, First messages).
2. Continue the lead numbers from the last one used.
3. Add a row to *Days* and one per qualified prospect to *Where each prospect stands*.

## What the finding means (say no more than this)

Google does run JavaScript, so these pages can still be indexed; it does so in a second, slower pass. Crawlers that don't run JavaScript get an empty page. Prerender.io (a company that sells a fix for this, so not neutral) says that includes AI assistants' crawlers ([prerender.io](https://prerender.io/?p=10957)). So the honest claim is "slower and less reliable in Google, invisible to crawlers that don't run JavaScript", never "Google can't see your site".

## Follow-up template

Send once, 4 days after the first message.

```text
Hi [NAME], following up once on my note about [SITE]. The write-up is ready if you want it. If it's not a priority, no problem, and I won't message again.

Billy Brown
```
