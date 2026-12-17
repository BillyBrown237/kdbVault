---
type: resource
created: 2026-11-04
tags: [business-idea, hub]
---
# Business Ideas

Promising (mostly AI-powered) businesses to try once I'm stable. 19 ideas so far. Each has its own folder in `Ideas/` with an overview (outcome, buyers, issues to resolve, my notes), a *Prompts* note (copy-paste kit) and a *Test Log* (what I tried, costs, results). Where ideas came from is in `Sources/`.

> [!important] My goal: an extra **100,000 FCFA a month**, then scale
> The source prices are a YouTuber's coaching pitch, so I set my own FCFA price in each idea note. **Clients for goal** = 100,000 ÷ my monthly price per client.

How to judge, price and move ideas forward: [[Business Ideas - How I Evaluate]].

Status: ⚪ Idea · ⭐ Shortlisted · 🔵 Validating · 🟢 Active · ⏸️ Parked · ⛔ Dropped. Change it in **Set status** or at the top of an idea note.

## Shortlist and in progress

```base
filters:
  and:
    - file.inFolder("Business Ideas/Ideas")
    - type == "business-idea"
    - or:
        - 'status == "Shortlisted"'
        - 'status == "Validating"'
        - 'status == "Active"'
formulas:
  Idea: 'file.asLink(idea)'
  Badge: 'if(status == "Active", "🟢 Active", if(status == "Validating", "🔵 Validating", if(status == "Shortlisted", "⭐ Shortlisted", if(status == "Parked", "⏸️ Parked", if(status == "Dropped", "⛔ Dropped", "⚪ Idea")))))'
  ClientsForGoal: 'if(my_monthly_xaf > 0, (100000 / my_monthly_xaf).ceil(), "set price")'
properties:
  formula.Idea:
    displayName: Idea
  formula.Badge:
    displayName: Status
  summary:
    displayName: Outcome
  category:
    displayName: Category
  pricing:
    displayName: Pricing
  my_monthly_xaf:
    displayName: My monthly (FCFA)
  formula.ClientsForGoal:
    displayName: Clients for goal
  my_fit:
    displayName: My fit
  source:
    displayName: Source
  status:
    displayName: Set status
views:
  - type: table
    name: Shortlist
    order:
      - formula.Idea
      - formula.Badge
      - summary
      - category
      - pricing
      - my_monthly_xaf
      - formula.ClientsForGoal
      - my_fit
      - source
      - status
    sort:
      - property: my_fit
        direction: DESC
```

## All open ideas

```base
filters:
  and:
    - file.inFolder("Business Ideas/Ideas")
    - type == "business-idea"
    - or:
        - 'status == "Idea"'
        - status.isEmpty()
formulas:
  Idea: 'file.asLink(idea)'
  Badge: 'if(status == "Active", "🟢 Active", if(status == "Validating", "🔵 Validating", if(status == "Shortlisted", "⭐ Shortlisted", if(status == "Parked", "⏸️ Parked", if(status == "Dropped", "⛔ Dropped", "⚪ Idea")))))'
  ClientsForGoal: 'if(my_monthly_xaf > 0, (100000 / my_monthly_xaf).ceil(), "set price")'
properties:
  formula.Idea:
    displayName: Idea
  formula.Badge:
    displayName: Status
  summary:
    displayName: Outcome
  category:
    displayName: Category
  pricing:
    displayName: Pricing
  my_monthly_xaf:
    displayName: My monthly (FCFA)
  formula.ClientsForGoal:
    displayName: Clients for goal
  my_fit:
    displayName: My fit
  source:
    displayName: Source
  status:
    displayName: Set status
views:
  - type: table
    name: Open ideas
    order:
      - formula.Idea
      - formula.Badge
      - summary
      - category
      - pricing
      - my_monthly_xaf
      - formula.ClientsForGoal
      - my_fit
      - source
      - status
    sort:
      - property: category
        direction: ASC
```

## Parked and dropped

```base
filters:
  and:
    - file.inFolder("Business Ideas/Ideas")
    - type == "business-idea"
    - or:
        - 'status == "Parked"'
        - 'status == "Dropped"'
formulas:
  Idea: 'file.asLink(idea)'
  Badge: 'if(status == "Active", "🟢 Active", if(status == "Validating", "🔵 Validating", if(status == "Shortlisted", "⭐ Shortlisted", if(status == "Parked", "⏸️ Parked", if(status == "Dropped", "⛔ Dropped", "⚪ Idea")))))'
  ClientsForGoal: 'if(my_monthly_xaf > 0, (100000 / my_monthly_xaf).ceil(), "set price")'
properties:
  formula.Idea:
    displayName: Idea
  formula.Badge:
    displayName: Status
  summary:
    displayName: Outcome
  category:
    displayName: Category
  pricing:
    displayName: Pricing
  my_monthly_xaf:
    displayName: My monthly (FCFA)
  formula.ClientsForGoal:
    displayName: Clients for goal
  my_fit:
    displayName: My fit
  source:
    displayName: Source
  status:
    displayName: Set status
views:
  - type: table
    name: Parked and dropped
    order:
      - formula.Idea
      - formula.Badge
      - summary
      - category
      - pricing
      - my_monthly_xaf
      - formula.ClientsForGoal
      - my_fit
      - source
      - status
    sort:
      - property: my_fit
        direction: DESC
```

## Sources

| Source | What it is | Ideas |
| --- | --- | --- |
| [[Free Repo Offer Playbook]] | Free GitHub repos sold as done-for-you retainers to US SMBs and startups | 8 |
| [[Local Business Repo Playbook]] | Same author, aimed at local businesses (dentists, HVAC, gyms, contractors, brokers) | 8 |
| [[Pinterest Affiliate with Meta Muse]] | YouTube tutorial: Meta Muse runs a recipe Pinterest account + site that earns from Amazon affiliate links | 1 |

## How this section is organized

```
Business Ideas/
├── Business Ideas.md                  ← this hub
├── Business Ideas - How I Evaluate.md ← goal, pricing, status flow, fit scoring, readiness checklist
├── Sources/                           ← where ideas came from
│   ├── <Source>.md                    ← summary, core idea, rules, my review
│   └── <Source> - Shared Toolkit.md   ← lead and outreach prompts shared by its ideas
└── Ideas/
    └── <Idea>/                        ← one folder per idea; put any extra files here
        ├── <Idea>.md                  ← overview · Issues to resolve · My notes · Open questions · Log
        ├── <Idea> - Prompts.md        ← copy-paste prompts + My variants
        └── <Idea> - Test Log.md       ← milestones, scoreboard, costs, dated test entries
```

## Adding a new idea

1. Create `Ideas/<Idea name>/<Idea name>.md` from the **Business Idea** template, and `<Idea name> - Test Log.md` from **Business Idea Test Log**.
2. If it came from a video or article, add a note in `Sources/` and link it in the `source` property.
3. Fill the outcome, *At a glance*, *Issues to resolve* and *My notes*; set status, fit and price. It appears in the tables above automatically.
