---
type: roadmap
project: "[[Orbit]]"
status: draft
version: 0.3
owner: Aniki
created: 2026-11-14
updated: 2026-11-14
tags: [orbit, roadmap]
---
# Orbit - Roadmap

| | |
| --- | --- |
| **Status** | Draft |
| **Owner** | Aniki |
| **Upstream** | [[Orbit - PRD]] |
| **Work items** | [[Orbit - Backlog]] |
| **Note** | M1 is the re-cut milestone of [[Orbit - Brief Review]] §4.1, accepted by Aniki on 2026-11-14. M2 to M11 keep the brief's order, minus what M1 already delivers |

Milestones are not deadlines. Each should be usable on its own; smaller updates can ship between them. Epics and exit criteria exist for M1 only.

## 1. Milestones

### M1 · Daily driver
**Goal:** Orbit is Aniki's real new-tab page and solves each of the five daily problems in its thinnest form, with his data safe.

**Epics:** [[ORB-E01]] Foundations · [[ORB-E02]] Spaces, collections and bookmarks · [[ORB-E03]] Save and find · [[ORB-E04]] Sessions · [[ORB-E05]] Backup and import

**Suggested order:** [[ORB-101]] → [[ORB-122]] (design system, added 2026-11-15) → [[ORB-104]] → [[ORB-102]] (spike, writes DD-001) → [[ORB-103]] → [[ORB-105]] → [[ORB-106]] → [[ORB-115]] → the rest in any order that respects each story's *Depends on*.

**Exit criteria**
- [ ] All Must stories of E01 to E05 are Done
- [ ] Aniki has used Orbit as his only new-tab page for two weeks
- [ ] An export → wipe → import round trip restores everything (NFR-003)
- [ ] An automatic backup file exists that is less than a week old
- [ ] DD-001 is written from the spike

**Rollout:** unpacked extension in Aniki's own Chrome profile. No store listing.

### M2 · Advanced bookmarks (0.2)
**Scope:** nested collections · tags · favourites and pinned bookmarks · bulk operations · HTML and CSV export · duplicate detection · recently deleted · undo and redo · grid and list display · basic themes. (Chrome import, JSON export and search moved to M1.)

### M3 · Tab manager (0.3)
**Scope:** save active tab, selected tabs, entire window, all windows · restore sessions · reopen collections as tabs · preserve tab groups · search open tabs · duplicate tab detection · recently closed tabs.

### M4 · Personal dashboard (0.4)
**Scope:** multiple dashboard layouts · custom background · advanced themes · clock and date · weather · search engine selection · custom quick links · dashboard sections · adjustable widgets · recently visited sites.

### M5 · Productivity (0.5)
**Scope:** tasks and to-do lists · recurring tasks · reminders · notes · checklists · Pomodoro timer · countdown · daily focus · keyboard shortcuts · command palette.

### M6 · Tab intelligence (0.6)
**Scope:** automatic tab archiving · inactive tab detection · tab suspension · session snapshots · daily backups · advanced recovery · automatic tab grouping · browser cleanup.

### M7 · Research manager (0.7)
**Scope:** reading list · article saving · reader mode · highlights · annotations · PDF management · notes attached to bookmarks · webpage archiving · full-text search.

### M8 · Information dashboard (0.8)
**Scope:** RSS and Atom · OPML import/export · calendar widget · multiple time zones · GitHub widget · charts · custom embeds · additional widget types.

### M9 · Intelligence and automation (0.9)
**Scope:** automatic tagging · smart collections · custom automation rules · AI categorization · AI summaries · semantic search · related-resource recommendations · website monitoring.

### M10 · Mature personal workspace (1.0)
**Scope:** full import/export compatibility · advanced backup and recovery · performance optimization · security review · accessibility improvements · Firefox and additional browser support · advanced customization · comprehensive documentation.

### M11 · Ecosystem (post 1.0)
**Scope:** optional cloud synchronization · end-to-end encrypted sync · sharing and collaboration · public APIs · plugin ecosystem · custom widgets · developer integrations · advanced knowledge graph · further automation.

## 2. Sizing and calendar

No calendar. Aniki codes Orbit in free time, from 30 minutes to 8 hours on a given day (PRD question 5, answered 2026-11-14), so weeks cannot be forecast. Planning rules instead:

- Stories are 5 points or less, most 3 or less, so one can move forward in a short session.
- One story in progress at a time; a story is left in a state where the build passes.
- The hours-per-point rate is unknown. Note the hours spent on the first five stories, then size the rest from that.

| Milestone | Stories | Points | Hours |
| --- | --- | --- | --- |
| M1 | 20 (16 Must, 4 Should) | 57 | Unknown until a rate is measured |

## Change log

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-11-14 | First draft: the brief's ten releases and post-1.0 list as M1 to M11 |
| 0.2 | 2026-11-14 | M1 re-cut with five epics and 19 stories; no-calendar planning rules |
| 0.3 | 2026-11-15 | [[ORB-122]] design system added before ORB-104 at Aniki's request; M1 now 20 stories, 57 points |
