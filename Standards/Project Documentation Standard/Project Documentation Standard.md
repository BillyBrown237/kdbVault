---
type: standard
status: approved
version: 1.3
owner: Aniki
created: 2026-11-04
updated: 2026-12-22
tags: [standard, documentation]
---
# Project Documentation Standard

| | |
| --- | --- |
| **Status** | Approved · version 1.3 |
| **Owner** | Aniki |
| **Applies to** | Every project in `Projects/` created from 2026-11-04. Older projects adopt it when next reworked |
| **Reference project** | [[QR Platform]] (tier L, the first project built this way) |
| **Tools** | Templates in `Templates/` of this folder · scripts in `scripts/` · Claude skill copy in `Skill/` |
| **Companion** | [[Engineering Standards]] (code, review, Definitions of Ready and Done) |

> **For Claude:** read this whole note before creating or changing project documents. Use the scripts to create projects and numbered items; never reconstruct this standard or its templates from memory. If a script fails, report the error instead of improvising a structure.

## 1. Purpose

Every project gets the same kind of documentation, at the depth it deserves: a clear reason to exist, precise requirements, designs that show the alternatives considered, recorded decisions, explicit quality bars, operations ready before launch, and a backlog where every story traces back to a requirement. The goal is the rigor of the best engineering organizations, scaled to a solo developer.

## 2. The document chain

```mermaid
flowchart LR
  WHY[Why<br/>PR/FAQ or Brief] --> WHAT[What<br/>PRD: FR/NFR, metrics]
  WHAT --> HOW[How<br/>Design docs]
  HOW --> DEC[Decisions<br/>ADRs]
  WHAT --> DEL[Delivery<br/>Epics → stories]
  HOW --> DEL
  HOW --> QUAL[Quality bars<br/>SLOs · threat model · DPIA]
  QUAL --> OPS[Operations<br/>Runbooks · incidents]
  DEL --> LAUNCH[Launch<br/>Readiness review · launch plan]
  QUAL --> LAUNCH
```

Each document has exactly one job. A document never repeats another's content; it links to it.

## 3. Tiers: how much documentation a project gets

Pick the tier when creating the project; it is recorded in the home note (`tier:`) and can be raised later with the scaffold script.

| Tier | Typical project | Documents |
| --- | --- | --- |
| **S** | Client website, script, plugin, short engagement | Home · Brief · Glossary · Decision log + ADRs · Backlog + epics + stories · Launch checklist (readiness review) |
| **M** | Application or product built over months | S, with the **PRD** instead of the Brief · Roadmap · Risk register · Design docs (at least DD-001) · Engineering notes · Test strategy · Incident response + runbooks · Postmortem template |
| **L** | Long-lived platform, public service, or anything people depend on | M, plus PR/FAQ · Capability map · SLOs and error budgets · Capacity plan · Threat model · DPIA · API style guide · Launch plan |

**Triggers that add documents regardless of tier** (flags in the home note):

| Flag | Adds | Why |
| --- | --- | --- |
| `personal_data: true` | DPIA | Any processing of personal data needs its privacy analysis |
| `public_service: true` | Threat model | Anything reachable by strangers will be attacked |
| `uptime_promise: true` | SLOs and error budgets, incident response, runbooks | Promises need measurements and responses |
| `public_api: true` | API style guide | External consumers need a stable contract |

## 4. Folder and naming rules

```text
Projects/<Project>/
├─ <Project>.md                       home note: purpose, document index, status, tasks
├─ Strategy/      <Project> - PRFAQ.md · - Competitor Research.md (optional, any tier)
├─ Product/       <Project> - PRD.md (or - Brief.md) · - Capability Map.md · - Glossary.md
├─ Design/        <Project> - DD-001 <Title>.md …
├─ Decisions/     <Project> - Decision Log.md · <ADR>-001 - <Title>.md …
├─ Reliability/   <Project> - SLOs and Error Budgets.md · - Capacity Plan.md
├─ Security/      <Project> - Threat Model.md · - Data Protection Impact Assessment.md
├─ Operations/    <Project> - Incident Response.md · - Postmortem Template.md · Runbooks/<Project> - RB-001 <Title>.md · Incidents/<Project> - YYYY-MM-DD - <title>.md
├─ Engineering/   <Project> - Engineering Notes.md · - API Style Guide.md · - Test Strategy.md
├─ Delivery/      <Project> - Roadmap.md · - Risk Register.md · - Backlog.md · - <Name> Prompt.md (optional, any tier) · Epics/<KEY>-E01.md · Stories/<KEY>-101.md
└─ Launch/        <Project> - Production Readiness Review.md · - Launch Plan.md
```

- **Project key** (`project_key` in the home note): 2–5 capital letters, unique in the vault (`QRP`). Stories are `<KEY>-nnn` starting at 101, epics `<KEY>-Enn`.
- **ADR prefix** (`adr_prefix`): defaults to `<KEY>-ADR` (QR Platform uses `QR-ADR`, kept for history).
- Every other note name starts with `<Project> - ` so names are unique across the vault (Obsidian links by name).
- Numbers are never reused or renumbered. Superseded documents stay, marked `superseded`; replaced versions move to `Archive/<Project> v<n>/` with a `v<n>` prefix in their names.

## 5. Metadata

Every note starts with YAML frontmatter:

