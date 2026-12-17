---
type: glossary
project: "[[Orbit]]"
status: draft
version: 0.2
owner: Aniki
created: 2026-11-14
updated: 2026-11-14
tags: [orbit, glossary]
---
# Orbit - Glossary

| | |
| --- | --- |
| **Status** | Draft |
| **Owner** | Aniki |
| **Rule** | One meaning per term, used identically in documents, code and UI |

Definitions come from the product brief, with the container levels fixed by [[ORB-ADR-005 - Three container levels - Space, Collection, Item|ADR-005]].

| Term | Meaning |
| --- | --- |
| Space | The top-level container: a major area of activity or a project (examples: Personal, Work, Frontend Development). Replaces both "Workspace" and "Space" of the brief; "Workspace" is not used as a term |
| Collection | A group of related resources inside a space (example: Angular Resources). A collection may contain other collections. The brief's "Stack" and "Folder" are both collections |
| Item | An individual resource in a collection (example: the Angular documentation) |
| Resource | Any entity the product stores and relates: bookmark, collection, workspace, tab session, note, task, article, highlight, attachment, RSS feed, widget, automation rule |
| Session | A saved set of tabs from one window or the whole browser, restorable later |
| Tab Bankruptcy | One action that saves every tab in every window and clears the browser while keeping the whole working context |
| Dashboard | The page Orbit shows on a new tab, made of widgets |
| Widget | An independent, configurable, movable and removable block on the dashboard |
| Smart collection | A collection whose contents are defined by rules instead of manual placement |
| Command palette | A keyboard-first box to search resources and run actions |
| Local-first | Data lives on the user's device and the product works without a server; synchronization is optional and separate |
| Capability | One numbered line (`C-nnn`) of the [[Orbit - Capability Map]] |
