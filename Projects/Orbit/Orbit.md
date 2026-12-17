---
type: project
status: planning
project_key: ORB
adr_prefix: ORB-ADR
tier: M
language: en
standard_version: 1.0
personal_data: false
public_service: false
uptime_promise: false
public_api: false
owner: Aniki
created: 2026-11-14
updated: 2026-11-14
tags: [project, orbit, ndabo, browser-extension, chrome, free-tools]
---
# Orbit

A completely free, local-first browser workspace extension (Chrome first) that combines bookmarks, tabs and sessions, a new-tab dashboard, notes and tasks, so one extension replaces several. **Public name: Ndabo** (chosen 2026-11-14). "Orbit" stays the internal project name for the vault folder, note names and story keys.

**Tier:** M · **Key:** ORB · **Language:** en · Documented per the [[Project Documentation Standard]].

**Current milestone:** M1 Daily driver (in progress): 5 epics, 20 stories, 57 points. [[ORB-101]] in review; [[ORB-122]] (design system) in progress. **To implement:** paste the [[Orbit - Implementation Prompt|Implementation Prompt]] into Claude Code. **Next decisions:** confirm ADR-006 (publish); accept ADR-001 to ADR-003.

## How to read this project

Start with the **[[Orbit - Brief Review|Brief Review]]** (what is strong, what was missed, what to change), then the **[[Orbit - PRD|PRD]]** (principles and M1 requirements as the brief wrote them). The **[[Orbit - Capability Map|Capability Map]]** is the full long-term inventory: 763 numbered capabilities in 17 domains.

## Document index

| Area | Document | Status |
| --- | --- | --- |
| Strategy | [[Orbit - Brief Review\|Brief Review]] (feedback analysis of the brief, with Grok's feedback assessed) | Draft |
| Product | [[Orbit - PRD\|PRD]] | Draft |
| Product | [[Orbit - Capability Map\|Capability Map]] (763 capabilities) | Draft |
| Product | [[Orbit - Glossary\|Glossary]] | Draft |
| Design | [[Orbit - DD-001 System Architecture\|DD-001 System Architecture]] | Draft (empty template) |
| Decisions | [[Orbit - Decision Log\|Decision Log]] · [[ORB-ADR-001 - Every feature free, no paid tiers, no ads\|ADR-001]] · [[ORB-ADR-002 - Local-first storage, no account for local use\|ADR-002]] · [[ORB-ADR-003 - Desktop browser extension, Chrome first, no mobile apps\|ADR-003]] · [[ORB-ADR-004 - WXT, React and TypeScript with Dexie on IndexedDB\|ADR-004]] · [[ORB-ADR-005 - Three container levels - Space, Collection, Item\|ADR-005]] · [[ORB-ADR-006 - Design for Chrome Web Store publication from the start\|ADR-006]] | 2 accepted, 4 proposed |
| Operations | [[Orbit - Incident Response\|Incident Response]] | Draft (empty template) |
| Operations | [[Orbit - Postmortem Template\|Postmortem Template]] | Draft |
| Engineering | [[Orbit - Engineering Notes\|Engineering Notes]] | Draft (empty template) |
| Engineering | [[Orbit - Test Strategy\|Test Strategy]] | Draft (empty template) |
| Delivery | [[Orbit - Roadmap\|Roadmap]] (M1 re-cut; M2 to M11 from the brief) | Draft |
| Delivery | [[Orbit - Risk Register\|Risk Register]] (14 risks) | Draft |
| Delivery | [[Orbit - Backlog\|Backlog]] (M1: epics [[ORB-E01]] to [[ORB-E05]], stories ORB-101 to ORB-119 and [[ORB-122]] · M2 so far: [[ORB-E06]], ORB-120 and ORB-121) | Draft |
| Delivery | [[Orbit - Implementation Prompt\|Implementation Prompt]] (for Claude Code) | Draft |
| Launch | [[Orbit - Production Readiness Review\|Production Readiness Review]] | Draft (empty template) |

## Stack

WXT (Vite) · React + TypeScript · Dexie on IndexedDB · no backend before sync. See [[ORB-ADR-004 - WXT, React and TypeScript with Dexie on IndexedDB|ADR-004]].

## Tasks

- [ ] Accept, change or reject ADR-001 to ADR-003 and ADR-006
- [ ] Start [[ORB-101]] (scaffold), then [[ORB-104]], then the spike [[ORB-102]]
- [ ] Write DD-001 from the spike
- [ ] Check "Ndabo" in the Chrome Web Store, Firefox Add-ons, trademark registers and domains before any listing
- [ ] Note the hours spent on the first five stories to get an hours-per-point rate
- [ ] Decide the "not doing" list (review §3.7)
