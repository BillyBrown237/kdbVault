---
type: capability-map
project: "[[FarmPulse]]"
status: draft
version: 0.3
owner: Aniki
created: 2027-01-01
updated: 2027-01-01
tags: [farmpulse, capability-map]
---
# FarmPulse - Capability Map

| | |
| --- | --- |
| **Status** | Draft |
| **Owner** | Aniki |
| **Purpose** | Every capability the project may offer, by milestone; not a commitment to dates |
| **Detailed requirements** | [[FarmPulse - PRD]] |

Aniki decided that nothing is dropped ([[FP-ADR-001 - Full scope delivered in ordered milestones|ADR-001]]). This map proves it: every capability found in the 2026 documents is here, with its source. Each one has a milestone and a requirement, was replaced by a decision (section 24), or waits for a decision (last section). It says where things are, not how they work.

| Milestone | Meaning | Capabilities |
| --- | --- | --- |
| **M0** | Foundations: sign-in, engine, packs, offline, sync | 49 |
| **M1** | Broilers, pilot with Aniki's father | 74 |
| **M2** | Pigs | 12 |
| **M3** | Farm team and business | 43 |
| **M4** | Cooperatives and channels | 15 |
| **M5** | Other farm activities | 19 |
| **M6** | Large farms and partners | 21 |
| **M7** | Insight, voice and new countries | 13 |
| **Replaced** | An old way of doing it, changed by a decision (section 24) | 13 |
| **Undecided** | Ideas nobody has decided yet (last section) | 24 |

A capability that starts in one milestone and grows in another is counted once, in the first.

**Source codes.** *PRD*, *TSD* and *DUX* are the February 2026 product, technical and design documents (the enhanced design document continues the numbering of the first, from section 11). *Scope* is the February comparison of V1 and V2. *Guide* is the February execution guide. *July* is the July 2026 architecture. *Research* is the [[FarmPulse - Farmer Research]]. A code such as F3.5 is the number of a feature in the February PRD. *Rule of 2027-01-01* means a rule written while these documents were combined; the [[FarmPulse - Decision Log]] says which ones Aniki has accepted.

## 1. Accounts, farms and access

| Capability | Milestone | Requirement | Source and notes |
| --- | --- | --- | --- |
| Sign up and sign in with a phone number and SMS code | M0 | FR-001 | PRD F1.1 · TSD §5.4 · July §16 |
| Choose French or English at the start and change it later | M0 | FR-002 | PRD F1.5, F9.1 · DUX §2.2 |
| Keep working when the session has expired | M0 | FR-003 | July §16. February ended the session after 30 days (PRD NFR18) |
| Several farms with name, place, type and size | M0 | FR-004 | PRD F1.2 |
| Farm switcher showing the running batches, and a view limited to the open farm | M0 | FR-004 | PRD F1.6, F1.7 |
| Edit or remove a farm | M0 | FR-004 | Guide §9.1 · TSD §5.2 |
| Edit my name and profile | M0 | FR-001 | PRD F1.5 · DUX §10.2 |
| Invite a person by phone number, with an SMS link | M3 | FR-005 | PRD F1.3 |
| Give a role on chosen farms, and remove a person | M3 | FR-005 | PRD F1.4 · Guide §9.1. February also limited a worker to chosen batches: to settle in DD-007 |
| Roles: manager, vet, accountant, cooperative manager and others | M3 | FR-005 | Scope §7.2 · July §2.4 |
| Extra rights that the owner adds to a manager | M3 | FR-120 | Aniki, 2027-01-01 |
| Money hidden from workers, field by field | M3 | FR-006 | PRD §4.4 · TSD §10.1 |
| Simple screens for a worker | M3 | FR-005, FR-006 | PRD F3.7, F4.4 · DUX §2.2 |
| Several people on one phone, each with a profile and a PIN | M3 | FR-007 | July §15 |
| Agent who records for a farmer, both named, with SMS confirmation | M3 | FR-008 | July §2.4, §15, §21 |
| Export all my data, delete my account | M0 | FR-009 | PRD §8.2 · Scope §10.3 · July §16 |
| List my devices, remove one, force a sign-out | M0 | FR-010 | PRD NFR18 · July §16 |
| Users, devices and sessions | M0 | FR-001, FR-010 | July §5.2 Identity |
| Organization created silently for a small farmer, with members, roles and invitations | M0, M3 | FR-004, FR-005 | July §6, §5.2 Orgs |

## 2. Production engine, packs and settings