| Field | Required on | Values |
| --- | --- | --- |
| `type` | all | `project`, `prfaq`, `brief`, `prd`, `capability-map`, `glossary`, `design-doc`, `adr`, `decision-log`, `slo`, `capacity-plan`, `threat-model`, `dpia`, `process`, `runbook`, `template`, `standard`, `roadmap`, `risk-register`, `backlog`, `epic`, `story`, `checklist`, `launch-plan`, `research`, `prompt` |
| `project` | all project notes | `"[[<Project>]]"` |
| `status` | all except `backlog`, `decision-log` | Documents: `draft`, `in-review`, `approved`, `superseded`. ADRs: `proposed`, `accepted`, `rejected`, `superseded`. Projects: `idea`, `planning`, `active`, `paused`, `done`, `archived`. Epics: `Backlog`, `In progress`, `Done`. Stories: `Backlog`, `Ready`, `In progress`, `In review`, `Done`, `Dropped` |
| `created` | all | `YYYY-MM-DD` |
| `owner`, `version`, `updated` | documents | — |

The **home note** also holds: `project_key`, `adr_prefix`, `tier` (S/M/L), `language` (`en` or `fr`), `standard_version`, and the flags of §3. `standard_version` is the version of this standard the project follows: a rule added in a later version binds the project once its `standard_version` is raised to that version.

Every document then opens with a **header table** (status, owner, upstream and downstream links) and ends with a **change log**.

## 6. Writing rules

1. **One job per document**; link instead of repeating.
2. **Requirements have IDs** (`FR-001`, `NFR-001`), a priority (Must/Should/Could) and a verification method.
3. **Design docs** always contain: context and scope, goals and non-goals, design, **alternatives considered** (at least two real options with reasons), failure modes where relevant, cross-cutting concerns (security, privacy, reliability, observability, cost), testing and rollout, open questions, change log.
4. **ADRs** use the options-considered format: context, decision drivers, options with pros and cons, decision, consequences (good and bad), confirmation. An accepted ADR is never edited except its status; a new ADR supersedes it.
5. **Stories** are user stories ("As … I want … so that …") with **Given/When/Then** scenarios, `requirements` (FR/NFR IDs), `depends_on`, Fibonacci `points` (1, 2, 3, 5, 8, 13; split above 8), `priority`, `status`, and the Meta Bind line under the title. Every FR and NFR in the PRD maps to at least one story. Every story also has a **Tasks** section right after its acceptance criteria: a checklist (`- [ ]`) that breaks the work down in order, in up to three groups: *Decide first* (or *Before you start*), *Build*, *Prove it*. A task says what to do and where, never how: no code. An open question that blocks the story is a "decide" task that names where the question lives. The acceptance criteria stay the definition of done; the tasks are a plan and may change as the work goes.
6. **Facts vs. unknowns:** never invent facts, numbers, prices, laws or dates. Unknowns go to the document's *Open questions* table with an owner. Figures from research name their source and date; estimates are labeled as estimates.
7. **Terms** are defined once in the project glossary and used exactly.
8. **Language:** documents are written in the project's `language`. Field names, IDs and file names stay in English.
9. **Prompts** (`type: prompt`, optional, in `Delivery/`) hold a reusable prompt for an AI session about the project: a header table, a *How to use* line, the prompt in one fenced `text` block (no wikilinks inside it), and a change log. A prompt gives instructions; it never states project facts, which stay in their own documents.
10. **Diagrams** use Mermaid; **links** use `[[wikilinks]]`; inside tables, escape the alias pipe (`[[Note\|Alias]]`).

## 7. Lifecycle

| Status | Meaning | Who moves it |
| --- | --- | --- |
| draft | Being written | Author |
| in-review | Complete, waiting at least 24 hours or for a reviewer | Author |
| approved | Agreed; changes need a change-log entry | Owner |
| superseded | Replaced; links to its successor | Owner |

Design docs and ADRs touching security, personal data or anything users depend on get an outside reviewer when one is available.

## 8. Quality gate

A project's documentation is valid when `scripts/validate_project.py` passes:
- required documents for the tier and flags exist;
- frontmatter fields and status values are valid;
- every wikilink and heading anchor resolves; no duplicate note names;
- stories have all fields, valid enumerations, Given/When/Then, a Tasks section with at least one task (an error for projects on `standard_version` 1.3 or later, a warning for older ones), and existing dependencies;
- every PRD requirement is covered by at least one story, and no story cites an unknown requirement;
- every ADR is listed in the decision log.

Claude runs it after every change and fixes every error before reporting the work as done.

## 9. Tools

| Script | Use |
| --- | --- |
| `scripts/scaffold_project.py` | Create a project (or raise its tier) from the templates |
| `scripts/new_item.py` | Add a numbered item: ADR, design doc, epic, story, runbook, incident; allocates the next number and updates the decision log |
| `scripts/validate_project.py` | Run the quality gate |

Run from the vault root, for example:

```bash
python3 "Standards/Project Documentation Standard/scripts/scaffold_project.py" --name "My App" --key MYA --tier M --language fr --flags personal_data public_service
python3 "Standards/Project Documentation Standard/scripts/new_item.py" --project "My App" adr --title "Use PostgreSQL"
python3 "Standards/Project Documentation Standard/scripts/validate_project.py" --project "My App"
```

## 10. Change log

| Version | Date | Change |
| --- | --- | --- |
| 1.0 | 2026-11-04 | First version, generalized from the QR Platform documentation |
| 1.1 | 2026-11-04 | Added the optional `research` type and `Strategy/<Project> - Competitor Research.md` for competitor and market research (first used by Social Proof Platform) |
| 1.2 | 2026-11-13 | Added the optional `prompt` type and `Delivery/<Project> - <Name> Prompt.md` for reusable AI-session prompts (first used by Mboa Safe) |
| 1.3 | 2026-12-22 | Every story has a **Tasks** section: a checklist that breaks the work down (decide, build, prove it), with no code. Story template and validator updated; the validator enforces it for projects whose `standard_version` is 1.3 or later and warns for older ones (first used by URL Shortener) |
