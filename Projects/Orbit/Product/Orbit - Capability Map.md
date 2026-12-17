---
type: capability-map
project: "[[Orbit]]"
status: draft
version: 0.1
owner: Aniki
created: 2026-11-14
updated: 2026-11-14
tags: [orbit, capability-map]
---
# Orbit - Capability Map

| | |
| --- | --- |
| **Status** | Draft |
| **Owner** | Aniki |
| **Purpose** | Every capability the project may offer, by milestone; not a commitment to dates |
| **Detailed requirements** | [[Orbit - PRD]] |
| **Source** | The product brief Aniki supplied on 2026-11-14 (master feature inventory, 17 domains plus an "additional functionality" list). Wording is the brief's; nothing was added |
| **Review** | [[Orbit - Brief Review]] (what to keep, cut, reorder and verify) |

## How to read this

- **763 capabilities**, numbered `C-001` to `C-763` in the brief's order. Numbers are never reused or renumbered, so a capability can be cited from the PRD, a story or an ADR.
- **Milestone** is `—` until the capability is assigned in the [[Orbit - Roadmap|Roadmap]] and given a requirement ID in the [[Orbit - PRD|PRD]]. This document is a long-term inventory, not the plan.
- **Foundational** marks the six domains the brief calls the foundation of the product.
- The brief repeats some capabilities across domains (for example smart collections, duplicate detection, keyboard shortcuts). They are kept as written; [[Orbit - Brief Review]] lists the overlaps.
- Competitor products named in the brief's notes (Stackboard, Workona, Raindrop.io, Start.me, Speed Dial 2, Momentum, tabExtend) are the brief's references. Checked facts about competitors, with sources and dates, are in [[Orbit - Brief Review]].

## Summary

| Domain | Capabilities | Foundational |
| --- | --- | --- |
| 1. Workspaces and organization | 29 | Yes |
| 2. Bookmark management | 64 | Yes |
| 3. Tab management | 66 | Yes |
| 4. New-tab dashboard | 52 | Yes |
| 5. Personalization and visual customization | 44 |  |
| 6. Tasks and to-do management | 50 |  |
| 7. Notes and personal information | 41 |  |
| 8. Web research and content collection | 42 |  |
| 9. Search and command center | 40 | Yes |
| 10. Productivity widgets | 26 |  |
| 11. RSS and information monitoring | 30 |  |
| 12. Automation and smart organization | 41 |  |
| 13. Sharing and collaboration | 27 |  |
| 14. Import, export, backup and synchronization | 59 | Yes |
| 15. Integrations and extensibility | 41 |  |
| 16. Privacy, security and accessibility | 45 |  |
| 17. Settings, usability and product administration | 42 |  |
| Additional functionality | 24 | |
| **Total** | **763** | |

## Domain 1 · Workspaces and organization

**Foundational.**

Notes from the brief:

- This is the foundation of the entire product.
- Think of the organization system as a hierarchy that can grow without becoming complicated.
- You can choose whether Workspace and Space should be separate concepts during implementation. They don't necessarily need to be two levels in the final UI.

| # | Capability | Group | Milestone |
| --- | --- | --- | --- |
| C-001 | Create unlimited workspaces | General | — |
| C-002 | Create unlimited spaces | General | — |
| C-003 | Create nested collections and folders | General | — |
| C-004 | Rename, duplicate, delete and archive spaces | General | — |
| C-005 | Reorder spaces using drag-and-drop | General | — |
| C-006 | Pin frequently used spaces | General | — |
| C-007 | Add custom icons and colors | General | — |
| C-008 | Add descriptions to spaces | General | — |
| C-009 | Add covers or backgrounds | General | — |
| C-010 | Set default landing spaces | General | — |
| C-011 | Set a favorite workspace | General | — |
| C-012 | Create workspace templates | General | — |
| C-013 | Duplicate entire workspaces | General | — |
| C-014 | Move resources between workspaces | General | — |
| C-015 | Copy resources between workspaces | General | — |
| C-016 | Merge collections | General | — |
| C-017 | Collapse and expand sections | General | — |
| C-018 | Create smart collections based on rules | General | — |
| C-019 | Add custom tags and labels | General | — |
| C-020 | Set custom properties for resources | General | — |
| C-021 | Filter by type, date, tag, domain and status | General | — |
| C-022 | Sort alphabetically, manually, by date or usage | General | — |
| C-023 | Recently accessed spaces | General | — |
| C-024 | Archived workspaces | General | — |
| C-025 | Workspace activity history | General | — |
| C-026 | Workspace-level customization | General | — |
| C-027 | Workspace-specific widgets | General | — |
| C-028 | Workspace-specific search | General | — |
| C-029 | Keyboard shortcuts for switching spaces | General | — |

## Domain 2 · Bookmark management

**Foundational.**

Notes from the brief:

- This needs to be a proper bookmark manager, not simply a grid of website shortcuts.