| Capability | Milestone | Requirement | Source and notes |
| --- | --- | --- | --- |
| One engine for every activity: unit, cycle, activity, health event, harvest | M0 | FR-011 | July §7.1, §5.2 Production |
| Activity packs with their own fields, activities, indicators and task templates | M0 | FR-011 | July §7.2 |
| Country pack for Cameroon: language, currency, zones, seasons, payments, documents | M0 | FR-012 | July §9.1, §5.2 Config |
| Local units converted to kg, such as sac, cuvette and régime | M0 | FR-012 | July §9.1, §14 · Scope §8.2 |
| Number, date and currency formats | M0 | FR-012 | PRD F9.5, F9.6 · Scope §8.1 · July §14. DD/MM/YYYY in both languages |
| Settings in layers, closest to the farm wins | M0 | FR-013 | July §9.2 |
| Own activities, own fields | M0 | FR-014 | July §11 |
| Notes on every record | M1 | FR-023, FR-034, FR-043 | PRD F3.1, F5.1, F6.1 · DUX §10.2 · July §11 |
| Versioned packs, kept on the phone and updated in small parts | M0 | FR-015 | July §9.2, §10.3 |

## 3. Offline work and sync

| Capability | Milestone | Requirement | Source and notes |
| --- | --- | --- | --- |
| All daily work without internet | M0 | FR-059 | PRD NFR1, NFR4 · Scope §4.1 · July P1 |
| Encrypted database on the phone | M0 | FR-059 | PRD NFR14 · TSD §10.2 · July §10.1 |
| Automatic sync in the background, queue kept after a restart, retries | M0 | FR-060 | PRD NFR2, NFR6 · Scope §4.1 · July §10.2, §5.2 Sync |
| Visible state of each record: saved or synced | M0 | FR-060 | PRD NFR5 · DUX §6.2 · Scope §5.1 |
| Start a sync by hand, see past syncs | M0 | FR-060 | Guide §10.2 |
| Same farm on several phones | M0 | FR-060 | Scope §4.2 |
| Send only what changed, compressed | M0 | FR-060 | PRD NFR7 · Scope §4.2 · July §10.3 |
| Deaths recorded by two people offline are added together | M0 | FR-060 | Scope §4.3 · TSD §8.3 · July §10.2 |
| Conflicts shown, with both versions and a choice | M0 | FR-061 | PRD NFR3 · Scope §4.2 · DUX §6.3 · July §10.2 |
| Unfinished entry kept as a draft | M0 | FR-059 | PRD §9.2 · DUX §8.3 |
| Farm restored on a new phone | M0 | FR-063 | July §10, and journey J6 |
| Photos sent separately, on Wi-Fi first, resumed after a cut | M1 | FR-062 | PRD F5.6 · July §10.3 |

## 4. Broiler batches

| Capability | Milestone | Requirement | Source and notes |
| --- | --- | --- | --- |
| Start a batch with date, number, cost and source, and a proposed name | M1 | FR-016 | PRD F2.1, F2.2 |
| Change the details of a batch, with history | M1 | FR-023 | PRD F2.5 |
| List of running batches with age, live count, deaths and cost | M1 | FR-049 | PRD F2.3, F8.1 |
| Batch page with overview, deaths, feed, expenses, treatments and sales | M1 | FR-017, FR-044 | PRD F2.4 |
| Live count calculated from movements, with recount | M1 | FR-017 | July §10.2 · rule of 2027-01-01 |
| Sick birds separated, then put back or dead | M1 | FR-018 | Research Q1 · July §7.1 (quarantine). February used a split (PRD F2.6) |
| Record deaths with cause and note | M1 | FR-019 | PRD F3.1, F3.2 |
| Quick entry of deaths with large + and - buttons | M1 | FR-019 | PRD F3.7 · DUX §3.1 |
| Death rate for the day and since arrival | M1 | FR-019, FR-025 | PRD F3.3 |
| Graph of deaths over time | M1 | FR-048 | PRD F3.4 |
| Split, for housing or management | M1 | FR-020 | PRD F2.6 · Scope §3.1 |
| Merge batches of the same kind | M1 | FR-020 | PRD F2.7 · Scope §3.1 |
| Costs that follow the animals | M1 | FR-020 | Scope §3.2 |
| Record an earlier day, with two dates | M1 | FR-021 | Research Q4 |
| Missed day told apart from a day without deaths | M1 | FR-022 | Rule of 2027-01-01 |
| Undo, correct, keep the history | M1 | FR-023 | PRD NFR17 · DUX §5.4, §8.3 |
| Weigh a sample, average weight, average daily gain | M1 | FR-024 | Scope §1.1 · PRD §9.1 |
| Close a batch with a summary | M1 | FR-025 | PRD F2.8 · DUX §2.2 |
| Reopen a closed batch, logged | M1 | FR-025 | Scope §3.1 |
| History of closed batches, with filters | M1 | FR-026, FR-048 | PRD F2.9 |
| Compare batches, including by breed | M1 | FR-026 | Scope §1.1 · Guide p.20 · DUX §10.2 |
| Batch templates, expected sale date, target budget | M3 | FR-068 | Scope §3.1 |

