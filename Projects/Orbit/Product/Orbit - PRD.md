---
type: prd
project: "[[Orbit]]"
status: draft
version: 0.6
owner: Aniki
created: 2026-11-14
updated: 2026-11-15
tags: [orbit, prd]
---
# Orbit - PRD

| | |
| --- | --- |
| **Status** | Draft |
| **Owner** | Aniki |
| **Scope** | Product principles for the whole project; detailed requirements for M1 only |
| **Upstream** | Product brief supplied by Aniki on 2026-11-14 · long-term scope in [[Orbit - Capability Map]] |
| **Downstream** | [[Orbit - DD-001 System Architecture\|DD-001]] · [[Orbit - Backlog]] |
| **Review** | [[Orbit - Brief Review]]. Since version 0.2, M1 is the re-cut milestone of its §4.1, accepted by Aniki on 2026-11-14 |

## 1. Problem

Organising a browser takes several separate extensions: a bookmark manager, a tab or session manager, a start page, a to-do tool, a notes tool and a read-later tool. The brief names five daily problems the product must solve:

1. **Where do I put this website?** Save it into the right space or collection.
2. **Where did I save that website?** Find it immediately through global search.
3. **Why do I have so many tabs open?** Save everything and restore it later.
4. **What do I need when I open my browser?** Show essential bookmarks, tasks and tools.
5. **How do I keep everything organized?** Manage resources automatically and manually.

Evidence so far is Aniki's own experience; no user research exists (open question 4).

## 2. Goals and non-goals

### Goals
1. **G1 — One workspace:** a single extension covers bookmarks, tabs and sessions, the new-tab dashboard, notes and tasks, in one consistent data model.
2. **G2 — Free without limits:** every feature is free; no paid tier, no advertising, no artificial restriction ([[ORB-ADR-001 - Every feature free, no paid tiers, no ads|ADR-001]]).
3. **G3 — The user owns the data:** local-first, no account for local use, full export at any time ([[ORB-ADR-002 - Local-first storage, no account for local use|ADR-002]]).
4. **G4 — Grows without rebuilds:** new functionality arrives incrementally without forcing a user to rebuild their workspace, and without harming existing features.
5. **G5 — Useful to Aniki first:** each release is usable on its own by its first user.

### Non-goals
- Mobile applications, ever ([[ORB-ADR-003 - Desktop browser extension, Chrome first, no mobile apps|ADR-003]]).
- A paid or "Pro" version; advertisements.
- A mandatory account for local use.
- Before the first releases are in use: account management, team collaboration, subscription handling, a cloud backend.

## 3. Users

| Persona | Who | Needs | Constraints |
| --- | --- | --- | --- |
| **P1 Aniki** | Developer; the only user at first | The five daily problems above, on desktop Chrome | Builds it alone, next to a full-time job |
| **P2 Future user** | "Anyone who needs a better browser workspace" (brief) | Not researched | Not defined; see open question 4 |

P1 is the primary persona.

## 4. Key user journeys

From the brief's "eventual daily experience".

| ID | Journey | Persona | Milestone |
| --- | --- | --- | --- |
| J1 | Open the browser: the dashboard shows favourite sites, workspaces, tasks and recent resources | P1 | M1 (bookmarks), M4, M5 |
| J2 | Start working: open a workspace holding documentation, repositories, design resources and tools | P1 | M1 |
| J3 | Discover something useful: save a page into the right collection with a shortcut | P1 | M1 (save), M2 |
| J4 | Switch projects: save current tabs as a session and open another workspace without losing context | P1 | M3 |
| J5 | Find something: search bookmarks, notes, tasks and sessions from the command palette | P1 | M2 (bookmark search), M5 (palette) |
| J6 | Finish working: save the session, close unneeded tabs, leave everything organised | P1 | M3 |

## 5. Functional requirements

Only M1 is detailed. Later milestones are listed in §8 and get requirement IDs when they are planned. Capability numbers (`C-nnn`) refer to the [[Orbit - Capability Map]] where one matches.

### 5.1 First milestone: one thin slice per daily problem (M1)

Re-cut on 2026-11-14 ([[Orbit - Brief Review]] §4.1). Requirement numbers are never reused: FR-008 and FR-009 moved to M2 and keep their numbers.