| # | Capability | Group | Milestone |
| --- | --- | --- | --- |
| C-030 | Add the current webpage | Adding bookmarks | — |
| C-031 | Add a bookmark using the extension popup | Adding bookmarks | — |
| C-032 | Add a bookmark through the context menu | Adding bookmarks | — |
| C-033 | Add a bookmark using a keyboard shortcut | Adding bookmarks | — |
| C-034 | Add bookmarks from selected browser tabs | Adding bookmarks | — |
| C-035 | Save multiple bookmarks at once | Adding bookmarks | — |
| C-036 | Save links selected from a webpage | Adding bookmarks | — |
| C-037 | Save links by pasting URLs | Adding bookmarks | — |
| C-038 | Save links through drag-and-drop | Adding bookmarks | — |
| C-039 | Automatically retrieve webpage titles | Adding bookmarks | — |
| C-040 | Automatically retrieve favicons | Adding bookmarks | — |
| C-041 | Retrieve Open Graph images and descriptions | Adding bookmarks | — |
| C-042 | Allow custom titles and descriptions | Adding bookmarks | — |
| C-043 | Add personal notes to bookmarks | Adding bookmarks | — |
| C-044 | Add tags while saving | Adding bookmarks | — |
| C-045 | Choose destination collection while saving | Adding bookmarks | — |
| C-046 | Suggest destination collections | Adding bookmarks | — |
| C-047 | Detect duplicate URLs | Adding bookmarks | — |
| C-048 | Normalize URLs before saving | Adding bookmarks | — |
| C-049 | Edit, move, duplicate and delete | Managing bookmarks | — |
| C-050 | Multi-select bookmarks | Managing bookmarks | — |
| C-051 | Bulk move and delete | Managing bookmarks | — |
| C-052 | Bulk edit tags | Managing bookmarks | — |
| C-053 | Bulk change descriptions | Managing bookmarks | — |
| C-054 | Drag-and-drop sorting | Managing bookmarks | — |
| C-055 | Pin important bookmarks | Managing bookmarks | — |
| C-056 | Mark favorites | Managing bookmarks | — |
| C-057 | Add custom icons | Managing bookmarks | — |
| C-058 | Add custom thumbnails | Managing bookmarks | — |
| C-059 | Choose thumbnail display mode | Managing bookmarks | — |
| C-060 | Choose between grid and list views | Managing bookmarks | — |
| C-061 | Configure tile size | Managing bookmarks | — |
| C-062 | Display website previews | Managing bookmarks | — |
| C-063 | Open bookmarks in the current tab | Managing bookmarks | — |
| C-064 | Open in a new tab | Managing bookmarks | — |
| C-065 | Open in a new window | Managing bookmarks | — |
| C-066 | Open multiple bookmarks together | Managing bookmarks | — |
| C-067 | Open a complete collection | Managing bookmarks | — |
| C-068 | Copy bookmark URLs | Managing bookmarks | — |
| C-069 | Copy multiple URLs | Managing bookmarks | — |
| C-070 | Generate QR codes for bookmarks | Managing bookmarks | — |
| C-071 | Undo accidental deletions | Managing bookmarks | — |
| C-072 | Recently deleted bookmarks | Managing bookmarks | — |
| C-073 | Restore deleted items | Managing bookmarks | — |
| C-074 | Permanent deletion | Managing bookmarks | — |
| C-075 | Bookmark history | Managing bookmarks | — |
| C-076 | Automatic duplicate detection | Advanced bookmark functionality | — |
| C-077 | Broken-link detection | Advanced bookmark functionality | — |
| C-078 | Redirect detection | Advanced bookmark functionality | — |
| C-079 | Detect changed webpage titles | Advanced bookmark functionality | — |
| C-080 | Detect inaccessible websites | Advanced bookmark functionality | — |
| C-081 | Identify unused bookmarks | Advanced bookmark functionality | — |
| C-082 | Track last-visited dates | Advanced bookmark functionality | — |
| C-083 | Track frequently visited websites | Advanced bookmark functionality | — |
| C-084 | Bookmark usage statistics | Advanced bookmark functionality | — |
| C-085 | Bookmark expiration reminders | Advanced bookmark functionality | — |
| C-086 | Automatic categorization | Advanced bookmark functionality | — |
| C-087 | Smart collections | Advanced bookmark functionality | — |
| C-088 | Automatic tagging rules | Advanced bookmark functionality | — |
| C-089 | Private or password-protected collections | Advanced bookmark functionality | — |
| C-090 | Bookmark recommendations | Advanced bookmark functionality | — |
| C-091 | Detect similar bookmarks | Advanced bookmark functionality | — |
| C-092 | Find related bookmarks | Advanced bookmark functionality | — |
| C-093 | Merge duplicate collections | Advanced bookmark functionality | — |

## Domain 3 · Tab management

**Foundational.**

Notes from the brief:

- This is one of the biggest opportunities to differentiate the product.
- The idea is to give users complete control over their browser tabs.
- I particularly like the idea of a feature called **Tab Bankruptcy**: one action that saves everything across every browser window and clears the browser while preserving the entire working context.
- Stackboard already demonstrates this workflow, while Workona offers more project-oriented tab organization.

| # | Capability | Group | Milestone |
| --- | --- | --- | --- |
| C-094 | Save the current tab | Tab operations | — |
| C-095 | Save selected tabs | Tab operations | — |
| C-096 | Save all tabs in a window | Tab operations | — |
| C-097 | Save all tabs across windows | Tab operations | — |
| C-098 | Save tabs into a collection | Tab operations | — |
| C-099 | Save tabs into an existing workspace | Tab operations | — |
| C-100 | Save tabs into a new collection | Tab operations | — |
| C-101 | Close tabs after saving | Tab operations | — |
| C-102 | Open saved tabs individually | Tab operations | — |
| C-103 | Open entire collections as tabs | Tab operations | — |
| C-104 | Open collections as browser tab groups | Tab operations | — |
| C-105 | Restore tabs in their original order | Tab operations | — |
| C-106 | Restore pinned tabs | Tab operations | — |
| C-107 | Preserve tab-group names and colors | Tab operations | — |
| C-108 | Restore the previously active tab | Tab operations | — |
| C-109 | Search currently open tabs | Tab operations | — |
| C-110 | Switch to an already-open tab | Tab operations | — |
| C-111 | Detect duplicate open tabs | Tab operations | — |
| C-112 | Close duplicate tabs | Tab operations | — |
| C-113 | Close tabs from a specific domain | Tab operations | — |
| C-114 | Close tabs to the left or right | Tab operations | — |
| C-115 | Close all tabs except the active one | Tab operations | — |
| C-116 | Reopen recently closed tabs | Tab operations | — |
| C-117 | Save a temporary tab collection | Tab operations | — |
| C-118 | Save browser sessions | Session management | — |
| C-119 | Save window sessions independently | Session management | — |
| C-120 | Save entire browser sessions | Session management | — |
| C-121 | Name sessions | Session management | — |
| C-122 | Add descriptions and tags to sessions | Session management | — |
| C-123 | Create session folders | Session management | — |
| C-124 | Maintain multiple concurrent sessions | Session management | — |
| C-125 | Restore sessions selectively | Session management | — |
| C-126 | Preview sessions before restoring | Session management | — |
| C-127 | Restore only selected tabs | Session management | — |
| C-128 | Restore sessions into new windows | Session management | — |
| C-129 | Restore sessions as tab groups | Session management | — |
| C-130 | Automatically save sessions | Session management | — |
| C-131 | Session history | Session management | — |
| C-132 | Recently closed sessions | Session management | — |
| C-133 | Session snapshots | Session management | — |
| C-134 | Daily session backups | Session management | — |
| C-135 | Scheduled session backups | Session management | — |
| C-136 | Crash recovery | Session management | — |
| C-137 | Recover sessions after browser restarts | Session management | — |
| C-138 | Compare session snapshots | Session management | — |
| C-139 | Restore a previous snapshot | Session management | — |
| C-140 | Archive sessions without deleting them | Session management | — |
| C-141 | Automatic tab archiving | Advanced tab management | — |
| C-142 | Configure inactivity periods | Advanced tab management | — |
| C-143 | Exclude pinned tabs | Advanced tab management | — |
| C-144 | Exclude specific domains | Advanced tab management | — |
| C-145 | Exclude audio/video-playing tabs | Advanced tab management | — |
| C-146 | Exclude tabs within designated groups | Advanced tab management | — |
| C-147 | Suspend inactive tabs | Advanced tab management | — |
| C-148 | Discard tabs to release memory | Advanced tab management | — |
| C-149 | Automatically group tabs by domain | Advanced tab management | — |
| C-150 | Group tabs by workspace | Advanced tab management | — |
| C-151 | Suggest tab groups using URL similarity | Advanced tab management | — |
| C-152 | Detect abandoned tabs | Advanced tab management | — |
| C-153 | Notify users about excessive tabs | Advanced tab management | — |
| C-154 | Identify duplicate tabs across windows | Advanced tab management | — |
| C-155 | Tab usage statistics | Advanced tab management | — |
| C-156 | Tab memory monitoring, where browser APIs permit | Advanced tab management | — |
| C-157 | Custom rules for automatic tab management | Advanced tab management | — |
| C-158 | One-click browser cleanup | Advanced tab management | — |
| C-159 | Full-window and multi-window tab cleanup | Advanced tab management | — |