## 5. Feed

| Capability | Milestone | Requirement | Source and notes |
| --- | --- | --- | --- |
| Record a purchase by type, with supplier | M1 | FR-027 | PRD F4.1 |
| Bag size as a setting, and quick amounts in bags | M1 | FR-027, FR-028 | PRD F4.4. February fixed it at 25 kg |
| Feed given to a batch or an animal | M1 | FR-028 | PRD F4.3 |
| Feed left by type | M1 | FR-029 | PRD F4.2 |
| Days left, low-feed warning, suggestion to buy again | M1 | FR-029 | PRD F4.7, F10.3 · Scope §5.3 · Guide p.16 |
| Feed cost per animal, and its share of the total cost | M1 | FR-030 | PRD F4.5 · Scope §6.2 |
| Feed conversion | M1 | FR-030 | PRD F4.8, F7.6 |
| Graph of feed eaten, compared with what is expected | M1 | FR-048 | PRD F4.6. The expected curve needs a source |

## 6. Health and reminders

| Capability | Milestone | Requirement | Source and notes |
| --- | --- | --- | --- |
| Treatment plan by date or by age, once, daily or every few days | M1 | FR-032 | PRD F6.1 |
| Ready-made plans for common vaccines such as Gumboro and Newcastle | M1 | FR-032 | PRD F6.2 · Scope §1.1. A vet must check them |
| Own plans | M1 | FR-032 | Scope §1.1 |
| Calendar view of treatments | M1 | FR-032 | DUX §10.2. Priority low in February |
| Reminder the day before and the same morning | M1 | FR-033 | PRD F6.5, F10.1 · Scope §5.1 |
| Overdue treatment shown again | M1 | FR-033 | PRD F6.7, F10.5 |
| Notice when a treatment course is finished | M1 | FR-033 | PRD F6.6 |
| Record a treatment given, with dose and real date | M1 | FR-034 | PRD F6.3 |
| History of treatments | M1 | FR-034 | PRD F6.4 |
| Waiting period set per medicine | M1 | FR-035 | Research Q5 · July §7.2 |
| Safe-to-sell date and warning before a sale | M1 | FR-035 | Rule of 2027-01-01 |
| Alert when deaths keep coming | M1 | FR-036 | PRD F3.5, F3.6, F10.2 · Research Q2 |
| Medicine list with the source of each value | M1 | FR-037 | Rule of 2027-01-01 |
| Stock of medicines | M3 | FR-031 | PRD F6.8 |
| Vet reads and adds to health records: visits and prescriptions | M3 | FR-038 | Scope §7.2, §9.3 |

## 7. Expenses, sales, payments and profit

| Capability | Milestone | Requirement | Source and notes |
| --- | --- | --- | --- |
| Expense by category, for a batch, an animal or the farm | M1 | FR-043 | PRD F5.1, F5.2, F5.3, F5.4 |
| Photo of the receipt | M1 | FR-043, FR-062 | PRD F5.6 |
| Monthly expenses that repeat | M1 | FR-043 | PRD F5.7 |
| Farm costs shared between batches | M1 | FR-046 | PRD F5.4 · rule of 2027-01-01 |
| Sales in parts, with buyer, price and weight | M1 | FR-039 | PRD F7.1, F7.2 · Research Q3 |
| Buyers, and who owes money | M1 | FR-040 | Research Q3 |
| Payments in parts, due date, write-off | M1 | FR-041 | Research Q3 · July §8.2 |
| Animals eaten at home, given away or lost | M1 | FR-042 | Research Q3 · July §7.1 |
| Profit and margin of a batch, with cash received and money owed | M1 | FR-044 | PRD F7.3, F7.5 · July §5.2 Finance |
| Cost per animal, and cost per kg when weights exist | M1 | FR-048 | PRD F7.4 · Scope §6.2 · July §8.2 |
| Lowest price that covers the costs | M1 | FR-045 | PRD §9.1 · Scope §6.2 |
| Receipt to share | M1 | FR-047 | PRD F7.8 · July §5.2 Documents |
| Export in CSV and PDF | M1 | FR-047 | PRD F5.5 · Scope §10.3 |
| Money records never overwritten, corrections as new records | M1 | FR-023, FR-041 | July §8.2, P8 |
| Return on investment, contribution margin | M7 | FR-106 | Scope §6.2 |

## 8. Home screen, alerts, reports and help

