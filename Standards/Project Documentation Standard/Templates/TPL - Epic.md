---
type: epic
project: '[[{{Project}}]]'
key: {{KEY}}-E{{NN}}
title: {{TITLE}}
milestone: {{MILESTONE}}
status: Backlog
created: {{date}}
tags:
- {{tag}}
- epic
---

# {{KEY}}-E{{NN}} · {{TITLE}}

**Status** `INPUT[inlineSelect(option(Backlog), option(In progress), option(Done)):status]` · **Milestone** {{MILESTONE}}

## Goal

%% One sentence: the user-visible outcome when this epic is done. %%

## Requirements covered

## Stories

```base
filters:
  and:
    - file.inFolder("Projects/{{Project}}/Delivery/Stories")
    - type == "story"
    - 'epic_key == "E{{NN}}"'
formulas:
  Key: 'file.asLink(key)'
properties:
  formula.Key:
    displayName: Key
  title:
    displayName: Story
  priority:
    displayName: Priority
  points:
    displayName: Points
  status:
    displayName: Status
views:
  - type: table
    name: E{{NN}}
    order:
      - formula.Key
      - title
      - priority
      - points
      - status
    sort:
      - property: key
        direction: ASC
```

## Done when

All Must stories are Done and the milestone exit criteria that depend on this epic are met.
