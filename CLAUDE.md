# Instructions for Claude

This is Aniki's personal Obsidian vault ("kdb"). Read this file before creating or editing notes here.

## Project documentation standard (mandatory)

Every project created from 2026-11-04 follows the **[[Project Documentation Standard]]** in `Standards/Project Documentation Standard/`, together with the vault-wide **[[Engineering Standards]]**. For any project work:

1. Read `Standards/Project Documentation Standard/Project Documentation Standard.md` first, every time. Don't rely on memory of it.
2. Create projects with `scripts/scaffold_project.py` and numbered items (ADR, design doc, epic, story, runbook, incident) with `scripts/new_item.py`. Never invent a structure or allocate numbers by hand.
3. Fill documents from what Aniki said or what was researched with sources; unknowns go to *Open questions*. Never invent facts.
4. Run `scripts/validate_project.py --project "<Project>"` after changes and fix every error before reporting the work as done.
5. `Projects/QR Platform/` is the reference example (tier L).

The folder and feature-note conventions below apply to projects created before the standard (Anti-Theft App) and to non-project notes.

## Folders (vault)

- `Inbox/` — quick captures with no home yet; sort them into a project or Resources later.
- `Daily/` — daily notes, named `YYYY-MM-DD.md`.
- `Projects/<Project Name>/` — one folder per project. The project's home note has the same name as the folder (`Projects/Anti-Theft App/Anti-Theft App.md`); other notes in the folder are prefixed with the project name (`Anti-Theft App - Backlog.md`) so names stay unique across the vault.
- Legacy project subfolders (projects created before the standard): `Features/` (one note per backlog item), `Decisions/` (ADRs, named `<CODE>-ADR-NNN - <title>.md`, plus a Decision Log), `Technical/`, `Planning/`, `Design/`, `QA/`, `Launch/`, `Business/`. Documents keep the project-name prefix; list every new document in the project home note's **Documents** table.
- `Resources/` — reference notes not tied to one project (how-tos, snippets, learning notes).
- `Business Ideas/` — business ideas to try later. Hub note [[Business Ideas]] (Bases tables over the ideas) and [[Business Ideas - How I Evaluate]]; `Sources/` holds one note per video/playbook/article an idea came from; `Ideas/<Idea>/` holds one folder per idea with `<Idea>.md` (from `Templates/Business Idea.md`, `type: business-idea`, Meta Bind status/fit line) `<Idea> - Prompts.md` (copy-paste kit + *My variants*) and `<Idea> - Test Log.md` (from `Templates/Business Idea Test Log.md`: milestones, scoreboard, costs, dated entries), plus any other `<Idea> - …` files. Each idea note keeps an *Issues to resolve* checklist (license, legal, cost, market risks found when the idea was captured); add newly found risks there. Aniki's goal is an extra 100,000 FCFA/month: prices he sets are in FCFA (`my_setup_xaf`, `my_monthly_xaf`); the source playbooks' USD prices are a YouTuber's pitch, kept only for reference. Never overwrite Aniki's *My notes*, *My variants*, *Log* or Test Log entries. When an idea becomes Active, it becomes a real project under the Project Documentation Standard.
- `Archive/` — finished or abandoned material. Never delete a note: move it here.
- `Templates/` — Obsidian note templates; don't put real content here. Project document templates live in `Standards/Project Documentation Standard/Templates/`.
- `Standards/` — vault-wide standards: the Project Documentation Standard (with templates, scripts and the Claude skill copy) and the Engineering Standards.

## Note conventions

- Every note starts with YAML frontmatter: `type` (project, backlog, research, meeting, daily, resource, business-idea, source, test-log), `created` (YYYY-MM-DD), `tags`, and for notes inside a project, `project: "[[<Project home note>]]"`.
- Link notes with `[[wikilinks]]`, never relative Markdown paths. Link new notes from their project home note.
- Tasks are Markdown checkboxes: `- [ ] task`. Add a due date as ` 📅 YYYY-MM-DD` when there is one.
- Diagrams use ```mermaid code blocks (Obsidian renders them).
- Legacy backlog items (pre-standard projects) are one note each in `Projects/<Project>/Features/`, named `<CODE>-<ID>.md` (Anti-Theft App code: `AT`, e.g. `AT-D1.md`). Frontmatter holds id, feature, summary, phase, order, area, effort, impact, depends_on (links like `[[AT-A1|A1]]`), flags, status. When a dependency changes, update `depends_on` and the `## Depends on` / `## Unlocks` lists on both notes. The backlog note is ```base views over these notes: never put feature rows back into Markdown tables. Each feature note has a Meta Bind line under its title (`INPUT[inlineSelect(...):status]` and the same for phase, effort, impact); keep it, and add it to any new feature note.
- Write in the language Aniki used for that note (French or English); don't translate existing content.
- Edit notes in place and keep content Aniki wrote; when unsure, add a section rather than rewriting.

## Projects

- [[Anti-Theft App]] — Android intruder-photo / anti-theft app; backlog and research notes in its folder.
- [[QR Platform]] — free-to-use, proprietary QR code platform; reference project for the documentation standard (tier L, key QRP).
- [[Orbit]] — free, local-first browser workspace extension (Chrome first): bookmarks, tabs and sessions, new-tab dashboard, notes and tasks (tier M, key ORB). Public name: Ndabo; "Orbit" is the internal project name.
- [[URL Shortener]] — URL shortener built with Aspire (.NET); version 1 is a learning project that may grow into a real product (tier S, key URL).