| Capability | Milestone | Requirement | Source and notes |
| --- | --- | --- | --- |
| Today's work, running batches and alerts on the first screen | M1 | FR-049 | PRD F8.1, F8.2, F8.3, F8.4 |
| Quick buttons for deaths, feed and expense | M1 | FR-049 | PRD F8.5 |
| Alert centre with history and choice of alerts | M1 | FR-050 | PRD F10.7, F10.8 · July §5.2 Notifications |
| Alert when a batch reaches the usual sale age | M1 | FR-050 | Scope §5.1 · TSD §9.4 |
| Weekly summary of each batch | M1 | FR-050 | PRD F10.4 |
| Messages in the language of the user | M1 | FR-002, FR-050 | PRD F9.3 |
| This month's expenses compared with last month | M1 | FR-048 | PRD F8.6 |
| Simple weather, kept for offline reading | M1 | FR-051 | PRD F8.7 |
| Sales and profit reports by farm, date and kind of animal, with graphs | M1 | FR-048 | PRD F7.7 · TSD §5.2 · Guide p.20 |
| Search and filters | M1 | FR-048 | DUX §10.2 |
| Guide of a few screens, help with pictures, sample data for training | M1 | FR-114 | PRD NFR24 · DUX §9.3 · July §15 |
| User guide, FAQ and short videos | M1 | FR-114 | Guide p.24 |

## 9. Pigs

| Capability | Milestone | Requirement | Source and notes |
| --- | --- | --- | --- |
| Fattening pigs in a batch, with start weight and source | M2 | FR-052 | PRD F2.1 · Scope §2.1 |
| Single record of a sow or boar: tag, breed, birth, cost | M2 | FR-053 | PRD F2.10, F2.12 · Scope §2.2 |
| Printed code that can be scanned | M2 | FR-053 | PRD F2.11 |
| Sold, dead or culled, with the result of that animal | M2 | FR-044, FR-053 | PRD F2.15 |
| Move an animal from a batch to its own record, and back | M2 | FR-056 | PRD F2.13, F2.14 · Scope §3.2 |
| Heat, mating, expected farrowing date | M2 | FR-054 | Scope §2.2 |
| Boar use and semen collection, results by boar | M2 | FR-054, FR-058 | Scope §2.3. To confirm with the farmer in FP-176 |
| Farrowing, litter, weaning, parity | M2 | FR-055 | Scope §2.2 |
| Birth weight of each piglet, fostering | M2 | FR-055 | Scope §2.2 |
| Compare sows by parity, litters per year, piglets weaned, days from weaning to heat | M2 | FR-057 | Scope §2.2 |
| Parents and offspring, full family tree | M2 | FR-058 | PRD F2.16 · Scope §2.2 |
| Trace a fattening batch back to its parents | M2 | FR-056, FR-058 | Scope §2.1 |

## 10. Farm team and work

| Capability | Milestone | Requirement | Source and notes |
| --- | --- | --- | --- |
| Tasks with a person, a date and a checklist | M3 | FR-064 | July §5.2 Tasks · DUX §10.2 |
| Work done by permanent, seasonal and contract workers, piece rates, pay | M3 | FR-065 | July §5.2 Labor, §11 |
| Pay, then machine hours, counted in the cost of a batch or cycle | M3, M6 | FR-065, FR-092 | July §8.2 |
| Accidents and training | M3 | FR-066 | July §5.2 Labor |
| Daily summary of what the workers did | M3 | FR-067 | PRD F10.6 · Scope §5.3 |
| Web view for farm owners, managers and accountants | M3 | FR-115 | TSD §3.1 · July §4, §19 |
| A family member's own activity, with their own private money | M3 | FR-117 | July §15 |

## 11. Supplies, planning and land

| Capability | Milestone | Requirement | Source and notes |
| --- | --- | --- | --- |
| Stock of supplies with batch, expiry and store | M3 | FR-031 | July §5.2 Inventory |
| Register of restricted products | M3 | FR-031 | July §5.2 Inventory, §11 |
| Season plan, budget and simple comparison of scenarios | M3 | FR-068 | July §5.2 Planning |
| Crop rotation in the plan | M5 | FR-068, FR-073 | July §5.2 Planning. FR-068 opens in M3; rotation needs the crops of M5 |
| Sites, plots drawn on a map or given as a point and an area | M3 | FR-069 | July §5.2 Land, §8.1 · Guide §9.1 |
| How the land is held, leases, soil tests | M3 | FR-069 | July §5.2 Land, §8.1 |
| Balance of each cash box and Mobile Money account | M3 | FR-116 | July §5.2 Finance |

## 12. Running the platform

