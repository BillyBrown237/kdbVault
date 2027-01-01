---
type: prfaq
project: "[[FarmPulse]]"
status: draft
version: 0.2
owner: Aniki
created: 2027-01-01
updated: 2027-01-01
tags: [farmpulse, prfaq]
---
# FarmPulse - PRFAQ

| | |
| --- | --- |
| **Status** | Draft |
| **Owner** | Aniki |
| **Purpose** | Decide whether this is worth building, and for whom |
| **Read next** | [[FarmPulse - PRD]] |

> Written as if the first public version, for broilers, had launched. The two quotes are left empty, because nobody has said them yet. All figures are an example and not market prices. The place and the date are placeholders until decided.

## Press release

### Know how many birds you have, what you really earned and who still owes you

*Cameroon, launch date to be decided.* FarmPulse is a phone app that follows a batch of chickens from the day the chicks arrive to the day the last bird leaves. It works without internet, in French and in English. At any moment, the farmer sees how many birds should be there, what the batch has cost, and how much money buyers still owe.

Raising a batch means remembering a lot. Some birds fall sick and are separated, some die, some are eaten at home, and the rest are sold in parts, each time at a negotiated price. Some buyers pay only after they have resold the birds. When the batch is finished, it is hard to say what it really earned. When birds die every day, it is easy to notice too late.

With FarmPulse, the farmer records what happened in a few taps, and the app does the counting. It reminds the farmer of each vaccine, warns when deaths keep coming, and says from which date the birds can be sold after a medicine.