## Domain 4 · New-tab dashboard

**Foundational.**

Notes from the brief:

- The new-tab page should be a customizable workspace rather than a fixed bookmark grid.
- The dashboard architecture should support adding new widgets without having to redesign the entire application.

| # | Capability | Group | Milestone |
| --- | --- | --- | --- |
| C-160 | Multiple dashboard pages | Layout | — |
| C-161 | Dashboard pages per workspace | Layout | — |
| C-162 | Multiple columns | Layout | — |
| C-163 | Sections and containers | Layout | — |
| C-164 | Resizable columns | Layout | — |
| C-165 | Drag-and-drop widgets | Layout | — |
| C-166 | Resizable widgets | Layout | — |
| C-167 | Rearrangeable cards | Layout | — |
| C-168 | Grid layouts | Layout | — |
| C-169 | List layouts | Layout | — |
| C-170 | Compact layouts | Layout | — |
| C-171 | Full-width widgets | Layout | — |
| C-172 | Floating widgets | Layout | — |
| C-173 | Hide and show widgets | Layout | — |
| C-174 | Save different dashboard layouts | Layout | — |
| C-175 | Dashboard templates | Layout | — |
| C-176 | Duplicate layouts | Layout | — |
| C-177 | Reset layouts | Layout | — |
| C-178 | Per-workspace dashboard configuration | Layout | — |
| C-179 | Global search bar | Search and navigation | — |
| C-180 | Configurable search provider | Search and navigation | — |
| C-181 | Google, Bing, DuckDuckGo and other search providers | Search and navigation | — |
| C-182 | Custom search engines | Search and navigation | — |
| C-183 | Search suggestions | Search and navigation | — |
| C-184 | Search history | Search and navigation | — |
| C-185 | Quick links | Search and navigation | — |
| C-186 | Recently visited websites | Search and navigation | — |
| C-187 | Frequently visited websites | Search and navigation | — |
| C-188 | Recent bookmarks | Search and navigation | — |
| C-189 | Favorite bookmarks | Search and navigation | — |
| C-190 | Recently used workspaces | Search and navigation | — |
| C-191 | Quick workspace switching | Search and navigation | — |
| C-192 | Custom shortcuts | Search and navigation | — |
| C-193 | Site launcher | Search and navigation | — |
| C-194 | Clock | Dashboard elements | — |
| C-195 | Date | Dashboard elements | — |
| C-196 | Greetings | Dashboard elements | — |
| C-197 | Dynamic background | Dashboard elements | — |
| C-198 | Weather | Dashboard elements | — |
| C-199 | Daily focus | Dashboard elements | — |
| C-200 | Daily quote | Dashboard elements | — |
| C-201 | Search engine selector | Dashboard elements | — |
| C-202 | Quick-access bookmark grid | Dashboard elements | — |
| C-203 | Recently opened tabs | Dashboard elements | — |
| C-204 | Recent browser activity | Dashboard elements | — |
| C-205 | Task overview | Dashboard elements | — |
| C-206 | Notes overview | Dashboard elements | — |
| C-207 | Calendar overview | Dashboard elements | — |
| C-208 | RSS feed overview | Dashboard elements | — |
| C-209 | Countdown timers | Dashboard elements | — |
| C-210 | World clocks | Dashboard elements | — |
| C-211 | Website shortcuts | Dashboard elements | — |

## Domain 5 · Personalization and visual customization

| # | Capability | Group | Milestone |
| --- | --- | --- | --- |
| C-212 | Light mode | Appearance | — |
| C-213 | Dark mode | Appearance | — |
| C-214 | System mode | Appearance | — |
| C-215 | OLED black mode | Appearance | — |
| C-216 | Custom accent colors | Appearance | — |
| C-217 | Custom background colors | Appearance | — |
| C-218 | Gradient backgrounds | Appearance | — |
| C-219 | Custom wallpaper uploads | Appearance | — |
| C-220 | Online wallpaper sources | Appearance | — |
| C-221 | Animated backgrounds | Appearance | — |
| C-222 | Custom fonts | Appearance | — |
| C-223 | Font size adjustment | Appearance | — |
| C-224 | Font weight adjustment | Appearance | — |
| C-225 | Custom border radius | Appearance | — |
| C-226 | Custom shadows | Appearance | — |
| C-227 | Tile transparency | Appearance | — |
| C-228 | Glassmorphism effects | Appearance | — |
| C-229 | Adjustable spacing | Appearance | — |
| C-230 | Adjustable dashboard density | Appearance | — |
| C-231 | Custom widget sizes | Appearance | — |
| C-232 | Custom icons | Appearance | — |
| C-233 | Custom favicon appearance | Appearance | — |
| C-234 | Custom cursor effects, where appropriate | Appearance | — |
| C-235 | Multiple themes | Appearance | — |
| C-236 | Theme presets | Appearance | — |
| C-237 | Theme import/export | Appearance | — |
| C-238 | Custom CSS | Appearance | — |
| C-239 | Per-workspace themes | Appearance | — |
| C-240 | Time-based themes | Appearance | — |
| C-241 | Automatic theme switching | Appearance | — |
| C-242 | Unsplash integration | Visual resources | — |
| C-243 | Custom image backgrounds | Visual resources | — |
| C-244 | Background rotation | Visual resources | — |
| C-245 | Daily wallpapers | Visual resources | — |
| C-246 | Gradient presets | Visual resources | — |
| C-247 | Custom image cropping | Visual resources | — |
| C-248 | Video backgrounds, subject to performance considerations | Visual resources | — |
| C-249 | Custom keyboard shortcuts | Interaction customization | — |
| C-250 | Configurable mouse actions | Interaction customization | — |
| C-251 | Configurable click behavior | Interaction customization | — |
| C-252 | Default opening behavior | Interaction customization | — |
| C-253 | Custom animations | Interaction customization | — |
| C-254 | Reduced-motion mode | Interaction customization | — |
| C-255 | Hide/show dashboard elements | Interaction customization | — |

