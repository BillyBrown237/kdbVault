---
type: risk-register
project: "[[Orbit]]"
status: draft
version: 0.2
owner: Aniki
created: 2026-11-14
updated: 2026-11-14
tags: [orbit, risk-register]
---
# Orbit - Risk Register

| | |
| --- | --- |
| **Status** | Draft |
| **Owner** | Aniki |
| **Review** | Monthly and at each milestone exit |
| **Scale** | Likelihood and impact 1–5; score = L × I; ≥ 15 critical |
| **Basis** | Risks come from [[Orbit - Brief Review]] and Grok's feedback of 2026-11-14. **All scores are first estimates by Claude, not agreed by Aniki** |

| ID | Risk | L | I | Score | Mitigation | Early warning | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| R1 | Scope: 763 capabilities for one developer; the project stalls or quality drops | 5 | 4 | 20 | Thin first milestone across the five daily problems; an explicit "not doing" list; one milestone in progress at a time | A milestone open for months; features started before the previous ones are in daily use | Open |
| R2 | Data loss: removing or reinstalling the extension clears local data, and there is no account to restore from | 3 | 5 | 15 | Automatic backup to a file outside the browser in the first milestone; versioned export; restore tested at every release | Any manual restore needed; a backup older than a week | Open |
| R3 | Chrome Web Store rejects or removes an all-in-one extension under the single-purpose policy | 3 | 4 | 12 | [[ORB-ADR-006 - Design for Chrome Web Store publication from the start\|ADR-006]]: state one purpose; keep unrelated capabilities out; if needed split into separate extensions | Features added that do not serve the stated purpose | Open |
| R4 | New-tab search design breaks the store rule that search must use the user's default engine | 4 | 3 | 12 | Web search only through the Chrome Search API; Orbit search limited to Orbit content | A search-engine selector in the dashboard design | Open |
| R5 | Plugin system, custom widgets and marketplace cannot be built: Manifest V3 forbids code that is not in the package | 4 | 3 | 12 | Treat as a design question, not a scheduled feature; explore data-driven widgets | Roadmap items that assume third-party code | Open |
| R6 | "Free forever" meets real monthly costs once sync, hosted archiving or AI exist | 3 | 4 | 12 | No hosted service before its funding is decided; prefer file-based sync and user-supplied AI keys | A server or paid API added without an ADR | Open |
| R7 | The data model is wrong and needs a restructuring after real data exists | 3 | 4 | 12 | One-week spike before the first schema; migrations from release one; decide container levels first | Features that need a table per type "just this once" | Open |
| R8 | Background work (backups, feeds, link checks, auto-archive) is unreliable because the browser stops idle extension workers | 3 | 3 | 9 | Design each job around alarms and events; make every job resumable | Jobs that only work while a tab is open | Open |
| R9 | Performance and storage degrade with thousands of items, page snapshots and full-text indexes | 3 | 3 | 9 | Test with real imported bookmarks in the spike; heavy features opt-in; show storage use | Dashboard visibly slower after an import | Open |
| R10 | Broad permissions (history, all sites, downloads) scare users and attract review scrutiny | 3 | 3 | 9 | Request a permission only when its feature is switched on | Manifest grows with each release | Open |
| R11 | The public name "Ndabo" turns out to be taken or protected (only a web search was done; "Orbit", the internal name, is already used by several Chrome extensions) | 2 | 3 | 6 | Search the Chrome Web Store, Firefox Add-ons, trademark registers and the domain before any listing, logo or domain purchase | A product named Ndabo appears in those searches | Open |
| R12 | Browser platform changes (extension API or policy changes; Firefox differences) break features | 3 | 3 | 9 | One abstraction layer over browser APIs; follow Chrome extension release notes | Deprecation notices in the developer console | Open |
| R13 | Orbit takes attention from the other planned projects in the vault and earns nothing | 3 | 3 | 9 | Orbit is the project for free time while the others wait for the new computer (Aniki, 2026-11-14); revisit when that computer arrives | Other projects' milestones slip after the new computer arrives | Open |
| R14 | WXT is still versioned 0.x; an upgrade breaks the build | 3 | 2 | 6 | Pin the version; upgrade deliberately, one minor at a time | Deprecation warnings at build | Open |

## Change log

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-11-14 | First draft |
| 0.2 | 2026-11-14 | R3 and R4 no longer conditional (ADR-006); R13 rescored after Aniki's answer; R14 added |