| Capability | Milestone | Requirement | Source and notes |
| --- | --- | --- | --- |
| List users and farms, search, disable or enable, act on several at once | M3 | FR-078 | PRD F8.8, §4.4 · Guide §10.3 |
| Tables that can be filtered, sorted and exported, usable with the keyboard | M3 | FR-078 | DUX §12.2 · July §15 |
| Searchable audit log, with export | M3 | FR-079 | PRD F8.10, NFR16 · Guide §10.3 |
| Support opens a farm read-only, with the owner's consent | M3 | FR-079 | PRD §4.4 (impersonation) |
| Owner sees who opened the farm's records | M3 | FR-079 | Scope §10.3 |
| Recover deleted records, final erasure | M3 | FR-078, FR-079 | PRD §4.4, NFR17 · Scope §10.3 |
| Platform figures: users, farms, batches, growth | M3 | FR-080 | PRD F8.9 · Guide §10.3 |
| State of the system and length of the sync queue | M3 | FR-080 | PRD F8.11 · Scope §4.2 |
| Anonymous trends by region, anonymized export, also on a schedule | M3 | FR-080 | PRD F8.12, F8.13 · Guide §10.3 |
| Usage figures of the app, sent with the sync | M3 | FR-080 | Scope §10.1 · July §17 |
| Message templates, default schedules, lists of categories | M3 | FR-081 | PRD F8.14 · Guide §10.3 |
| Channel of each kind of message: app, SMS, WhatsApp, email | M3 | FR-121 | Aniki, 2027-01-01 |
| Edit packs in the console | M3 | FR-081 | July §9.2 |

## 13. Plans and subscription

| Capability | Milestone | Requirement | Source and notes |
| --- | --- | --- | --- |
| Free plan, then Small, Medium, Large and Enterprise, with limits and support level | M3 | FR-082 | July §2.3, §5.2 Entitlements, §15 |
| Safety content never locked | M3 | FR-082 | July §15 |
| Subscription with MTN Mobile Money or Orange Money | M3 | FR-083 | July §12 |
| Trial, active, grace and suspended states | M3 | FR-082, FR-083 | July §12 |
| Vouchers sold by agents for cash | M3 | FR-083 | July §12, §15 |

## 14. Cooperatives and data sharing

| Capability | Milestone | Requirement | Source and notes |
| --- | --- | --- | --- |
| Groups, members and member accounts | M4 | FR-084 | July §5.2 Cooperative · Scope §7.2 |
| Agents and their farmers, with reports for the cooperative | M4 | FR-008, FR-084 | July §5.2 Cooperative, §21 |
| Group purchases, collective sales, payouts to members | M4 | FR-085 | July §5.2 Cooperative, §12 |
| Grants: what is shared, with whom, at what level, until stopped | M4 | FR-088 | July §6 · Scope §10.3 |
| Money kept private inside a cooperative by default | M4 | FR-088 | July §15 |
| Figures for support programmes, such as the share of women and young people | M4 | FR-119 | July §15 |

## 15. Basic phones, market and advice

| Capability | Milestone | Requirement | Source and notes |
| --- | --- | --- | --- |
| USSD: record a harvest, sale or feeding, check an account | M4 | FR-086 | July §10.4 |
| SMS alerts, also as a second way when notifications are off | M4 | FR-050, FR-086 | Scope §5.3 · TSD §14 |
| Receipts and statements by SMS code, printed by the cooperative | M4 | FR-047, FR-086 | July §15. To settle in DD-009 |
| WhatsApp | M4 | FR-087 | July §4, §5.2 Notifications |
| Offers, orders, buying and selling | M4 | FR-089 | PRD §3.3, §11 · July §5.2 Marketplace |
| Market prices, and an alert on a price | M4 | FR-050, FR-090 | Scope §5.3 · July §13 |
| Advice from extension services | M4 | FR-091 | July §5.2 Advisory |
| Questions to an expert, with answers | M4 | FR-118 | July §5.2 Advisory |
| Weather, heat and outbreak warnings | M4 | FR-091 | Scope §5.3 · July §5.2 Advisory, §15 |

## 16. Other animals

| Capability | Milestone | Requirement | Source and notes |
| --- | --- | --- | --- |
| Layers: daily eggs, weight and grade of eggs, laying rate, peak | M5 | FR-070 | PRD §3.3 · Scope §1.2, §6.3 |
| Layers: moulting, feed per dozen eggs, income by grade | M5 | FR-070 | Scope §1.2, §6.3 |
| Layers: best hens followed one by one | M5 | FR-070 | Scope §1.2 |
| Hatcheries | M5 | FR-070 | July §2.2 |
| Local chicken | M5 | FR-070 | July §2.2. Which pack covers it is to settle in DD-002 |
| Cattle, sheep, goats | M5 | FR-071 | July §2.2 |
| Fish in ponds, cages and tanks, fish hatcheries | M5 | FR-072 | July §2.2, §7.2 |
| Water quality, sample weights, survival, partial harvest | M5 | FR-072 | July §7.2 |
| Bees: hives, inspections, honey and wax | M5 | FR-075 | July §2.2 |
| Mushrooms, snails, grasscutters, silkworms | M5 | FR-075 | July §2.2 |

