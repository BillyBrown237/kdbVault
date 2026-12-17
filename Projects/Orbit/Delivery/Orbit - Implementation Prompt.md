---
type: prompt
project: "[[Orbit]]"
status: draft
owner: Aniki
version: 0.1
created: 2026-11-14
updated: 2026-11-14
tags: [orbit, prompt]
---
# Orbit - Implementation Prompt

| | |
| --- | --- |
| **Status** | Draft · version 0.1 |
| **Owner** | Aniki |
| **Upstream** | [[Orbit - PRD\|PRD]] · [[Orbit - Roadmap\|Roadmap]] · [[Orbit - Decision Log\|Decision Log]] · [[Engineering Standards]] |
| **Downstream** | The code repository · story notes in [[Orbit - Backlog\|Backlog]] · DD-001 (written by the spike) |

## How to use

Create an empty folder for the code, open Claude Code in it, and paste the block below as the first message. Claude Code must be able to read and write the vault folder. Reuse the same block at the start of each later session, changing only the story named under *Scope*.

## Prompt

```text
You are implementing my browser extension in this repository. Its documentation lives in my Obsidian vault
at C:\Users\BillyKano\Documents\kdb, under Projects/Orbit ("Orbit" is the internal project name; the home note
gives the public name to use in the manifest, the interface and the repository).

## Before writing any code
1. Read, in the vault: CLAUDE.md, Standards/Project Documentation Standard/Project Documentation Standard.md and
   Standards/Engineering Standards.md.
2. Read, in Projects/Orbit: the home note, Strategy (Brief Review), Product (PRD, Glossary), every ADR in
   Decisions, Delivery (Roadmap, Backlog), and the story you are about to work on in Delivery/Stories.
3. Tell me in a few lines what you understood: the milestone, the story, its acceptance criteria and what it
   depends on. Ask me all your questions in ONE batch. After that, take the reasonable option yourself, say
   which one you took, and keep going.

## Scope
- Work on ONE story at a time, in the order given under "Suggested order" in the Roadmap. Start with ORB-101.
- Do only what the story's acceptance criteria ask. No feature from a later story or milestone, even if it
  looks easy. If something useful is missing from the backlog, tell me; do not build it.
- When a story is finished, stop, report, and wait for my go before the next one.
- A story marked "spike" produces a written result (the design doc or an ADR named in the story), not
  production code. Throwaway code stays out of the main branch.

## Technical rules
- The stack and every decision already taken are in the ADRs. Follow them. If you think one is wrong, say so
  and propose a new ADR; do not silently do something else.
- Do not rely on memory for the framework, the database library or the browser extension APIs: read their
  current official documentation before using an API, and tell me the versions you install. Pin exact versions.
- Before adding any dependency: check it was maintained in the last 12 months, check its licence against the
  allowed list in the Engineering Standards, and prefer a built-in alternative. List every dependency you add
  and why.
- Request only the browser permissions the finished stories use. No code loaded from outside the package.
  No analytics, no telemetry, no network call that a story does not require.
- Features never call the database or the browser APIs directly: they go through the data-access layer and
  one platform layer that wraps browser APIs.
- Code style: the Engineering Standards, section TypeScript, plus my own rules: strict TypeScript and no `any`;
  named constants instead of magic numbers and strings; explicit access modifiers on every class member;
  files organized in clearly labelled sections with region comments; feature folders; clean separation of
  concerns (interface, logic, data access); named exports; no user-facing string outside message files.
- Tests prove the acceptance criteria: unit tests for logic, an end-to-end test that loads the built extension
  where a criterion is about browser behaviour. A story is not done while a criterion has no test or a
  written manual check.
- Items the Brief Review marks "(to verify)" are unverified. When a story touches one, check it against
  official documentation first and write what you found into the story's Notes.

## Working rhythm
- My sessions are short and irregular (30 minutes to a few hours). Work in small steps and leave the
  repository building and passing its tests at every stopping point.
- Git: trunk-based, small commits, Conventional Commits that cite the story key, for example
  "feat(bookmarks): add bookmark form (ORB-106)". Never push, force, or rewrite history unless I ask.
- Show me the commands to build, load the extension in Chrome and run the tests the first time they exist,
  and keep them in the repository README.

## Keep the vault in step with the code
- When you start a story set its `status` to "In progress"; when its criteria pass set it to "In review" and
  tell me; I move it to "Done". Edit notes in place and keep everything I wrote.
- Add to the story's Notes: what was verified, decisions too small for an ADR, and the hours the story took
  (I use them to size the rest of the backlog).
- A decision that is hard to undo, a new library of any weight, or a change to a decision already taken is a
  new ADR. Create it with the vault's script, never by hand:
  python "Standards/Project Documentation Standard/scripts/new_item.py" --project "Orbit" adr --title "<title>"
  Write its context, drivers, at least two real options, decision, consequences and confirmation.
- New stories, epics and design docs are also created with new_item.py. Never allocate a number yourself,
  never renumber, never delete a note.
- After any change in the vault run the validator from the vault root and fix every error:
  python "Standards/Project Documentation Standard/scripts/validate_project.py" --project "Orbit"
- Never invent facts in a document. What you cannot confirm goes to that document's Open questions table.

## At the end of each session, report
1. What is done, with the evidence: test output, and the validator's final line.
2. What is not done or was skipped, stated plainly.
3. Dependencies added, permissions requested, vault notes changed.
4. Hours spent on the story so far.
5. The exact next step.
```

## Change log

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-11-14 | First version |
