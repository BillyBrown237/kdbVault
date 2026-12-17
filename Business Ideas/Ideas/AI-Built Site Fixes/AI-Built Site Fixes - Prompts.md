---
type: resource
idea: "[[AI-Built Site Fixes]]"
created: 2026-11-14
tags: [business-idea, prompts, ai-built-site-fixes]
---
# AI-Built Site Fixes - Prompts

Copy-paste kit for [[AI-Built Site Fixes]], written with Claude on 2026-11-14 (no outside source). Replace every `[PLACEHOLDER]` before running.

## Prompt 1: Find prospects

```text
Find [NUMBER] creators or small businesses who have said publicly that they built their own website with an AI builder (Replit, Bolt, Lovable, v0, Base44 or similar) and who run it on their own domain. Look in builder community forums, Product Hunt, Substack and podcast show notes. Skip developers, agencies and funded startups with a team. For each one give me: the site, the owner's name, what they do, the builder, and a link to the post where they said it, with its date. Don't guess any of these: leave a field empty if you can't find it.
```

## Prompt 2: Check one site

```text
Check [SITE URL] the way a crawler that doesn't run JavaScript would see it. Tell me exactly what comes back: title and its length, meta description and its length, canonical, Open Graph and Twitter tags, structured data, the H1, roughly how many words of real text, and how many internal links. Say plainly if only the head tags came back. Then list what's missing or wrong, most costly first. Report only what you saw; say "couldn't check" for anything else.
```

## Prompt 3: First message

```text
Write a first message to [OWNER NAME], who runs [SITE URL] and built it with [BUILDER]. I'm a frontend developer. Use only this finding, which I verified myself: [ONE DEFECT, IN PLAIN WORDS]. Under 90 words. Say what I saw, what it costs them in one sentence, and offer a short free write-up. No flattery, no claims I can't prove, no price. Sign it Billy.
```

## Prompt 4: One-page audit to send when they reply

```text
Turn these verified findings for [SITE URL] into a one-page audit for a non-technical owner: [FINDINGS]. For each: what I saw, why it matters to them, what I'd do. End with what my fix pack and monthly care include and what I need from them to quote. Plain English, no jargon without a one-line explanation.
```

## Prompt 5: Security check (only with written permission)

Use the setup prompt in [[AI App Security Audits - Prompts]]. It stops if the written permission file is missing. Never run it on a prospect's app.

## Prompt 6: Monthly care report

```text
Write this month's care report for [CLIENT] and [SITE URL], for a non-technical owner. What I checked: [CHECKS]. What I fixed: [FIXES]. What changed on the site since last month: [CHANGES]. What needs their decision: [DECISIONS]. Under 200 words, no jargon without a one-line explanation, verified facts only.
```

## My variants

%% Your adapted versions. Claude: never overwrite this section. %%