## 17. Crops, trees and processing

| Capability | Milestone | Requirement | Source and notes |
| --- | --- | --- | --- |
| Maize, cassava, sorghum, groundnut, rice, cotton | M5 | FR-073 | July §2.2 |
| Vegetables, greenhouses, nurseries | M5 | FR-073 | July §2.2 |
| Pest and disease treatment of crops, with waiting period | M5 | FR-073 | July §7.1 |
| Cocoa, coffee, oil palm, rubber, plantain, fruit trees | M5 | FR-074 | July §2.2 |
| Woodlots, shade trees, forest products such as njansang and bush mango | M5 | FR-074 | July §2.2 |
| Processing: cocoa drying, palm oil, gari, dairy, feed, honey | M5 | FR-076 | July §2.2, §5.2 Processing |
| Recipes, yield, losses, link from input to product | M5 | FR-076 | July §5.2 Processing, §7.3 |
| Profit by cycle, unit, activity and farm | M5 | FR-077 | July §7.3 |

## 18. Large-farm operations

| Capability | Milestone | Requirement | Source and notes |
| --- | --- | --- | --- |
| Several sites, own roles, rights limited to a site | M6 | FR-105 | July §2.3, §8.3 |
| Machines, tools, buildings, maintenance, fuel | M6 | FR-092 | July §5.2 Equipment |
| Water sources, irrigation schedules, water used | M6 | FR-093 | July §5.2 Water |
| Stores, silos, cold rooms, conditions, losses | M6 | FR-094 | July §5.2 Storage |
| Grades, inspections, laboratory results, moisture | M6 | FR-094 | July §5.2 Quality |
| Shipments, carriers, delivery notes, cold chain | M6 | FR-095 | July §5.2 Logistics |

## 19. Traceability, contracts and partners

| Capability | Milestone | Requirement | Source and notes |
| --- | --- | --- | --- |
| Lots followed from the unit to the shipment | M6 | FR-097 | July §5.2 Traceability |
| Export documents for cocoa and coffee, plant health certificate | M6 | FR-097 | July §9.1, §16 |
| Electronic signature, only if an export document needs it | M6 | FR-097 | July §13 |
| Certification: organic, Rainforest Alliance, Fairtrade, GlobalG.A.P. | M6 | FR-098 | July §5.2 Certification · PRD §11 |
| Sales contracts, out-growers, deductions, invoices | M6 | FR-096 | July §5.2 Contracts, §5.2 Finance |
| Credit, insurance, repayment schedules, subsidies | M6 | FR-099 | July §5.2 Partnerships |
| Sustainable practices, use of inputs, reports for buyers and funders, carbon credits | M6 | FR-100 | July §5.2 Sustainability · Scope §10.2 |

## 20. Links with other systems

| Capability | Milestone | Requirement | Source and notes |
| --- | --- | --- | --- |
| Public API with keys and limits | M6 | FR-101 | July §18 · Scope §10.3 |
| Signed events sent to other systems | M6 | FR-101 | July §18 |
| Company sign-in and second factor | M6 | FR-102 | July §16 |
| Accounting exports, then connectors such as Sage, SAP or QuickBooks | M6 | FR-103 | July §13 · PRD §11 |
| Sensors: temperature, humidity, water, tanks | M6 | FR-104 | PRD §11 · July §13 |
| Heat detection by sensor | M6 | FR-104 | PRD §11. Depends on a device nobody has chosen |
| Satellite images of plots | M6 | FR-104 | July §13 |

## 21. Insight

| Capability | Milestone | Requirement | Source and notes |
| --- | --- | --- | --- |
| Indicators defined by each pack | M7 | FR-106 | July §7.2, §5.2 Analytics |
| Comparison with similar farms | M7 | FR-107 | Scope §6.2, §10.2 · July §5.2 Analytics |
| Forecast of feed, cash for the next 30 days and growth | M7 | FR-108 | Scope §2.1, §5.3, §6.2 |
| What-if on prices and costs | M7 | FR-108 | Scope §6.2 |
| Disease signals across farms | M7 | FR-109 | Scope §10.2 · PRD §11 |
| Government view and regular anonymized reports | M7 | FR-110 | PRD §4.3, §8.4 · Scope §7.2 |

## 22. Voice, languages and new countries

| Capability | Milestone | Requirement | Source and notes |
| --- | --- | --- | --- |
| Audio on the main actions, voice notifications | M7 | FR-112 | Scope §5.3, §8.2 · July §15 |
| Fulfulde, Bamileke, Ewondo, downloaded for offline use | M7 | FR-112 | Scope §8.2 |
| Record by voice | M7 | FR-113 | DUX §8.1 · PRD §14 |
| Second country without new code | M7 | FR-111 | July §20 |
| Right-to-left writing, when a country needs it | M7 | FR-111 | PRD F9.4 · Scope §8.2 · July §14. Not needed for French and English |
| Data kept in another region | M7 | FR-111 | July §16, §17 |