## Domain 6 · Tasks and to-do management

Notes from the brief:

- You can take inspiration from Momentum, Stackboard and tabExtend.

| # | Capability | Group | Milestone |
| --- | --- | --- | --- |
| C-256 | Create tasks | Task management | — |
| C-257 | Edit tasks | Task management | — |
| C-258 | Delete tasks | Task management | — |
| C-259 | Complete tasks | Task management | — |
| C-260 | Reopen completed tasks | Task management | — |
| C-261 | Task descriptions | Task management | — |
| C-262 | Subtasks | Task management | — |
| C-263 | Checklists | Task management | — |
| C-264 | Task priorities | Task management | — |
| C-265 | Task categories | Task management | — |
| C-266 | Task labels | Task management | — |
| C-267 | Due dates | Task management | — |
| C-268 | Start dates | Task management | — |
| C-269 | Recurring tasks | Task management | — |
| C-270 | Reminders | Task management | — |
| C-271 | Task notes | Task management | — |
| C-272 | Task attachments | Task management | — |
| C-273 | Task links | Task management | — |
| C-274 | Task progress | Task management | — |
| C-275 | Task status | Task management | — |
| C-276 | Task sorting | Task management | — |
| C-277 | Task filtering | Task management | — |
| C-278 | Bulk task management | Task management | — |
| C-279 | Task search | Task management | — |
| C-280 | Task archive | Task management | — |
| C-281 | Task history | Task management | — |
| C-282 | Completed-task history | Task management | — |
| C-283 | Today view | Task management | — |
| C-284 | Upcoming view | Task management | — |
| C-285 | Overdue view | Task management | — |
| C-286 | Calendar view | Task management | — |
| C-287 | List view | Task management | — |
| C-288 | Kanban board | Task management | — |
| C-289 | Task templates | Task management | — |
| C-290 | Tasks associated with specific spaces | Task management | — |
| C-291 | Tasks associated with bookmarks | Task management | — |
| C-292 | Tasks associated with browser sessions | Task management | — |
| C-293 | Daily planning | Advanced task functionality | — |
| C-294 | Weekly planning | Advanced task functionality | — |
| C-295 | Habit tracking | Advanced task functionality | — |
| C-296 | Repeated habits | Advanced task functionality | — |
| C-297 | Streak tracking | Advanced task functionality | — |
| C-298 | Eisenhower matrix | Advanced task functionality | — |
| C-299 | Priority matrix | Advanced task functionality | — |
| C-300 | Daily goals | Advanced task functionality | — |
| C-301 | Time estimation | Advanced task functionality | — |
| C-302 | Time tracking | Advanced task functionality | — |
| C-303 | Focus sessions associated with tasks | Advanced task functionality | — |
| C-304 | Progress statistics | Advanced task functionality | — |
| C-305 | Automatic task cleanup | Advanced task functionality | — |

## Domain 7 · Notes and personal information

| # | Capability | Group | Milestone |
| --- | --- | --- | --- |
| C-306 | Create notes | Notes | — |
| C-307 | Edit and delete notes | Notes | — |
| C-308 | Rich-text editor | Notes | — |
| C-309 | Markdown support | Notes | — |
| C-310 | Headings | Notes | — |
| C-311 | Lists | Notes | — |
| C-312 | Checklists | Notes | — |
| C-313 | Code blocks | Notes | — |
| C-314 | Tables | Notes | — |
| C-315 | Images | Notes | — |
| C-316 | File attachments | Notes | — |
| C-317 | Links | Notes | — |
| C-318 | Notes associated with bookmarks | Notes | — |
| C-319 | Notes associated with spaces | Notes | — |
| C-320 | Pinned notes | Notes | — |
| C-321 | Favorite notes | Notes | — |
| C-322 | Search notes | Notes | — |
| C-323 | Tags and labels | Notes | — |
| C-324 | Note colors | Notes | — |
| C-325 | Note categories | Notes | — |
| C-326 | Note templates | Notes | — |
| C-327 | Note version history | Notes | — |
| C-328 | Autosave | Notes | — |
| C-329 | Quick scratchpad | Notes | — |
| C-330 | Persistent sticky notes | Notes | — |
| C-331 | Archive notes | Notes | — |
| C-332 | Export notes | Notes | — |
| C-333 | Import notes | Notes | — |
| C-334 | Backlinks between notes | Advanced note-taking | — |
| C-335 | Internal links | Advanced note-taking | — |
| C-336 | Linked resources | Advanced note-taking | — |
| C-337 | Graph of connected notes | Advanced note-taking | — |
| C-338 | Knowledge pages | Advanced note-taking | — |
| C-339 | Daily notes | Advanced note-taking | — |
| C-340 | Meeting notes | Advanced note-taking | — |
| C-341 | Research notes | Advanced note-taking | — |
| C-342 | Reusable templates | Advanced note-taking | — |
| C-343 | Automatic table of contents | Advanced note-taking | — |
| C-344 | Note attachments | Advanced note-taking | — |
| C-345 | Note-to-task conversion | Advanced note-taking | — |
| C-346 | Task-to-note linking | Advanced note-taking | — |

## Domain 8 · Web research and content collection

Notes from the brief:

- This is where the product begins to overlap with Raindrop.io and personal knowledge management platforms.
- Raindrop is a good benchmark for this domain: it provides full-text search, web archives, annotations, reminders and duplicate/broken-link detection.

