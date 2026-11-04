---
type: resource
created: 2026-11-04
tags: [business-idea, evaluation]
---
# Business Ideas - How I Evaluate

How to judge an idea, price it and decide when to start. Back to [[Business Ideas]]

## My goal

An extra **100,000 FCFA a month** (about 152 €), then scale. The source playbooks' dollar prices are a coaching pitch; I price for my own market.

**Pricing:** set `my_setup_xaf` and `my_monthly_xaf` at the top of each idea note. For per-project ideas (images, listing packs), put the monthly amount one client typically brings in. The hub divides 100,000 by it to show how many clients I need. To change the goal, edit it here and the number in the hub's *Clients for goal* formula.

## Status flow

```mermaid
flowchart LR
  I[Idea] --> S[Shortlisted] --> V[Validating] --> A[Active]
  I --> P[Parked]
  S --> P
  V --> D[Dropped]
  P --> S
```

| Status | Means | Move on when |
| --- | --- | --- |
| Idea | Captured, not yet thought through | I've read it, filled *My notes* and set *My fit* |
| Shortlisted | One of my top 1–3 | I'm ready (checklist below) and pick it |
| Validating | Testing it: tool set up, sample made, first 10 prospects contacted. Everything goes in its **Test Log** | Replies come in, or ~50 contacts with no interest |
| Active | At least one paying client | — |
| Parked | Good, not now | Circumstances change |
| Dropped | Decided against; write why in the idea's *Log* | — |

When an idea becomes **Active**, promote it to a real project with the [[Project Documentation Standard]] (`Projects/<Name>/`) and link it from the idea note.

## My fit (1–5)

- **Skills:** can I deliver it with what I know (Angular, React/Next.js, .NET, mobile)?
- **Market reach:** can I reach these buyers from Cameroon (language, time zone, trust, channels)?
- **Getting paid:** can these buyers pay me easily, and can I receive it?
- **Time:** setup + monthly hours vs the hours I actually have.
- **Issues:** how heavy is its *Issues to resolve* list (license, legal, data, costs)?
- **Interest:** would I still enjoy it in 6 months?

## “Once I'm stable” checklist

- [ ] Stable income covers my base costs without this
- [ ] Hours per week I can commit: ___
- [ ] A way to receive payments (local: mobile money / bank; foreign: ___)
- [ ] A simple service agreement I can reuse
- [ ] A separate sending domain for cold email (bounces burn it)
- [ ] One idea picked; the others stay Parked