## 23. Qualities of the platform

| Capability | Milestone | Requirement | Source and notes |
| --- | --- | --- | --- |
| Fast start, fast lists, fast API | M1 | NFR-001, NFR-002, NFR-003 | PRD NFR8, NFR9, NFR10 · TSD §11 |
| Fast and small sync | M0 | NFR-004 | PRD NFR11 · TSD §11.1 |
| 10,000 records per farm | M1 | NFR-005 | PRD NFR12 |
| Availability, backup, restore, public status page | M0 | NFR-006, NFR-007 | PRD NFR25, NFR26 · July §17 |
| Crash reports, and few crashes | M1 | NFR-008 | PRD NFR27 · TSD §11.2 |
| App keeps working when an outside service is down | M0 | NFR-009 | PRD NFR28 · July P1 |
| Short-lived tokens, codes stored hashed, limits on tries | M0 | NFR-012 | PRD NFR13 · TSD §10.1 |
| Rights checked by the server, organizations kept apart | M0 | NFR-011 | PRD NFR15 · July §6 |
| Large touch targets, readable text, strong contrast | M0 | NFR-016 | PRD NFR19, NFR20, NFR21 · DUX §8.2 |
| Icons first, meaning never given by colour alone, screen reader, larger text | M0 | NFR-016 | DUX §8.1 · July §15. Details in DD-008 |
| Clear error messages, loading and empty states | M0 | NFR-016, NFR-017 | PRD NFR22, NFR23 · DUX §6.3, §9.2 |
| All texts translated, none fixed in the code | M0 | NFR-017 | PRD F9.2 |
| Android 8, 1 GB of memory, small install | M0 | NFR-018 | July §15 |
| Use on 2G | M0 | NFR-019 | July §10.1 |
| Consent, rights, register of processing, accepted terms | M0 | NFR-014 | PRD §8.2 · July §16 |
| Anonymization before any sharing of figures | M3 | FR-080 | PRD §8.3 · Scope §10.2 |
| Cost of each organization visible | M3 | NFR-023 | July P6 |
| 1,000 people at once | M6 | NFR-024 | TSD §11.1 |
| Low battery use | M1 | NFR-025 | TSD §11.2 |
| Layouts for small phones, tablets and computers | M0 | NFR-016 | DUX §7.1. Details in DD-008 |
| Encryption on the phone, on the server and on the way | M0 | NFR-010 | PRD NFR14 · TSD §10.2 · July §16 |
| Audit of money, access and deletion, kept 5 years | M3 | NFR-013 | PRD NFR16, §8.5 · July P8 |
| Account deletion with a grace period, then erasure | M0 | NFR-015 | PRD §8.2, §8.5 |
| Same results on the phone and on the server | M0 | NFR-020 | Rule of 2027-01-01 |
| New activity or country without application code | M0 | NFR-021 | July P2, §20 |
| Traces, metrics and logs without personal data | M0 | NFR-022 | TSD §2.1 · July §17 |
| Module boundaries checked by tests | M0 | NFR-026 | July P4, §5.1 |

## 24. Replaced by a decision

These ways of working appear in the old documents. The need stays covered, but by something else.

| Old capability | Replaced by | Source |
| --- | --- | --- |
| Reset a forgotten password | There is no password (FR-001) | Guide §9.1 |
| Separate sick birds by splitting the batch | Isolation group inside the batch ([[FP-ADR-009 - Isolation group instead of a split for sick animals\|ADR-009]]) | PRD F2.6 |
| A split batch starts at zero cost | The costs follow the animals ([[FP-ADR-012 - Costs follow the animals on split, merge and transfer\|ADR-012]]) | PRD module 2 · Scope §3.2 |
| Current quantity stored and edited | Live count from movements ([[FP-ADR-010 - Animal counts come from movements\|ADR-010]]) | PRD §10.1 |
| Mortality as (initial - current) / initial | Death rate from deaths only, so sold birds are never counted as dead | PRD §10.2 |
| Alert at 2 or 2.5 times the average | Limit on consecutive days ([[FP-ADR-013 - Death alert after consecutive days over a limit\|ADR-013]]) | PRD F3.5, §9.2 |
| Reminders sent by the server, and marked as sent by an administrator | Reminders scheduled on the phone ([[FP-ADR-014 - Reminders are scheduled on the phone\|ADR-014]]) | TSD §9 · PRD §4.4 |
| Last write wins on the whole record | Change log and movements ([[FP-ADR-007 - Sync by change log and movements, never totals\|ADR-007]]) | PRD NFR3 · Scope §4.1 |
| One role per user | One role per membership ([[FP-ADR-018 - Roles per organization, with money hidden from workers\|ADR-018]]) | PRD §10.1 |
| Administrator sees the profit of every farm | Only with the owner's consent, logged (FR-079) | PRD §4.4 |
| Closing needs a sale and no pending treatment | Closing is allowed when no live animal remains (FR-025) | PRD §9.2 · Scope §3.1 |
| Delete a record | Void it, and keep it in the history (FR-023) | PRD F5.1 · DUX §6.1 |
| Full double-entry accounting | Money records that are never overwritten, and exports to accounting software (FR-103) | PRD §11 · July §7.4, §8.2 |