| # | Capability | Group | Milestone |
| --- | --- | --- | --- |
| C-347 | Save articles | Content capture | — |
| C-348 | Save blog posts | Content capture | — |
| C-349 | Save documentation | Content capture | — |
| C-350 | Save PDF links | Content capture | — |
| C-351 | Save images | Content capture | — |
| C-352 | Save videos | Content capture | — |
| C-353 | Save YouTube links | Content capture | — |
| C-354 | Save social media posts | Content capture | — |
| C-355 | Save online products | Content capture | — |
| C-356 | Save GitHub repositories | Content capture | — |
| C-357 | Save code snippets | Content capture | — |
| C-358 | Save selected text | Content capture | — |
| C-359 | Save screenshots | Content capture | — |
| C-360 | Save webpage metadata | Content capture | — |
| C-361 | Save webpage descriptions | Content capture | — |
| C-362 | Save original URLs | Content capture | — |
| C-363 | Save publication dates when available | Content capture | — |
| C-364 | Reading list | Reading experience | — |
| C-365 | Read later | Reading experience | — |
| C-366 | Mark as read | Reading experience | — |
| C-367 | Mark as unread | Reading experience | — |
| C-368 | Reading progress | Reading experience | — |
| C-369 | Reading time estimates | Reading experience | — |
| C-370 | Reader mode | Reading experience | — |
| C-371 | Distraction-free reading | Reading experience | — |
| C-372 | Text highlighting | Reading experience | — |
| C-373 | Annotations | Reading experience | — |
| C-374 | Personal comments | Reading experience | — |
| C-375 | Highlight colors | Reading experience | — |
| C-376 | Search within saved content | Reading experience | — |
| C-377 | Reading history | Reading experience | — |
| C-378 | Reading statistics | Reading experience | — |
| C-379 | Save webpage snapshots | Web archiving | — |
| C-380 | Save pages as PDF | Web archiving | — |
| C-381 | Save webpage content for offline access | Web archiving | — |
| C-382 | Save images and attachments | Web archiving | — |
| C-383 | Archive important articles | Web archiving | — |
| C-384 | Preserve original URLs | Web archiving | — |
| C-385 | Archive timestamps | Web archiving | — |
| C-386 | View previous snapshots | Web archiving | — |
| C-387 | Compare archived versions | Web archiving | — |
| C-388 | Recover saved content after the original page disappears | Web archiving | — |

## Domain 9 · Search and command center

**Foundational.**

Notes from the brief:

- I would consider this one of the most important parts of the experience.
- Users should not need to remember where they saved something.
- Think of something similar to Raycast or Alfred, but inside the browser workspace.
- Speed Dial 2's recent Jump and natural-language search features are especially worth studying.

| # | Capability | Group | Milestone |
| --- | --- | --- | --- |
| C-389 | Search across all spaces | Global search | — |
| C-390 | Search all bookmarks | Global search | — |
| C-391 | Search all collections | Global search | — |
| C-392 | Search open tabs | Global search | — |
| C-393 | Search saved sessions | Global search | — |
| C-394 | Search notes | Global search | — |
| C-395 | Search tasks | Global search | — |
| C-396 | Search tags | Global search | — |
| C-397 | Search saved articles | Global search | — |
| C-398 | Search webpage content | Global search | — |
| C-399 | Search by domain | Global search | — |
| C-400 | Search by date | Global search | — |
| C-401 | Search by item type | Global search | — |
| C-402 | Search by creation date | Global search | — |
| C-403 | Search by last access date | Global search | — |
| C-404 | Search by workspace | Global search | — |
| C-405 | Fuzzy search | Global search | — |
| C-406 | Typo tolerance | Global search | — |
| C-407 | Recently searched queries | Global search | — |
| C-408 | Search suggestions | Global search | — |
| C-409 | Search history | Global search | — |
| C-410 | Search filters | Global search | — |
| C-411 | Search operators | Global search | — |
| C-412 | Natural-language search | Global search | — |
| C-413 | Keyboard-first command palette | Command palette | — |
| C-414 | Search resources | Command palette | — |
| C-415 | Switch spaces | Command palette | — |
| C-416 | Open bookmarks | Command palette | — |
| C-417 | Save current page | Command palette | — |
| C-418 | Create bookmarks | Command palette | — |
| C-419 | Create tasks | Command palette | — |
| C-420 | Create notes | Command palette | — |
| C-421 | Open recent sessions | Command palette | — |
| C-422 | Restore sessions | Command palette | — |
| C-423 | Manage tabs | Command palette | — |
| C-424 | Change themes | Command palette | — |
| C-425 | Open settings | Command palette | — |
| C-426 | Execute bulk actions | Command palette | — |
| C-427 | Command history | Command palette | — |
| C-428 | Custom commands | Command palette | — |

## Domain 10 · Productivity widgets

Notes from the brief:

- Every widget should be independent, configurable, movable and optionally removable.
- Start.me is a useful benchmark for the widget ecosystem: its feature set includes bookmarks, notes, tasks, calendars, RSS, embeds, weather and charts.

| # | Capability | Group | Milestone |
| --- | --- | --- | --- |
| C-429 | Clock widget: time, date and formats | Widgets | — |
| C-430 | World clock widget: multiple time zones | Widgets | — |
| C-431 | Weather widget: current weather and forecasts | Widgets | — |
| C-432 | Calendar widget: daily, weekly and monthly events | Widgets | — |
| C-433 | Tasks widget: task overview and quick completion | Widgets | — |
| C-434 | Notes widget: pinned notes and scratchpad | Widgets | — |
| C-435 | Pomodoro widget: focus and break timers | Widgets | — |
| C-436 | Countdown widget: important dates and deadlines | Widgets | — |
| C-437 | Habit tracker widget: daily habits and streaks | Widgets | — |
| C-438 | RSS widget: news and article feeds | Widgets | — |
| C-439 | Quote widget: inspirational or custom quotes | Widgets | — |
| C-440 | Search widget: web search | Widgets | — |
| C-441 | Bookmarks widget: favorite websites | Widgets | — |
| C-442 | Recent tabs widget: recently opened websites | Widgets | — |
| C-443 | Recent bookmarks widget: recently saved links | Widgets | — |
| C-444 | GitHub widget: repositories, issues and activity | Widgets | — |
| C-445 | Finance widget: selected market information | Widgets | — |
| C-446 | Calculator widget: basic calculations | Widgets | — |
| C-447 | Clipboard widget: recently copied text, subject to browser permissions | Widgets | — |
| C-448 | Calendar agenda widget: today's meetings | Widgets | — |
| C-449 | Website embed widget: display external pages | Widgets | — |
| C-450 | Custom HTML widget: user-defined content | Widgets | — |
| C-451 | Custom iframe widget: external applications | Widgets | — |
| C-452 | Charts widget: configurable data visualizations | Widgets | — |
| C-453 | System shortcuts widget: quick access to applications and websites | Widgets | — |
| C-454 | Focus widget: daily priorities and progress | Widgets | — |

## Domain 11 · RSS and information monitoring

