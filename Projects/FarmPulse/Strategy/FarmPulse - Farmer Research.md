---
type: research
project: "[[FarmPulse]]"
status: draft
version: 0.1
owner: Aniki
created: 2027-01-01
updated: 2027-01-01
tags: [farmpulse, research]
---

# FarmPulse - Farmer Research

| | |
| --- | --- |
| **Status** | Draft, one farmer so far |
| **Owner** | Aniki |
| **Purpose** | What farmers say in their own words, and the rule drawn from each answer |
| **Downstream** | [[FarmPulse - PRD]] · [[FarmPulse - DD-004 Broiler Batches\|DD-004]] · [[FarmPulse - DD-005 Pig Breeding and Litters\|DD-005]] · [[FarmPulse - DD-006 Sales, Payments and Profit\|DD-006]] |

Source: Aniki's father, a broiler farmer and pig rearer. Aniki relayed the answers from their conversations on 2027-01-01. The answers are in Aniki's words. The "Design rule" lines are Claude's interpretation and still need a check with him.

## 1. When you separate sick birds, how do you count their cost afterwards?

> a batch of 1000 chicks for example , if some are sick they are separated but once they are healed they are put back in the batch , and their cost is calculated same time with the batch , so the medication to treat them is part of the batch's cost

**Design rule:** isolating sick birds is not a batch split. It is a temporary group inside the batch: birds go in, then return or die. All costs stay with the batch.

## 2. How many deaths in a day make you worry?

> deaths in a day , normally deaths shoudn't occur every day and from like 5 a day everyday that's a problem meaning something is slowly killin them

**Design rule:** alert when deaths reach a configurable number on consecutive days. Proposed default: 5 a day for 2 days in a row, for a batch of 1000. This replaces "2.5 times the 7-day average".

## 3. Do you sell a whole batch at once, and do buyers pay later?

> batches are sold not at once but he contacts people some take 400 at once , some take 150 at once it depends and the sale price is negotiated inbetween them , some can take one for 1500 another takes one for 4000 , yeah some people pay cash while some people pay after reselling the chicken it varies , some chichen are even eaten at home so it doesn't count as sold

**Design rule:** a batch has many sales, each with its own buyer, quantity and price. Payments are recorded separately from sales, so each buyer can owe money. "Eaten at home" is its own way for a bird to leave the batch: not a sale and not a death.

## 4. Who records deaths and feed each day, and on whose phone?

> my fathers phone and yes he will record everyday. , in case he mises a day he should be able to backdate a record if you see what i mean

**Design rule:** every record keeps the date it happened and the date it was entered. Calculations use the first. Sync uses neither, because phone clocks can be wrong: it follows the server's own numbering (see [[FarmPulse - DD-003 Offline Sync|DD-003]]).

## 5. After giving medicine, how long do you wait before selling?

> after giving medicine it should be something that is configurable , some medicine take longer in the system some take shorter

**Design rule:** each medicine has its own configurable waiting period before sale.

## 6. What do you write down about each sow, and what do you wish you had written down?

> everything

**Design rule:** not settled yet. The list of sow records must be written out and checked with him.

## Open questions

- [ ] Is 5 deaths a day the limit for 1000 birds only, or also for 200 or 3000?
- [ ] Is the gap between 1500 and 4000 per bird due to size, or only to negotiation?
- [ ] Do some buyers never pay, and what does he do then?
- [ ] Once healed birds return to the batch, can he still tell which ones were treated?
- [ ] What exactly does "everything" cover for a sow: heat, mating, farrowing, piglets born and weaned, weight, feed, treatments?
- [ ] How many kilograms is a usual bag of feed?
- [ ] How many dead birds in a single day would worry him, even if it happens once?

## Change log

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2027-01-01 | First answers from Aniki's father |