## Sources
- February 2026: Product Requirements Document 1.0, Technical Specification 1.0, Design and UX Specification 1.0 and its enhanced version, V1 and V2 scope comparison, Execution and Tracking Guide 1.0. Written for Aniki's first version of FarmPulse.
- July 2026: Technical Architecture Document 2.0, written under the name FarmPlatform.
- 2027-01-01: [[FarmPulse - Farmer Research]] and Aniki's decisions of the same day.

The originals are in Aniki's own files, not in the vault. Technical choices of those documents, such as Redis, file storage or the tools for machine learning, are not capabilities: see [[FarmPulse - DD-001 System Architecture|DD-001]].

## Undecided ideas

None of these has a milestone. They stay visible until Aniki decides, and each has a question to answer first.

**Ideas that need a decision**

| Idea | Source | Open question (owner: Aniki) |
| --- | --- | --- |
| Sell anonymized trend data to suppliers | Scope §10.2 | Would farmers accept it, and may consent given for the service cover it? |
| Feed-supplier role that sees feed trends, investor role that sees returns | Scope §7.2 | Who asks for it, and what would a farmer gain? |
| Traceability on a blockchain | Scope §9.2 | Does any buyer ask for it, when FR-097 already traces a lot? |
| Elasticsearch for search | Scope §9.2 | Is PostgreSQL search too slow? Measure first |
| Separate data warehouse | Scope §9.2 | Do reports slow the main database? Measure first |
| GraphQL | TSD §2.1 · July §18 (deferred) | Does any client need what the REST API cannot give? |
| Tax summary with VAT and deductible expenses | Scope §6.2 | Which farmers declare taxes, and who checks the rules in each country? |
| Smart feeders and drinkers | PRD §11 | Does any pilot or large farm own one? |
| RFID tag readers | PRD §11 | Is a printed code (FR-053) not enough? |

**Found while writing this map, with no requirement yet**

| Idea | Source | Closest requirement | Open question (owner: Aniki) |
| --- | --- | --- | --- |
| Message to everyone on the farm | Scope §5.3 | FR-064 | Is a shared task enough? |
| Choose which farms or batches are kept on the phone | Scope §4.2 | FR-060 | Is it needed below 10,000 records? |
| Automatic advice to cull a sow or a hen | Scope §1.2, §2.2 | FR-057, FR-070 | Should the app advise, or only show the comparison? |
| Genetic health markers, disease resistance, feed use by family line | Scope §2.1, §2.2 | FR-058 | Does any breeder record this? |
| Forecast of market prices | PRD §11 | FR-090, FR-108 | Is there enough price history? |
| Find a vet nearby | PRD §11 | FR-038 | Is there a reliable list of vets? |
| Email as a second way to sign in | Guide §9.1 · July §16 | FR-001 | Is it needed before company sign-in (FR-102)? |
| Amounts converted to EUR or USD | Scope §6.2 | FR-012 | Who would read them? |
| Link with a bank | PRD §11 | FR-103 | February refused it for security and low demand. Keep refusing? |
| FarmPulse under a cooperative's own brand | PRD §11 | FR-084 | Would a cooperative pay for it? |
| Automatic reports to the government | PRD §11 | FR-110 | Does a public service accept such reports? |
| Dashboards that refresh by themselves | Scope §9.2 · Guide §10.3 | FR-080 | Is a manual refresh enough? |
| Identity numbers of cooperative members | July §16 | FR-084 | Does a cooperative really need them? If not, do not collect them |
| GPS position stored with each entry | July §7.1 | FR-011, FR-097 | Useful as proof for exports, but it follows people. Wanted? |
| Dark mode | Guide p.13 | NFR-016 | February called it optional. Wanted? |

## Change log

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2027-01-01 | First draft |
| 0.2 | 2027-01-01 | First full draft, combining the 2026 documents and the decisions of 2027-01-01 |
| 0.3 | 2027-01-01 | Aniki's answers on managers, pay, the death alert, birds given away and message channels |