| # | Capability | Group | Milestone |
| --- | --- | --- | --- |
| C-455 | Add RSS feeds | RSS functionality | — |
| C-456 | Add Atom feeds | RSS functionality | — |
| C-457 | Discover feeds from websites | RSS functionality | — |
| C-458 | Organize feeds into folders | RSS functionality | — |
| C-459 | Subscribe to multiple sources | RSS functionality | — |
| C-460 | Display latest articles | RSS functionality | — |
| C-461 | Mark articles as read | RSS functionality | — |
| C-462 | Save articles | RSS functionality | — |
| C-463 | Search feed content | RSS functionality | — |
| C-464 | Filter feeds | RSS functionality | — |
| C-465 | Hide read articles | RSS functionality | — |
| C-466 | Star important articles | RSS functionality | — |
| C-467 | Article previews | RSS functionality | — |
| C-468 | Open original articles | RSS functionality | — |
| C-469 | Feed refresh intervals | RSS functionality | — |
| C-470 | Feed error detection | RSS functionality | — |
| C-471 | Feed import/export | RSS functionality | — |
| C-472 | OPML import/export | RSS functionality | — |
| C-473 | Unread counters | RSS functionality | — |
| C-474 | Feed notifications | RSS functionality | — |
| C-475 | Custom feed widgets | RSS functionality | — |
| C-476 | Multiple feed layouts | RSS functionality | — |
| C-477 | Website change monitoring | Advanced monitoring | — |
| C-478 | Detect new articles | Advanced monitoring | — |
| C-479 | Monitor GitHub releases | Advanced monitoring | — |
| C-480 | Monitor repository updates | Advanced monitoring | — |
| C-481 | Monitor specific webpages for changes | Advanced monitoring | — |
| C-482 | Keyword monitoring | Advanced monitoring | — |
| C-483 | Custom notification rules | Advanced monitoring | — |
| C-484 | Change history | Advanced monitoring | — |

## Domain 12 · Automation and smart organization

Notes from the brief:

- This domain can grow significantly over time.
- AI should not be a required dependency. Later, we can consider local models and user-provided API keys so AI functionality doesn't create mandatory usage charges.

| # | Capability | Group | Milestone |
| --- | --- | --- | --- |
| C-485 | Automatically categorize bookmarks | Automatic organization | — |
| C-486 | Suggest folders | Automatic organization | — |
| C-487 | Suggest tags | Automatic organization | — |
| C-488 | Detect duplicate bookmarks | Automatic organization | — |
| C-489 | Suggest related bookmarks | Automatic organization | — |
| C-490 | Suggest relevant collections | Automatic organization | — |
| C-491 | Automatically group tabs | Automatic organization | — |
| C-492 | Detect inactive tabs | Automatic organization | — |
| C-493 | Automatically archive tabs | Automatic organization | — |
| C-494 | Identify frequently visited websites | Automatic organization | — |
| C-495 | Detect broken links | Automatic organization | — |
| C-496 | Suggest unused bookmarks to archive | Automatic organization | — |
| C-497 | When a page is saved, add a tag | User-defined automation | — |
| C-498 | When a domain matches, assign a collection | User-defined automation | — |
| C-499 | When a tab is inactive, archive it | User-defined automation | — |
| C-500 | When a bookmark is created, apply a rule | User-defined automation | — |
| C-501 | When a task becomes overdue, notify me | User-defined automation | — |
| C-502 | When an RSS article matches a keyword, save it | User-defined automation | — |
| C-503 | When a bookmark breaks, notify me | User-defined automation | — |
| C-504 | When a specific workspace is opened, show its dashboard | User-defined automation | — |
| C-505 | Scheduled routines | User-defined automation | — |
| C-506 | Custom automation rules | User-defined automation | — |
| C-507 | Rule templates | User-defined automation | — |
| C-508 | Automation history | User-defined automation | — |
| C-509 | Enable/disable individual automations | User-defined automation | — |
| C-510 | Automatically name collections | AI-assisted functionality | — |
| C-511 | Categorize saved links | AI-assisted functionality | — |
| C-512 | Generate descriptions | AI-assisted functionality | — |
| C-513 | Extract useful keywords | AI-assisted functionality | — |
| C-514 | Summarize articles | AI-assisted functionality | — |
| C-515 | Summarize PDFs | AI-assisted functionality | — |
| C-516 | Summarize videos and transcripts where accessible | AI-assisted functionality | — |
| C-517 | Generate tags | AI-assisted functionality | — |
| C-518 | Find related resources | AI-assisted functionality | — |
| C-519 | Search using natural language | AI-assisted functionality | — |
| C-520 | Ask questions about saved research | AI-assisted functionality | — |
| C-521 | Generate notes from webpages | AI-assisted functionality | — |
| C-522 | Extract action items from articles | AI-assisted functionality | — |
| C-523 | Suggest tasks based on saved content | AI-assisted functionality | — |
| C-524 | Organize messy workspaces | AI-assisted functionality | — |
| C-525 | Identify potentially redundant collections | AI-assisted functionality | — |

## Domain 13 · Sharing and collaboration

Notes from the brief:

- You won't need this initially, but the architecture should eventually allow it.
- Workona is a useful reference for spaces that combine tabs, links, notes and tasks.

| # | Capability | Group | Milestone |
| --- | --- | --- | --- |
| C-526 | Share a bookmark | Sharing | — |
| C-527 | Share a collection | Sharing | — |
| C-528 | Share a complete workspace | Sharing | — |
| C-529 | Generate public links | Sharing | — |
| C-530 | Generate private links | Sharing | — |
| C-531 | Read-only sharing | Sharing | — |
| C-532 | Editable sharing | Sharing | — |
| C-533 | Password-protected sharing | Sharing | — |
| C-534 | Link expiration | Sharing | — |
| C-535 | Revoke sharing links | Sharing | — |
| C-536 | Export a collection as a shareable file | Sharing | — |
| C-537 | Import another user's collection | Sharing | — |
| C-538 | Invite collaborators | Collaboration | — |
| C-539 | Shared workspaces | Collaboration | — |
| C-540 | Shared bookmarks | Collaboration | — |
| C-541 | Shared notes | Collaboration | — |
| C-542 | Shared tasks | Collaboration | — |
| C-543 | Comments | Collaboration | — |
| C-544 | Activity history | Collaboration | — |
| C-545 | User permissions | Collaboration | — |
| C-546 | Owner, editor and viewer roles | Collaboration | — |
| C-547 | Collaboration notifications | Collaboration | — |
| C-548 | Shared templates | Collaboration | — |
| C-549 | Team workspaces | Collaboration | — |
| C-550 | Collaborative research collections | Collaboration | — |
| C-551 | Change history | Collaboration | — |
| C-552 | Conflict resolution | Collaboration | — |

## Domain 14 · Import, export, backup and synchronization

**Foundational.**

Notes from the brief:

- This is extremely important. Users must never feel trapped in your product.
- I would make local storage the primary source of truth initially. Cloud synchronization should be a separate capability, not something the entire application depends on.