| ID | Requirement | Priority | Daily problem |
| --- | --- | --- | --- |
| FR-001 | The extension installs in desktop Chrome as a Manifest V3 extension with a modular, feature-based structure | Must | — |
| FR-002 | Opening a new tab shows Orbit instead of Chrome's default page | Must | 4 |
| FR-003 | All user data is stored in a local database in the browser, behind a data-access layer, with versioned schema migrations | Must | — |
| FR-004 | The user can create, rename, reorder and delete spaces and collections | Must | 5 |
| FR-005 | The user can add, edit and delete a bookmark in a collection | Must | 1 |
| FR-006 | The user can reorder bookmarks and move them between collections by drag-and-drop | Should | 5 |
| FR-007 | When a bookmark is added, its page title and favicon are retrieved automatically | Should | 1 |
| FR-010 | The user can export all data to one file in a versioned format and restore it from that file | Must | Data safety |
| FR-011 | The user can save the current page into a chosen collection from the toolbar popup and with a keyboard shortcut | Must | 1 |
| FR-012 | One search box, opened by a keyboard shortcut, searches saved items and open tabs; choosing an open tab switches to it | Must | 2 |
| FR-013 | The user can save every tab of the current window as a named session and close them | Must | 3 |
| FR-014 | The user can restore a saved session into a new window | Must | 3 |
| FR-015 | The user can import existing Chrome bookmarks, folders becoming collections | Should | 5 |
| FR-016 | Orbit backs up all data to a file outside the browser automatically, and warns when the last backup is missing or old | Must | Data safety |
| FR-017 | The new-tab page shows the user's spaces, the collections of the current space and recent items | Must | 4 |

### 5.2 Moved to M2

| ID | Requirement | Priority |
| --- | --- | --- |
| FR-008 | The user can switch a collection between grid and list display | Should |
| FR-009 | The user can choose between basic themes (at least light and dark) | Could |

## 6. Non-functional requirements

From the brief's "non-negotiable rules" and architecture table.

| ID | Category | Requirement | Verified by |
| --- | --- | --- | --- |
| NFR-001 | Offline | Every M1 feature works with no network connection, except retrieving metadata for a new bookmark | Manual test with the network off |
| NFR-002 | Privacy | No account, no advertising, no analytics or telemetry; no user data leaves the device unless the user exports it | Code review; network inspection during a full session |
| NFR-003 | Data ownership | Everything the user created can be exported in a documented, versioned format and re-imported without loss | Automated export → wipe → import round-trip test |
| NFR-004 | Reliability | A schema change never loses existing data; every release includes its migration | Migration test from each earlier schema version |
| NFR-005 | Permissions | The extension requests only the browser permissions its shipped features use | Manifest review at each release |
| NFR-006 | Portability | Browser-specific APIs are called through one abstraction layer, to allow Brave, Edge and Firefox later | Code review: no direct browser API calls outside that layer |
| NFR-007 | Performance | With 5,000 saved items, listing a space, opening a collection, showing recent items, searching and moving an item each complete in under 100 ms (target chosen by Aniki on 2026-11-15 from the [[ORB-102]] spike; measurements in [[Orbit - DD-001 System Architecture\|DD-001]] §4.6) | End-to-end performance test with 5,000 synthetic items ([[ORB-103]]) |
| NFR-008 | Localization | Every user-facing text, including the extension's name and description, exists in English and French; English is the default. The language follows the browser's ([[ORB-ADR-007 - English and French interface with wxt-dev i18n\|ADR-007]]) | Unit test: both locale files have the same keys, none empty. End-to-end test with Chrome in French |
| NFR-009 | Consistency and accessibility | Every visual value in the interface (colour, type, spacing, radius, motion) comes from one design system, stated by Aniki on 2026-11-15; text meets WCAG 2.2 AA contrast | Lint and review: no raw values outside the token file. Automated contrast test |

## 7. Success metrics

The brief defines none. Proposals, not confirmed:

| Type | Metric | Definition | Source |
| --- | --- | --- | --- |
| **North star** (proposed) | Orbit is Aniki's only bookmark, tab and start-page tool | The other extensions it replaces are uninstalled | Self-report at each milestone |
| Input (proposed) | Days per week Orbit is the active new-tab page | — | Self-report |
| Guardrail (proposed) | Data-loss incidents | Any loss of saved data after M1 | Incident notes |

## 8. Release scope

The brief's roadmap, mapped to milestones. Detail and exit criteria are in the [[Orbit - Roadmap|Roadmap]].

