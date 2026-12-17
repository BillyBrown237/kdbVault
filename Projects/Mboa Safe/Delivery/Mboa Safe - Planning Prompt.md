---
type: prompt
project: "[[Mboa Safe]]"
status: draft
owner: Aniki
version: 0.1
created: 2026-11-13
updated: 2026-11-13
tags: [mboa-safe, prompt]
---
# Mboa Safe - Planning Prompt

| | |
| --- | --- |
| **Status** | Draft · version 0.1 |
| **Owner** | Aniki |
| **Upstream** | [[Mboa Safe - Brief\|Brief]] · [[Mboa Safe - Competitor Research\|Competitor Research]] |
| **Downstream** | Every other document of [[Mboa Safe]] (the session fills them) |

## How to use

Paste the block below into a new Claude session that can reach the vault. It plans everything except code.

## Prompt

```text
You are planning my project "Mboa Safe" in my Obsidian vault at C:\Users\BillyKano\Documents\kdb.
Goal of this session: plan everything in advance so that implementation can start the day I get my MacBook.
Write NO code, create NO repository, install nothing. Documents only.

## Before anything else
1. Use the kdb-project-docs skill. Read the vault's CLAUDE.md, the Project Documentation Standard and the
   Engineering Standards. Create every numbered item with the scripts; never number by hand.
2. Read all of Projects/Mboa Safe/: the home note, the Brief (with its open questions) and the Competitor Research.
3. The project is tier S and must stay simple. Do not raise the tier or add documents the standard does not
   require unless you show me why and I agree.

## Rules
- Never invent facts, numbers, laws, prices or emergency numbers. Every fact about Cameroon needs a named
  source and the date you read it. Prefer official sources (MINAT / Direction de la Protection Civile,
  Ministry of Public Health, Corps National des Sapeurs-Pompiers, Croix-Rouge camerounaise, WHO, IFRC).
  What you cannot confirm goes to the document's Open questions table.
- Ask me your questions in ONE batch at the start (scope, languages, free or not, success criteria, anything
  blocking). After that, decide the reasonable option yourself, say which one you took, and keep going.
- Every decision that is hard to undo is an ADR with at least two real options.

## What to produce, in this order
1. Research (update the Competitor Research note)
   - Search Google Play and the App Store for existing Cameroonian emergency-guide apps.
   - Find the official or authoritative content the guide can be based on, and whether it may be reused
     (licence, permission needed, who to ask). Read the AIMF guide for communes in full.
   - Confirm the official emergency numbers from an official source.
   - List the emergencies that matter in Cameroon, each with a source (for example floods, landslides, fires,
     road accidents, epidemics such as cholera). Do not copy Poland's list.
2. Brief: finish it. Problem and goal, scope in and out, every requirement with an ID (FR-001..., NFR-001...),
   priority and verification method, constraints, success criteria. Close or update each open question.
3. Glossary: every term the documents use.
4. ADRs (new_item.py adr), at least:
   - Tech stack: Kotlin Multiplatform + Compose Multiplatform (as in Boreas) vs React Native vs Flutter vs two
     native apps. Weigh them against my skills (Kotlin, React Native, TypeScript, .NET), a solo developer,
     an offline text-heavy app, and iOS work on a Mac I do not have yet.
   - Shared UI or native UI per platform.
   - Content: storage format, how it is bundled for offline use, how it is updated after release.
   - Languages and how translations are stored.
   - Module / folder structure (Boreas splits each feature into domain, data, presentation; is that worth it here?).
   - Distribution: stores, countries, developer accounts and their real current costs (with sources).
   - Analytics and crash reporting: none, or which, given the app is offline and should collect no personal data.
5. Design brief, written into the Brief or an ADR as fits the standard (no mockups in code): the list of
   screens, the navigation between them, what each screen shows, the rules for readability under stress
   (large type, few words, works one-handed, low battery, low-end Android phones), accessibility, and the
   visual direction in words.
6. Content plan: the structure of one guide entry (title, when it applies, steps, do not do, who to call),
   the full list of entries for version 1, and for each entry its source and its status
   (sourced / needs permission / needs writing / needs translation).
7. Delivery (new_item.py epic and story): epics for the first milestone, then stories small enough to
   implement one at a time. Each story has a user story, Given/When/Then, requirements, depends_on and points.
   Order them so that story 1 is "project builds and runs on Android" and iOS setup stories are grouped,
   since they wait for the MacBook. Every FR and NFR is covered by at least one story.
8. Production Readiness Review: fill the launch checklist for both stores (listing texts, screenshots,
   privacy declarations, content-rating questionnaires, the disclaimer that the app does not replace
   emergency services).
9. Home note: update the document index, the status of each document and the task list. Add a
   "Day one with the MacBook" checklist: accounts to create, tools to install, the first three stories.

## Finish
- Run validate_project.py --project "Mboa Safe" and fix every error. Give me the PASS/FAIL line.
- End with: what you created, the decisions you took for me, and the open questions only I can answer.
```

## Change log

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-11-13 | First version |