| # | Capability | Group | Milestone |
| --- | --- | --- | --- |
| C-553 | Chrome bookmarks | Import | — |
| C-554 | Brave bookmarks | Import | — |
| C-555 | Edge bookmarks | Import | — |
| C-556 | Firefox bookmarks | Import | — |
| C-557 | Safari bookmark HTML exports | Import | — |
| C-558 | HTML bookmark files | Import | — |
| C-559 | JSON files | Import | — |
| C-560 | CSV files | Import | — |
| C-561 | Raindrop exports | Import | — |
| C-562 | Other supported bookmark formats | Import | — |
| C-563 | Saved sessions | Import | — |
| C-564 | Previously exported workspaces | Import | — |
| C-565 | Notes and tasks | Import | — |
| C-566 | OPML feeds | Import | — |
| C-567 | Collection exports | Import | — |
| C-568 | Export all bookmarks | Export | — |
| C-569 | Export individual spaces | Export | — |
| C-570 | Export individual collections | Export | — |
| C-571 | Export sessions | Export | — |
| C-572 | Export notes | Export | — |
| C-573 | Export tasks | Export | — |
| C-574 | Export RSS subscriptions | Export | — |
| C-575 | Export complete workspace | Export | — |
| C-576 | HTML export | Export | — |
| C-577 | JSON export | Export | — |
| C-578 | CSV export | Export | — |
| C-579 | Markdown export for notes | Export | — |
| C-580 | OPML export for feeds | Export | — |
| C-581 | PDF reports where relevant | Export | — |
| C-582 | Manual backup | Backup and recovery | — |
| C-583 | Automatic backups | Backup and recovery | — |
| C-584 | Scheduled backups | Backup and recovery | — |
| C-585 | Backup to a chosen folder | Backup and recovery | — |
| C-586 | Multiple backup versions | Backup and recovery | — |
| C-587 | Backup restoration | Backup and recovery | — |
| C-588 | Selective restoration | Backup and recovery | — |
| C-589 | Backup validation | Backup and recovery | — |
| C-590 | Backup encryption | Backup and recovery | — |
| C-591 | Backup history | Backup and recovery | — |
| C-592 | Import from backup | Backup and recovery | — |
| C-593 | Data migration between installations | Backup and recovery | — |
| C-594 | Recovery after extension failure | Backup and recovery | — |
| C-595 | Browser-native synchronization where suitable | Synchronization | — |
| C-596 | Optional account-based synchronization | Synchronization | — |
| C-597 | Synchronize bookmarks | Synchronization | — |
| C-598 | Synchronize workspaces | Synchronization | — |
| C-599 | Synchronize notes | Synchronization | — |
| C-600 | Synchronize tasks | Synchronization | — |
| C-601 | Synchronize settings | Synchronization | — |
| C-602 | Synchronize themes | Synchronization | — |
| C-603 | Synchronize dashboard layouts | Synchronization | — |
| C-604 | Synchronize sessions | Synchronization | — |
| C-605 | Conflict resolution | Synchronization | — |
| C-606 | Offline-first operation | Synchronization | — |
| C-607 | Queue changes while offline | Synchronization | — |
| C-608 | Synchronization status | Synchronization | — |
| C-609 | Manual synchronization | Synchronization | — |
| C-610 | Selective synchronization | Synchronization | — |
| C-611 | End-to-end encrypted synchronization | Synchronization | — |

## Domain 15 · Integrations and extensibility

Notes from the brief:

- An advanced possibility is an MCP server so AI tools can search, save and organize a user's browser resources with their authorization.

| # | Capability | Group | Milestone |
| --- | --- | --- | --- |
| C-612 | Chrome bookmarks | Browser integrations | — |
| C-613 | Chrome tabs | Browser integrations | — |
| C-614 | Chrome tab groups | Browser integrations | — |
| C-615 | Browser history | Browser integrations | — |
| C-616 | Browser downloads | Browser integrations | — |
| C-617 | Context menus | Browser integrations | — |
| C-618 | Keyboard commands | Browser integrations | — |
| C-619 | Browser notifications | Browser integrations | — |
| C-620 | Browser side panel | Browser integrations | — |
| C-621 | Browser toolbar popup | Browser integrations | — |
| C-622 | Browser session recovery | Browser integrations | — |
| C-623 | Google Calendar | External integrations | — |
| C-624 | Outlook Calendar | External integrations | — |
| C-625 | CalDAV calendars | External integrations | — |
| C-626 | GitHub | External integrations | — |
| C-627 | GitLab | External integrations | — |
| C-628 | Notion | External integrations | — |
| C-629 | Trello | External integrations | — |
| C-630 | Todoist | External integrations | — |
| C-631 | Google Drive | External integrations | — |
| C-632 | Dropbox | External integrations | — |
| C-633 | OneDrive | External integrations | — |
| C-634 | Slack | External integrations | — |
| C-635 | Discord | External integrations | — |
| C-636 | YouTube | External integrations | — |
| C-637 | Pocket-compatible import | External integrations | — |
| C-638 | RSS services | External integrations | — |
| C-639 | Weather providers | External integrations | — |
| C-640 | Search engine providers | External integrations | — |
| C-641 | Public API | Developer extensibility | — |
| C-642 | Webhooks | Developer extensibility | — |
| C-643 | Custom integrations | Developer extensibility | — |
| C-644 | Plugin system | Developer extensibility | — |
| C-645 | Custom widgets | Developer extensibility | — |
| C-646 | Custom actions | Developer extensibility | — |
| C-647 | Custom search providers | Developer extensibility | — |
| C-648 | Custom URL handlers | Developer extensibility | — |
| C-649 | Import/export adapters | Developer extensibility | — |
| C-650 | Browser extension integration | Developer extensibility | — |
| C-651 | Developer documentation | Developer extensibility | — |
| C-652 | Integration marketplace | Developer extensibility | — |

## Domain 16 · Privacy, security and accessibility

Notes from the brief:

- These shouldn't be considered optional premium features.