*(Aniki's own sentence about why they built FarmPulse goes here.)*

Here is an example. A farmer buys 1,000 chicks. With feed, medicine and other expenses, the batch costs 1,853,000 FCFA. 30 birds die and 10 are eaten at home. A first buyer takes 400 birds and pays. A second takes 150 and still owes 220,000 FCFA. The app shows that 410 birds are left, and that selling them at 1,057 FCFA each or more covers the costs so far. They go at 2,300 FCFA each. The profit is 510,000 FCFA, and the app keeps showing that 220,000 FCFA is still to be collected.

*(A sentence from a pilot farmer goes here, in the farmer's words and with their permission.)*

To start, the farmer installs the app on an Android phone, enters a phone number, types the code received by SMS and records the first batch.

## Customer FAQ

**Do I need internet?**
Only to sign in, and from time to time to send your records to the server. You can record and read everything without it, for as long as you need.

**What if I forget to record a day?**
You enter it later with its real date, and the count and the costs are corrected. The app asks whether there were no deaths or whether you did not record, so an empty day is never counted as zero deaths.

**What if I lose my phone?**
You sign in on another phone and get back everything that had been sent to the server. Records that had not been sent yet are lost with the phone, so the app always shows what is still waiting.

**I separate sick birds and put them back when they heal. Does that work?**
Yes. They stay in the same batch, marked as isolated, and their medicine is a cost of that batch.

**I sell to several people at different prices. Does that work?**
Yes. Each sale has its own buyer, quantity and price. You record the payments when they arrive, and you see who owes you what.

**And the birds we eat at home?**
You record them as home use. They are neither sold nor dead.

**How will I know that something is killing my birds?**
The app warns you when deaths reach a limit several days in a row. We propose 5 deaths a day for 2 days, for 1,000 birds. You can change both numbers.

**When can I sell after giving a medicine?**
Each medicine has its own waiting period, taken from its label or from a vet, and you can change it. The app shows the date from which the batch can be sold and warns you if you sell before. The choice stays yours.

**Does it replace my vet?**
No. It reminds, counts and warns. It does not say which disease it is or which medicine to give.

**Who can see my figures?**
In the first version, only you. Later you can invite workers, who never see money, and share chosen records with a vet, a cooperative or a lender, until you stop. If you ask us for help, we open your records only with your agreement.

**I also raise pigs. Is it for me?**
Yes, from the second version: fattening pigs in batches, and sows and boars one by one. Layers, fish, crops and other activities follow. The order is in the [[FarmPulse - Roadmap]].

**I have a basic phone, or I do not read well. Can I use it?**
Not with the first version, except with the help of someone you trust. Recording from a basic phone and by an agent, audio instructions and local languages all have their place in the roadmap.

**Which phone do I need?**
The aim is any phone with Android 8 or later and 1 GB of memory. We still have to prove it on real phones. The iPhone version comes after Android.

**How much does it cost?**
It is free for the farmers who test it. Later there will be a free plan, and paid plans for farms that need more. The prices are not decided. Your records stay readable and can be exported, even if you stop paying.

## Internal FAQ

**Who exactly is the customer?**
First, a farmer in Cameroon who raises broilers, sells to several buyers and has an Android phone: Aniki's father, then his farmer friends. They are persona P1 in the [[FarmPulse - PRD#3. Users|PRD]]. Pig breeders come next, then farms with workers, cooperatives and large farms. We know one farmer's answers so far ([[FarmPulse - Farmer Research]]). That is enough to start, not enough to speak for a market.

**Why will they switch from what they use today?**
We do not know yet what each tester uses today; asking is part of the pilot. We expect memory and a notebook, which are free and always at hand. FarmPulse must therefore give something they cannot: a count that is always right, the profit beside the unpaid money, and a warning in time. If the daily record takes more than about two minutes, we think they will stop.

**Why isn't anyone already doing this?**
Others are. We read their store listings on 2027-01-01 and have not tested the apps:

- [My Poultry Manager](https://apps.apple.com/us/app/-/id6636470810) announces batches, feed conversion, profit and offline use.
- [Kukufarm](https://apps.apple.com/us/app/kukufarm/id6478126331) and [PouleTech](https://apps.apple.com/be/app/pouletech/id6497327117), which is for broilers, are also available.

So "an app for broiler batches" is not new. What we believe can make a difference, still to be compared with the real apps:
1. Rules taken from how a farmer here really works: isolation, sales in parts and on credit, home use, a day recorded late.
2. One product for every activity of the farm, so that a farmer with chickens, pigs and a field does not need three apps.
3. French first, then local languages, basic phones and agents.
4. Testers who tell Aniki directly what is wrong.

**What does it cost to build and run, and who pays?**
- **To build:** mostly Aniki's time, with AI as a helper. The size is estimated in the [[FarmPulse - Roadmap#2. Sizing and calendar|Roadmap]].
- **To run:** hosting, SMS codes, and later USSD and WhatsApp messages. The amounts are not known. The hosting choice is open ([[FP-ADR-023 - Hosting for the pilot|ADR-023]]), and the [[FarmPulse - Capacity Plan]] says what drives the cost.
- **Who pays now:** Aniki. The pilot is free for farmers.
- **Who pays later:** farms, through a plan, from M3. The July 2026 architecture defined a free plan and the Small, Medium, Large and Enterprise tiers, paid with Mobile Money or vouchers. **No price is set, and no farmer has been asked whether they would pay.** A small farm can probably pay little, so the running cost of each farm must stay low and visible (NFR-023). Whether cooperatives would pay for their members is a question for M4.

**What could kill this project?** The full list is in the [[FarmPulse - Risk Register]]. The worst risks are:
- Farmers stop recording after a few days, so the figures are worth nothing.
- A wrong count or a lost record destroys trust once and for all.
- The full scope wears out a single developer before the first version reaches a farmer.
- Nobody pays, and the running costs remain.
- The legal duties on personal data are discovered too late.

**What are we explicitly not doing?**
We do not hold or move money between other people without a licensed partner. We do not diagnose animals. We are not an accounting product. We do not sell farmers' data: selling even anonymous trends is an old idea that nobody has approved. The full list is in the [[FarmPulse - PRD#Non-goals|PRD]].

**What has to be true for this to work?**

| Riskiest assumption | How it will be tested |
| --- | --- |
| A farmer records every day for a whole batch | One full batch with Aniki's father and his friends, counting the missed days ([[FP-169]]) |
| The app's count and profit match the farmer's own | Comparison at the end of that batch ([[FP-169]]) |
| The rules of one farmer suit others | Rules shown and discussed before the pilot, then with each tester ([[FP-166]]) |
| No record is lost after days offline | Simulated phones ([[FP-130]]), then the pilot |
| The app is fast and small on cheap phones | Measurements on low-end phones ([[FP-167]]) |
| One engine fits very different activities | Broiler, pig and fish packs described early ([[FP-114]]) |
| Some farmers would pay | Ask each tester at the end of their batch what they would pay and for what, before the plans of M3 are decided |

## Change log

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2027-01-01 | First draft |
| 0.2 | 2027-01-01 | First full draft, combining the 2026 documents and the decisions of 2027-01-01 |
