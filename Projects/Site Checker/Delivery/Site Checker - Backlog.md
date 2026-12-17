---
type: backlog
project: "[[Site Checker]]"
created: 2026-11-14
updated: 2026-11-14
tags: [site-checker, backlog]
---
# Site Checker - Backlog

| | |
| --- | --- |
| **Owner** | Aniki |
| **Structure** | Milestone → epic (`Delivery/Epics`) → story (`Delivery/Stories`) |
| **Rules** | Ready = [[Engineering Standards#4. Definition of Ready (story)\|Definition of Ready]] · Done = [[Engineering Standards#5. Definition of Done\|Definition of Done]] |

Live views over the story notes. Status: ⚪ Backlog · 🟢 Ready · 🔵 In progress · 🟣 In review · ✅ Done · ⛔ Dropped.

## Now

```base
filters:
  and:
    - file.inFolder("Projects/Site Checker/Delivery/Stories")
    - type == "story"
    - or:
        - status == "Ready"
        - status == "In progress"
        - status == "In review"
formulas:
  Key: 'file.asLink(key)'
properties:
  formula.Key:
    displayName: Key
  title:
    displayName: Story
  epic:
    displayName: Epic
  priority:
    displayName: Priority
  points:
    displayName: Points
  status:
    displayName: Status
views:
  - type: table
    name: Now
    order:
      - formula.Key
      - title
      - epic
      - priority
      - points
      - status
```

## All stories

```base
filters:
  and:
    - file.inFolder("Projects/Site Checker/Delivery/Stories")
    - type == "story"
formulas:
  Key: 'file.asLink(key)'
properties:
  formula.Key:
    displayName: Key
  title:
    displayName: Story
  milestone:
    displayName: Milestone
  epic:
    displayName: Epic
  priority:
    displayName: Priority
  points:
    displayName: Points
  requirements:
    displayName: Requirements
  depends_on:
    displayName: Depends on
  status:
    displayName: Status
views:
  - type: table
    name: All stories
    order:
      - formula.Key
      - title
      - milestone
      - epic
      - priority
      - points
      - requirements
      - depends_on
      - status
    sort:
      - property: key
        direction: ASC
```
