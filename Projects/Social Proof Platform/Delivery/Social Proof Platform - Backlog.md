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

29 stories cover M0 and M1 (106 points). Nineteen M2 stories were added since 2026-12-31: [[SPP-030]], [[SPP-031]], [[SPP-032]], [[SPP-033]], [[SPP-034]], [[SPP-035]], [[SPP-036]], [[SPP-037]], [[SPP-038]], [[SPP-039]], [[SPP-040]], [[SPP-041]], [[SPP-042]], [[SPP-043]], [[SPP-044]], [[SPP-045]], [[SPP-046]], [[SPP-047]] and [[SPP-048]] (136 points). The other M2 and M3 stories are written after the beta. "Connect your payments" is kept for M3 and gets no story before the three checks in the [[Social Proof Platform - Roadmap|Roadmap]].

Ideas for later, not chosen with the automations of [[SPP-044]] and [[SPP-045]]: tell the customer that their testimonial is online, and alert the owner to private feedback.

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
