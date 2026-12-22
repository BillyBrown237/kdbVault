---
name: kdb-project-docs
description: Start, document or extend a project in Aniki's kdb Obsidian vault using his Project Documentation Standard: scaffold projects, add ADRs, design docs, epics, stories, validate.
---

# kdb project documentation

Aniki's projects are documented in his Obsidian vault ("kdb") following a written standard with templates and scripts. This skill makes sure every session uses that standard exactly, instead of re-creating it from memory.

## Hard rules

1. **Read before writing, every session.** Read the vault's `CLAUDE.md` and `Standards/Project Documentation Standard/Project Documentation Standard.md` before any project work. Never rely on memory of the standard, its templates or its numbering.
2. **Use the scripts** for anything structural: `scaffold_project.py` creates projects and raises tiers; `new_item.py` creates ADRs, design docs, epics, stories, runbooks and incident notes with the next free number. Never allocate numbers or create the folder structure by hand.
3. **Never invent facts.** Content comes from what Aniki said in the conversation, from his existing notes, or from research with named sources and dates. Everything else goes to the document's *Open questions* table. Estimates are labeled as estimates.
4. **Validate before reporting.** Run `validate_project.py` after every change and fix every error. Report the final PASS/FAIL line.
5. **Never delete or renumber.** Superseded material is marked `superseded` or moved to `Archive/<Project> v<n>/` with a `v<n>` name prefix.
6. If a script fails or the standard doesn't cover a case, say so and propose a change to the standard; don't improvise a parallel structure.

## Step 1: connect to the vault

The vault is on Aniki's Windows computer at `C:\Users\BillyKano\Documents\kdb` (`~/Documents/kdb`).
1. Call `get_device_info`. If `~/Documents/kdb` is not among the connected folders, call `device_request_folder_access` with `["~/Documents/kdb"]` and a one-line reason.
2. In `device_bash`, the vault is mounted at `$HOME/mnt/kdb`. Run every script from there:
   ```bash
   cd "$HOME/mnt/kdb" && python3 "Standards/Project Documentation Standard/scripts/<script>.py" ...
   ```
3. If no device tools exist in the session, the vault is unreachable: tell Aniki to open this chat in the Claude desktop app on that computer and send a message there. Do not write project documents from memory as a substitute.
4. Write helper scripts only outside the vault (`$HOME`), never inside `mnt/kdb`. Deleting inside the vault is not permitted by default.

## Step 2: read the standard

Read `CLAUDE.md`, the standard, and `Standards/Engineering Standards.md`. For an existing project, also read its home note (`Projects/<Project>/<Project>.md`, whose frontmatter holds `project_key`, `adr_prefix`, `tier`, `language` and flags) and the documents relevant to the request. For examples of finished documents, read the matching file in `Projects/QR Platform/`.

## Step 3a: new project

1. Collect only what isn't already known from the conversation, in one `AskUserQuestion` call where possible:
   - **Name** (folder and note prefix) and **key** (2–5 capital letters, unique; the script checks).
   - **Tier**: S (client site, script, plugin, short engagement) · M (application built over months) · L (long-lived platform or public service). Recommend one with a one-line reason.
   - **Language**: `en` or `fr`.
   - **Flags**: `personal_data`, `public_service`, `uptime_promise`, `public_api`.
   - A one-sentence description.
2. Run:
   ```bash
   python3 "Standards/Project Documentation Standard/scripts/scaffold_project.py" --name "<Name>" --key <KEY> --tier <S|M|L> --language <en|fr> --flags <flags...> --description "<sentence>"
   ```
3. Fill the documents in chain order, from what is known: Brief or PR/FAQ → PRD (requirement IDs, priorities, metrics) → DD-001 → first ADRs (via `new_item.py adr`, then write the content) → epics and stories for the first milestone (via `new_item.py epic|story`, then write user story, Given/When/Then, `requirements`, `depends_on`, `points`, and the *Tasks* breakdown: what to do and where, never code) → roadmap and risk register. Write in the project's language; keep IDs, field names and file names in English.
4. Edit files with read-modify-write (Python) so frontmatter, Meta Bind lines and `%% guidance %%` comments stay intact; remove guidance comments once a section is written.
5. Add every new document to the home note's *Document index*.
6. Validate, fix, and report.

## Step 3b: work on an existing project

| Request | Do |
| --- | --- |
| Record a decision | `new_item.py --project "<P>" adr --title "<title>"`, then write context, drivers, options (≥ 2), decision, consequences, confirmation |
| Design a subsystem | `new_item.py ... dd --title "<title>"`, then fill every section, including alternatives considered and failure modes |
| Plan work | `new_item.py ... epic --title ... --milestone Mn`; `new_item.py ... story --epic Enn --title ...`; link each story to FR/NFR IDs and update *Depends on* / *Unlocks* on both notes; write each story's *Tasks* section (what to do and where, no code) |
| New requirement | Add a row with the next FR/NFR ID to the PRD (or Brief), then a story that covers it |
| Operations | `new_item.py ... runbook` or `incident`; postmortems follow the project's postmortem template |
| Change an approved document | Edit, add a change-log row, bump `version` and `updated` |
| Change an accepted ADR | Create a new ADR that supersedes it; set the old one's status to `superseded` and link both ways |
| Reusable AI prompt | No script: create `Delivery/<Project> - <Name> Prompt.md` by hand with `type: prompt`, following the standard's writing rule on prompts (header table, *How to use*, the prompt in one fenced `text` block with no wikilinks, change log); add it to the home note's *Document index* |
| Grow the project | Re-run `scaffold_project.py` with the higher tier or new flags; it only adds missing documents and updates the home note |

## Step 4: validate and report

```bash
python3 "Standards/Project Documentation Standard/scripts/validate_project.py" --project "<Project>"
```

Fix every ERROR. Warnings (such as requirements without stories yet) may remain if they are expected at this stage; mention them. Finish with a short summary of what was created or changed, the validator result, and the open questions that need Aniki.
