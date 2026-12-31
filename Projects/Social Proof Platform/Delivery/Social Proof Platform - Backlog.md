---
type: backlog
project: "[[Social Proof Platform]]"
created: 2026-11-04
updated: 2026-12-31
tags: [social-proof-platform, backlog]
---
# Social Proof Platform - Backlog

| | |
| --- | --- |
| **Owner** | Aniki |
| **Structure** | Milestone → epic (`Delivery/Epics`) → story (`Delivery/Stories`) |
| **Rules** | Ready = [[Engineering Standards#4. Definition of Ready (story)\|Definition of Ready]] · Done = [[Engineering Standards#5. Definition of Done\|Definition of Done]] |

Live views over the story notes. Status: ⚪ Backlog · 🟢 Ready · 🔵 In progress · 🟣 In review · ✅ Done · ⛔ Dropped.

29 stories cover M0 and M1 (106 points). Three M2 stories were added on 2026-12-31: [[SPP-030]], [[SPP-031]] and [[SPP-032]] (18 points). The other M2 and M3 stories are written after the beta.

**Suggested order:** SPP-001 to SPP-006, then the thinnest complete path (007, 009, 010, 011, 018, 019, 021, 024, 023), then everything else, ending with SPP-029.

## Now

```base
filters:
  and:
    - file.inFolder("Projects/Social Proof Platform/Delivery/Stories")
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
    - file.inFolder("Projects/Social Proof Platform/Delivery/Stories")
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