| # | Capability | Group | Milestone |
| --- | --- | --- | --- |
| C-653 | No advertisements | Privacy | — |
| C-654 | No selling personal data | Privacy | — |
| C-655 | No unnecessary tracking | Privacy | — |
| C-656 | No mandatory account for local use | Privacy | — |
| C-657 | Minimal browser permissions | Privacy | — |
| C-658 | Local-first data storage | Privacy | — |
| C-659 | Clear data ownership | Privacy | — |
| C-660 | Full data export | Privacy | — |
| C-661 | Transparent privacy documentation | Privacy | — |
| C-662 | No external analytics by default | Privacy | — |
| C-663 | Control over external integrations | Privacy | — |
| C-664 | Control over AI providers | Privacy | — |
| C-665 | Optional telemetry with explicit consent | Privacy | — |
| C-666 | Secure storage of sensitive settings | Security | — |
| C-667 | Encrypted backups | Security | — |
| C-668 | End-to-end encryption for cloud synchronization | Security | — |
| C-669 | Secure authentication when accounts are introduced | Security | — |
| C-670 | Password-protected collections | Security | — |
| C-671 | Automatic session locking | Security | — |
| C-672 | Sensitive-resource visibility controls | Security | — |
| C-673 | Secure deletion options | Security | — |
| C-674 | Protection against malicious imported data | Security | — |
| C-675 | Safe handling of external links | Security | — |
| C-676 | Permission audits | Security | — |
| C-677 | Dependency vulnerability monitoring | Security | — |
| C-678 | Full keyboard navigation | Accessibility | — |
| C-679 | Screen-reader support | Accessibility | — |
| C-680 | Accessible color contrast | Accessibility | — |
| C-681 | Reduced motion | Accessibility | — |
| C-682 | Adjustable font sizes | Accessibility | — |
| C-683 | Focus indicators | Accessibility | — |
| C-684 | Logical tab navigation | Accessibility | — |
| C-685 | Tooltips | Accessibility | — |
| C-686 | Accessible dialogs | Accessibility | — |
| C-687 | Keyboard shortcut customization | Accessibility | — |
| C-688 | Automatic saving | Reliability | — |
| C-689 | Crash recovery | Reliability | — |
| C-690 | Data integrity checks | Reliability | — |
| C-691 | Database migrations | Reliability | — |
| C-692 | Error reporting | Reliability | — |
| C-693 | Diagnostic exports | Reliability | — |
| C-694 | Performance monitoring | Reliability | — |
| C-695 | Storage usage visibility | Reliability | — |
| C-696 | Graceful handling of unavailable APIs | Reliability | — |
| C-697 | Offline error recovery | Reliability | — |

## Domain 17 · Settings, usability and product administration

| # | Capability | Group | Milestone |
| --- | --- | --- | --- |
| C-698 | First-time onboarding | User experience | — |
| C-699 | Import existing bookmarks during onboarding | User experience | — |
| C-700 | Sample workspace | User experience | — |
| C-701 | Empty-state guidance | User experience | — |
| C-702 | Interactive tutorials | User experience | — |
| C-703 | Keyboard shortcut reference | User experience | — |
| C-704 | Command palette help | User experience | — |
| C-705 | Contextual help | User experience | — |
| C-706 | Undo and redo | User experience | — |
| C-707 | Confirmation for destructive actions | User experience | — |
| C-708 | Recently used items | User experience | — |
| C-709 | Recently accessed workspaces | User experience | — |
| C-710 | Global settings | User experience | — |
| C-711 | Per-workspace settings | User experience | — |
| C-712 | Search settings | User experience | — |
| C-713 | Notification settings | User experience | — |
| C-714 | Data and storage settings | User experience | — |
| C-715 | Reset configuration | User experience | — |
| C-716 | Feature toggles | Advanced configuration | — |
| C-717 | Custom keyboard shortcuts | Advanced configuration | — |
| C-718 | Workspace templates | Advanced configuration | — |
| C-719 | Dashboard templates | Advanced configuration | — |
| C-720 | Theme management | Advanced configuration | — |
| C-721 | Import/export configuration | Advanced configuration | — |
| C-722 | Storage management | Advanced configuration | — |
| C-723 | Permission management | Advanced configuration | — |
| C-724 | Debug mode | Advanced configuration | — |
| C-725 | Extension diagnostics | Advanced configuration | — |
| C-726 | Update history | Advanced configuration | — |
| C-727 | Changelog | Advanced configuration | — |
| C-728 | Documentation | Advanced configuration | — |
| C-729 | Most visited domains | Usage insights | — |
| C-730 | Most frequently used bookmarks | Usage insights | — |
| C-731 | Number of saved bookmarks | Usage insights | — |
| C-732 | Number of open tabs | Usage insights | — |
| C-733 | Number of archived tabs | Usage insights | — |
| C-734 | Time spent browsing, subject to permission and privacy controls | Usage insights | — |
| C-735 | Workspace usage | Usage insights | — |
| C-736 | Recently used resources | Usage insights | — |
| C-737 | Unused bookmark reports | Usage insights | — |
| C-738 | Storage consumption | Usage insights | — |
| C-739 | Productivity statistics | Usage insights | — |

## Additional functionality worth considering

A separate list in the brief: not needed to compete at first, kept as future possibilities.

| # | Capability | Group | Milestone |
| --- | --- | --- | --- |
| C-740 | Browser launch profiles: different starting configurations for different activities | Additional | — |
| C-741 | Project templates: preconfigured collections of links, tasks and notes | Additional | — |
| C-742 | Website launcher: open frequently used web applications | Additional | — |
| C-743 | Website shortcuts: custom shortcuts such as `gh` to open GitHub | Additional | — |
| C-744 | URL aliases: assign memorable names to websites | Additional | — |
| C-745 | Custom search commands: search specific websites directly | Additional | — |
| C-746 | Link previews: preview pages without opening them | Additional | — |
| C-747 | Link categorization rules: automatically organize based on domain and keywords | Additional | — |
| C-748 | Personal knowledge graph: visualize relationships between resources | Additional | — |
| C-749 | Saved workflows: reopen a complete working environment | Additional | — |
| C-750 | Multi-window layouts: restore a complete multi-window arrangement | Additional | — |
| C-751 | Website blocker: block distracting websites during focus sessions | Additional | — |
| C-752 | Focus mode: hide distracting dashboard elements | Additional | — |
| C-753 | Distraction monitoring: identify patterns of tab switching | Additional | — |
| C-754 | Bookmark collections as launchpads: open a complete set of applications for a project | Additional | — |
| C-755 | Universal clipboard: access recently copied links and snippets | Additional | — |
| C-756 | Snippet manager: store reusable text, commands and code | Additional | — |
| C-757 | Password-manager integration: quick access to an external password manager | Additional | — |
| C-758 | Developer resource library: store documentation, repositories and development tools | Additional | — |
| C-759 | Custom dashboards: build entirely different pages for different activities | Additional | — |
| C-760 | AI research assistant: ask questions about your saved resources | Additional | — |
| C-761 | Offline resource library: keep selected documentation available offline | Additional | — |
| C-762 | Website change tracker: monitor important webpages for updates | Additional | — |
| C-763 | Local automation engine: execute user-defined browser organization rules | Additional | — |

## Sources
- Product brief supplied by Aniki in the Claude conversation of 2026-11-14 (written in an earlier AI conversation; competitor mentions in it were not re-checked here).

## Change log

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-11-14 | First draft: the brief's full inventory, numbered |