| Milestone | Brief release | Delivers | Journeys |
| --- | --- | --- | --- |
| M1 | Re-cut: parts of 0.1, 0.2, 0.3, 0.5 and 0.6 | Extension, local database, spaces and collections, bookmarks, save from popup and shortcut, search over saved items and open tabs, save and restore a window session, Chrome import, export/import, automatic backup | J1 to J6, each in its thinnest form |
| M2 | 0.2 Advanced bookmarks | Nested collections, tags, bulk operations, HTML and CSV export, duplicate detection, undo, grid and list display, basic themes | J3, J5 |
| M3 | 0.3 Tab manager | Save tabs and windows, restore sessions, tab groups, search open tabs | J4, J6 |
| M4 | 0.4 Personal dashboard | Layouts, backgrounds, clock, weather, search, quick links, widgets | J1 |
| M5 | 0.5 Productivity | Tasks, reminders, notes, timers, keyboard shortcuts, command palette | J1, J5 |
| M6 | 0.6 Tab intelligence | Automatic archiving, suspension, snapshots, daily backups, cleanup | J6 |
| M7 | 0.7 Research manager | Reading list, reader mode, highlights, archiving, full-text search | — |
| M8 | 0.8 Information dashboard | RSS, calendar, GitHub, charts, embeds | — |
| M9 | 0.9 Intelligence and automation | Tagging rules, smart collections, automation, AI features, monitoring | — |
| M10 | 1.0 Mature personal workspace | Import/export compatibility, performance, security review, accessibility, Firefox, documentation | — |
| M11 | Post 1.0 Ecosystem | Optional sync, sharing, collaboration, APIs, plugins | — |

## 9. Assumptions, constraints, dependencies

- **Constraints (from the brief):** desktop browser extension only; Chrome first, then Brave, Edge and Firefox; interface on three surfaces (new-tab dashboard, popup, side panel); Manifest V3 / WebExtensions-compatible; local database, preferably IndexedDB; separate data-access layer; centralized search service; separate rules engine for automation; versioned export format; sync designed for but built later; AI only as an optional layer; a flexible resource model in which bookmarks, collections, workspaces, tab sessions, notes, tasks, articles, highlights, attachments, feeds, widgets and automation rules are related entities, not separate features.
- **Constraints (store policy, if published):** see [[Orbit - Brief Review]] §3.1 to §3.3.
- **Dependencies:** Chrome extension APIs; no server, no third-party service in M1.
- **Assumptions to validate:** one extension can serve all three surfaces within store policy; IndexedDB holds the full data set comfortably; the resource model can be settled in a short spike; a backup file can be written outside the browser without a click each time ([[ORB-116]]).

## Open questions

| # | Question | Owner | Needed by |
| --- | --- | --- | --- |
| 1 | Confirm the intent to publish on the Chrome Web Store (assumed from the request for a public name; [[ORB-ADR-006 - Design for Chrome Web Store publication from the start\|ADR-006]] is proposed on that basis) | Aniki | Before DD-001 |
| 4 | Who is the future user (P2), and is there any evidence beyond Aniki's own need? | Aniki | Before any public release |
| 7 | Performance targets (item counts, dashboard load time). **Answered 2026-11-15:** under 100 ms per action with 5,000 items (NFR-007) | Aniki | After the spike ([[ORB-102]]) |

### Answered

| # | Question | Answer | Date |
| --- | --- | --- | --- |
| 2 | Container levels | Three: Space, Collection (nestable), Item. [[ORB-ADR-005 - Three container levels - Space, Collection, Item\|ADR-005]], choice delegated to Claude's recommendation | 2026-11-14 |
| 3 | Brief's M1 or the re-cut M1 | The re-cut M1 (§5.1) | 2026-11-14 |
| 5 | Hours per week | Variable: Orbit is coded in free time, from 30 minutes to 8 hours on a given day. No calendar is set; stories are kept small enough to advance in a short session | 2026-11-14 |
| 6, 9 | Interface stack | WXT + React + TypeScript + Dexie, no Next.js, no backend before sync. ADR-004 accepted by Aniki | 2026-11-14 |
| 8 | Public name | **Ndabo**, chosen by Aniki. Store, trademark and domain checks are still to do before any listing ([[Orbit - Brief Review]] §9) | 2026-11-14 |

## Change log

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-11-14 | First draft from the product brief |
| 0.2 | 2026-11-14 | M1 re-cut accepted by Aniki: FR-011 to FR-017 added, FR-008 and FR-009 moved to M2; open questions 2, 3, 5 and 6 answered; question 9 added |
| 0.3 | 2026-11-14 | Public name Ndabo chosen (question 8); ADR-004 accepted (questions 6 and 9) |
| 0.4 | 2026-11-14 | NFR-008 added: interface in English and French, stated by Aniki at the start of ORB-101 ([[ORB-ADR-007 - English and French interface with wxt-dev i18n\|ADR-007]]) |
| 0.5 | 2026-11-15 | NFR-009 added: one design system and WCAG 2.2 AA contrast, from Aniki's design rules ([[ORB-122]]) |
| 0.6 | 2026-11-15 | NFR-007 target set (under 100 ms per action with 5,000 items); open question 7 answered ([[ORB-102]]) |
