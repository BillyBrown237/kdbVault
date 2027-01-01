---
type: dpia
project: "[[FarmPulse]]"
status: draft
version: 0.2
owner: Aniki
created: 2027-01-01
updated: 2027-01-01
tags: [farmpulse, dpia]
---
# FarmPulse - Data Protection Impact Assessment

| | |
| --- | --- |
| **Status** | Draft; a lawyer must answer the questions of section 7 before real farmers' data is collected |
| **Owner** | Aniki (controller) |
| **Frameworks** | Cameroon: law n° 2024/017 of 23 December 2024 on the protection of personal data. GDPR as design baseline. Other countries to verify in M7 |
| **Upstream** | [[FarmPulse - PRD\|PRD]] (NFR-010 to NFR-015, FR-006, FR-008, FR-009, FR-079, FR-088) · [[FarmPulse - DD-007 Identity, Tenancy and Access\|DD-007]] |
| **Related** | [[FarmPulse - Threat Model\|Threat Model]] · [[FP-ADR-023 - Hosting for the pilot\|ADR-023]] |

> Engineering assessment, not legal advice.

## 1. Processing overview

A farmer records daily work, costs, sales and debts on a phone. The records are copied to a server, so that they survive the loss of the phone and can be shared with people the farmer chooses. Three things make this sensitive:

- It shows what a family earns and owns
- It names people who never signed up: buyers and what they owe, workers, suppliers
- Later milestones share data with cooperatives, lenders, buyers and government analysts

**Principle kept from February 2026:** the farmer owns the farm's data. They can take it away, delete it, and refuse any use beyond running their farm.

### What the law says

Read on 2027-01-01 in a copy of the law stamped by the Presidency, published by [Digital Business Africa](https://www.digitalbusiness.africa/wp-content/uploads/2024/12/1055fa3c2251b4c4248fd301f584daaf.pdf). It is a scan, read by text recognition: a lawyer must check every point on the official text.

| Point | Article | What it means for FarmPulse |
| --- | --- | --- |
| The law covers data of anyone living in or passing through Cameroon. Only purely personal or household use is excluded | 2, 3 | A farm sells, so the household exception probably does not help |
| **Consent first.** The only exceptions are a legal obligation, a task of public interest, and protecting health | 9, 50 | There is no general exception for a contract or a legitimate interest, unlike the GDPR. This matters most for buyers |
| A person under 18 needs the agreement of their parents or legal representative too | 9 | Young family workers |
| Processing needs a **prior authorisation** from the data protection authority | 19, 49 | Applies before the pilot |
| The authority is created and organised by a decree of the President | 53 | No such decree was found on 2027-01-01. A lawyer writing on 11 July 2025 said that the authority did not exist ([Village de la Justice](https://www.village-justice.com/articles/%EF%81%9Bcameroun%EF%81%9D-inexistence-autorite-protection-des-donnees-personnelles-les,53952.html)) |
| Sending data to another country needs a prior authorisation | 32 | Hosting, SMS, push messages, error reports |
| Sensitive data includes health, **bank transactions**, and **ethnic, linguistic or regional origin**. Processing origin is forbidden; sensitive data needs express consent | 5, 48, 66 | Accident records, Mobile Money payments, and the choice of a local language |
| What people must be told when their data is collected | 21 | Consent screen and privacy notice |
| A breach is reported **without delay** to the authority and to the person. No number of hours is given | 22 | [[FarmPulse - Incident Response\|Incident Response]] |
| A trace of who entered, changed, deleted **or read** the data; a yearly report to the authority; a register of processing | 27, 29 | Audit log (NFR-013). Section 3 is the start of the register |
| A contract with each processor; a public agreement between joint controllers | 30, 31 | Every supplier of section 4; perhaps cooperatives |
| An impact assessment before high-risk processing | 33 | This document. Its required form is left to another text |
| Connecting files together is lawful only for a legal obligation | 36 | May limit cooperatives, partners and the public API |
| Erasure **without delay** when the person expressly asks | 38 | NFR-015 waits 30 days: see question 7 |
| No marketing without prior consent; no decision made only by a machine without consent | 41, 44 | Offers, credit files |
| After a death, processing stops, with exceptions | 45 | What happens to the farm of a deceased owner |
| Organisations had 18 months to comply, so until 23 June 2026 | 73 | The law applies now |

The penalties are heavy for a one-person project. Examples: 5 to 50 million FCFA for processing without authorisation (Article 55), 10 to 50 million for an unauthorised transfer abroad (Article 60) with possible prison (Article 69), and prison of 3 to 10 years or a fine for profiling (Article 65).

### Who is responsible for what (proposed, to confirm by a lawyer)

| Data | Controller | Processor |
| --- | --- | --- |
| Accounts, sign-in, security, consents, platform figures | Aniki, for FarmPulse | The suppliers of section 4 |
| The farm's records: buyers, workers, suppliers | The farm's owner (the organization) | Aniki, for FarmPulse |
| Data received through a grant | The cooperative or partner, for its own use | Aniki, for FarmPulse |

Article 20 gives both roles the same obligations, so this split does not remove any duty from FarmPulse.

## 2. Data subjects

| Subject | Relationship |
| --- | --- |
| Farm owners | Users with an account |
| Family members and workers (M3) | Users, or only names in the farm's records. Some may be under 18 |
| **Buyers** | Customers of the farm. They never signed up and may not know that their name and debt are stored |
| Suppliers, vets | Named in purchases and treatments; vets may have an account from M3 |
| Farmers recorded by an agent (M3) | May have no phone and never see the app |
| Cooperative members (M4) | Their accounts and deliveries are visible to the cooperative |
| People in photos | Anyone who stands in the picture |
| Pilot testers | Aniki's father, his farmer friends, and farmers who do not know Aniki |

## 3. Data inventory

"Consent" in the basis column is a proposal. Retention values marked * come from the PRD and are not yet checked by a lawyer.

| Data | Subject | Purpose | Lawful basis | Retention | Stored where | Access |
| --- | --- | --- | --- | --- | --- | --- |
| Phone number, name, language | Members | Sign in, know who recorded | Consent | Life of the account, then NFR-015* | Phone, server | The member, owner, platform administrator |
| SMS code (hashed), sessions, device list | Members | Protect the account | Consent; security duty to confirm | Code 10 minutes; session 30 days; device until removed | Server | The member |
| Email address, optional and confirmed by the person (M3); choice of channel for messages | Members | Send the messages they ask for by email | Consent, for that channel only | Until removed by the person | Server, email supplier | The member, platform administrator |
| Farm name and place | Owner | Run the farm, local weather | Consent | Life of the account* | Phone, server | Members of the farm |
| Batches, deaths, feed, treatments | Owner (shows their activity) | Run the farm | Consent | Life of the account* | Phone, server | Members, by role |
| Prices, costs, sales, profit | Owner | Know the result of a batch | Consent | Life of the account* | Phone, server | Owner, and roles that may see money. Never a worker |
| **Buyer's name, optional phone number, purchases, debt, payments** | Buyer | Know who owes money | **Open: question 2** | Proposed: the buyer can be replaced by "Buyer" once the debt is settled; period to decide | Phone, server | Owner, and roles that may see money |
| Photos of receipts, animals, medicines | Owner; anyone in the picture | Proof, memory | Consent | With the record* | Phone, photo storage | Members, by role |
| Consents given and refused, with version and date | Members | Prove the agreement | Legal duty to confirm | To decide with the lawyer | Server | The member, platform administrator |
| Audit log: who changed or read what | Members, support agents | Security, disputes | Legal duty (Article 27), to confirm | 5 years* | Server | Owner for their farm; platform administrator |
| Technical measures: app version, sync delay, crash without content | Members | Keep the service working | Consent | To decide in [[FP-105]] | Server or monitoring supplier | Platform administrator |
| Work done and pay (M3) | Workers | Pay workers | Consent or legal duty: to confirm | To decide | Phone, server | Amounts: the owner, and a manager who was given the right. Days worked: also the worker. **The worker does not see the pay in the app**: question 18 |
| **Accidents (M3)**: health data | Workers | Safety | Express consent | To decide | Phone, server | Owner, managers and the injured person ([[FP-189]]). Never in grouped figures |
| Mobile Money number, amount, reference (M3) | Payer | Collect the subscription | Consent; question 6 | To decide with an accountant | Server, provider | Platform administrator; the owner for their own |
| Balances of cash boxes and Mobile Money accounts (M3), typed or calculated, never read from the operator | Owner | Notice missing money | Consent | Life of the account* | Phone, server | Owner, and roles that may see money. Never in a notification or a grant |
| Money of a **private activity** (M3) | A family member | Follow their own income | Their own consent, not the owner's | Until that person deletes it | Their phone, server | Only that person, and whoever they choose |
| Questions to an expert, photos, answers (M4) | Farmer; anyone in the photo; the expert | Get advice | Consent, for that question only | To decide; published advice holds no name, farm or place | Phone, server | Farmer, the expert who answers |
| **Optional answers for programmes (M4)**: gender, age group | Cooperative members | Report totals to a support programme | Separate consent, question 15 | Until withdrawn or the end of the programme | Server, apart from the member's file | Nobody reads one answer; the cooperative sees totals |
| Member accounts, deliveries, grants (M4) | Cooperative members | Run the cooperative | Consent, by grant | To decide | Server | Member; the cooperative within the grant |
| National identity number for a cooperative's member file (idea of July 2026) | Members | Identify members | Not justified yet | Not collected until a cooperative shows the need | Nowhere | Nobody |
| Plot borders, lots, custody history (M3 to M6) | Owner, growers | Map, trace a product | Consent | To decide; export files may need longer | Server | Members; partners within a grant |
| Voice recordings (M7) | Members | Record without typing | Consent | Proposed: erased once the record is confirmed | To design | Nobody else |

**Never collected:** the phone's contact list, the exact position of a person during the day, messages, advertising identifiers.

**Kept to a minimum in the sale screen (proposed for [[FP-154]]):** the buyer can be any name the farmer understands, even a nickname; the phone number is optional and never requested; no photo of a person, no identity document; the app reminds the farmer to tell the buyer that the debt is written in the app.

**Local languages (M7):** the law forbids processing linguistic or ethnic origin. Choosing Fulfulde, Bamileke or Ewondo can reveal it. Proposed for [[FP-249]]: this choice stays on the phone, is never sent to the server and never appears in statistics.

## 4. Recipients and processors

Nobody is chosen yet unless stated. Each supplier needs a contract (Article 30), and an authorisation if the data leaves Cameroon (Article 32).

| Party | Data | Purpose | Transfer notes |
| --- | --- | --- | --- |
| Hosting and backups ([[FP-ADR-023 - Hosting for the pilot\|ADR-023]]) | All server data | Run the platform | Abroad means a transfer. Hosting in Cameroon would avoid this one, not the others |
| SMS supplier | Phone number, code, later the text of alerts | Sign in, alerts | A foreign supplier is a transfer; a local one may not be |
| WhatsApp, a Meta service (M3, [[FP-260]]) | Phone number, code, text of messages without amounts | Messages to people who agreed | Outside Cameroon. Closed until question 19 is answered |
| Email supplier (M3, [[FP-260]]) | Email address, text of messages without amounts | Messages to people who agreed | Not chosen. A supplier abroad is a transfer: question 19 |
| Google Play | Testers' email addresses and accounts | Give the app to testers | Outside Cameroon |
| Firebase Cloud Messaging (Google) | Device identifier, a message without content | Alerts from the server | Outside Cameroon. Reminders and death alerts work on the phone, and sync uses it only as a hint, so **the pilot could run without it**: question 8 |
| Error monitoring | Technical identifiers only | Repair the app | Can be hosted with the platform to avoid another transfer |
| Weather service (M1) | A rounded position, sent by the server | Weather at the farm | No name, no exact position |
| Mobile Money provider (M3) | Number, amount, reference | Subscription | Only licensed partners: [[FP-ADR-022 - Licensed partners for money moved on behalf of others\|ADR-022]] |
| Mobile operators, WhatsApp (M4) | Number, short record | **Recording** from basic phones and WhatsApp | WhatsApp is outside Cameroon |
| Cooperatives, vets, lenders, insurers, buyers (M3 to M6) | Only what a grant names | Chosen by the farmer | Each one becomes responsible for its copy |
| Government analysts (M7) | Grouped figures only | Planning | Never a list of farms. February's rule stands: no single farm is shown |
| Receipts and exports | What the farmer chooses to share | The farmer's own choice | Outside FarmPulse once sent |

No advertising network and no sale of personal data. Selling anonymized trends is only an undecided idea in the [[FarmPulse - Capability Map]].

## 5. Risks to individuals

| Risk | Likelihood | Severity | Mitigation | Residual |
| --- | --- | --- | --- | --- |
| Someone close to the farmer sees the profit, the debts or the buyers on the phone | High | Medium | Phone lock advised; profiles with a PIN in M3; money never on a worker's phone | Medium |
| The phone is lost or stolen | High | Medium | Encrypted database, device removal, farm restored by sync | Low to medium |
| A buyer's debt is stored without the buyer knowing, or becomes known to others | High | Medium | Minimal data, nickname allowed, money hidden from workers, never in a grant or in grouped figures | Medium until question 2 is answered |
| A worker is watched or blamed through the records | Medium | Medium | Records show who typed, not who is guilty; a worker sees their own entries; no location tracking | Medium |
| An agent records or agrees in a farmer's place | Medium | High | Both names, SMS confirmation, consent given by the farmer, end of access at any time | Medium: see question 9 |
| A support agent reads private figures | Low | High | Consent limited in time, logged, visible to the owner. Before M3, see the accepted risk in the [[FarmPulse - Threat Model#6. Accepted risks\|Threat Model]] | Medium during the pilot |
| A cooperative makes sharing a condition of membership, so the consent is not free | Medium | High | Each kind of data is a separate choice; refusal never closes the farmer's own records; the farmer's view shows what is shared | Medium: FarmPulse cannot see the pressure |
| A lender, insurer or the tax service uses the records against the farmer | Medium | High | Nothing leaves without a grant or a legal order; each request shows what will be seen; no automatic credit decision | Medium |
| **Grouped figures reveal one farm** | High | High | See the example below | Medium |
| A family member is pressed to open their private activity, or it is guessed from a total (M3) | Medium | High | Left out of every total, with a sentence that says so and no amount; own consent and own export; the owner gains nothing when that person leaves ([[FP-255]]) | Medium: FarmPulse cannot prevent pressure at home. Ask families before building it |
| Farm data stays on a shared computer or in a cybercafé (M3) | High | Medium | Session ends quickly, nothing kept in the browser, warning before an export ([[FP-253]]) | Medium |
| Known cash on the farm attracts a thief (M3) | Medium | High | Balances hidden by default, never in a notification ([[FP-254]]) | Medium |
| An expert gives wrong medical advice, or a photo shows a person who did not agree (M4) | Medium | High | Expert checked and named, a vet always reachable; the app asks for photos without people and removes the location; publication only if the farmer accepts ([[FP-256]]) | Medium |
| A member feels forced to give gender or age, or is recognized in a small group (M4) | Medium | Medium | Questions optional, refusal without any consequence and not visible by name to the cooperative, small groups hidden, totals only ([[FP-257]]) | Low to medium |
| The data is hosted abroad without authorisation | To determine | High (legal) | Question 1 and ADR-023 before the pilot | To determine |
| A wrong figure leads to a bad decision, or a treated animal is sold too early | Medium | High | Calculation cases, source shown for each waiting period, warning before sale | Medium |
| The records are lost | Low | High | [[FarmPulse - SLOs and Error Budgets\|SLOs]], restore tests | Low |
| A child's data is processed without the parents | Medium | Medium | The owner confirms that a worker is at least 18, or the parents agree | Medium |

**Why removing the name is not enough.** Three farms share their average profit: 400,000. Two owners know their own results, 300,000 and 500,000. Together they find the third: 3 × 400,000 - 300,000 - 500,000 = 400,000. The numbers are only an example.

February 2026 proposed to replace the identity by a random number. The law calls this pseudonymisation, not anonymisation (Article 5): the data stays personal. Proposed rule for every grouped figure:

- At least 10 farms in the group, and no farm with more than 25% of the total. Both values are first proposals, to check before M7
- Place no finer than the division, and no exact dates
- Fixed reports only: free filters would allow two groups to be subtracted from each other
- No money figure for government analysts, as in the February document
- A farmer can refuse to be counted, without losing any feature

## 6. Data subject rights

| Right | How |
| --- | --- |
| Information (Article 21) | A short notice before the first record, in French and English, read aloud in M7 ([[FP-120]]) |
| Access and portability (39, 43) | Export of the whole farm in an open format, free, from the app ([[FP-122]]). A worker asks the owner for their pay sheet ([[FP-188]]) |
| Correction (42) | The farmer corrects their records; the history stays |
| Erasure (38) | Delete the account in the app. NFR-015: 30 days to change their mind, all copies gone within 90 days. Proposed: a clear choice to delete **now**, without the 30 days |
| Withdraw consent (9, 38) | Each optional use has its own switch. Withdrawing the main consent means export, then deletion |
| Object, limit (40, 46) | By request to the contact address, until a screen exists |
| No decision by a machine alone (44) | No feature decides about a person automatically. Alerts are about animals |
| Rights of a **buyer or a worker without an account** | Ask the farm's owner, or the FarmPulse contact address, which passes it to the owner. The owner can correct or remove the name. How to check who is asking: question 2 |
| After a death (45) | To design with the lawyer: question 10 |
| Complaint | The notice gives the contact address, and the authority once it exists |

**Draft consent text for the pilot (version 1, to be checked by the lawyer).** The words in braces must be filled in.

> FarmPulse, run by {name and contact}, keeps what you record about your farm: animals, feed, medicine, costs, sales, and the names of your buyers. It is used to run your farm records and to give them back to you if you lose your phone. It is stored in {country} with {host}. Nobody else sees it unless you agree. You may refuse. You can see, copy, correct or delete your data at any time. I agree.

> FarmPulse, géré par {nom et contact}, garde ce que vous notez sur votre ferme : animaux, aliment, médicaments, dépenses, ventes et noms de vos acheteurs. Cela sert à tenir vos comptes de ferme et à vous les rendre si vous perdez votre téléphone. C'est conservé en {pays} chez {hébergeur}. Personne d'autre ne le voit sans votre accord. Vous pouvez refuser. Vous pouvez voir, copier, corriger ou supprimer vos données à tout moment. J'accepte.

Uses that are **not** in this text need their own separate question: anonymous figures, sharing with anyone, messages about offers.

## 7. Conclusion

The design keeps most risks manageable. Two points can still stop the pilot: the prior authorisation, and the data of buyers. **No real farmer's data may be collected until questions 1 to 4 are answered in writing.** Building M0 and testing with invented data can go on meanwhile.

| # | Question | Owner | Needed by |
| --- | --- | --- | --- |
| 1 | Does the authority exist today? If not, may a small pilot start, and with what proof of good faith? Does it change if the data is hosted abroad, and which countries are accepted? | Lawyer | M1, before [[FP-168]]; informs [[FP-ADR-023 - Hosting for the pilot\|ADR-023]] in M0 |
| 2 | May a farmer record a buyer's name, number and debt without the buyer's consent? If not, is it enough to keep this data only on the phone, or encrypted so that FarmPulse cannot read it, or under a nickname? | Lawyer | M1, before [[FP-154]] |
| 3 | Is the split of roles in section 1 right, and which terms must a farm owner accept? | Lawyer | M1, before [[FP-168]] |
| 4 | Is the consent text of section 6 valid? Is a tap enough, and is a spoken or witnessed agreement valid for someone who does not read? | Lawyer | M0, [[FP-120]] |
| 5 | May a worker under 18 be recorded, and how do the parents agree? | Lawyer | M3, [[FP-183]] |
| 6 | Is a Mobile Money payment a "bank transaction", which the law calls sensitive? | Lawyer | M3, [[FP-199]] |
| 7 | Does a 30-day waiting period before deletion respect "without delay"? May the audit log stay 5 years after a deletion? | Lawyer | M0, [[FP-122]] |
| 8 | Should the pilot run without push messages from the server, to avoid sending data to Google? [[FarmPulse - DD-008 Mobile App and User Experience\|DD-008]] proposes them only for M3. Testers' accounts on Google Play remain | Aniki | M1, [[FP-162]] |
| 9 | How does a farmer without a phone agree to an agent, and how is it proven? | Lawyer | M3, [[FP-186]] |
| 10 | Who may take over the farm's records when the owner dies? | Lawyer | M3 |
| 11 | Does the rule on connecting files (Article 36) allow grants to cooperatives, lenders and buyers, and a public API? | Lawyer | M4, [[FP-207]] |
| 12 | Are comparisons between farms, forecasts and credit files "profiling", which Article 65 punishes? | Lawyer | M6, [[FP-235]] |
| 13 | Are the values of 10 farms and 25% enough to hide a farm? | Aniki, with a statistician | M3, [[FP-197]] |
| 14 | What does the law of the second country say? | Lawyer there | M7, [[FP-251]] |
| 15 | May a cooperative ask for gender and age group for a programme, on which basis, and may the programme receive the totals? The law's list of sensitive data does not name them | Lawyer | M4, [[FP-257]] |
| 16 | Inside one family farm, who is the controller of a private activity: the owner or the person who runs it? | Lawyer | M3, [[FP-255]] |
| 17 | Who is responsible when an expert's advice is wrong, and may a vet advise without seeing the animal? | Lawyer, Vet | M4, [[FP-256]] |
| 18 | The app does not show workers their own pay (Aniki, 2027-01-01). Is it enough that the owner gives the pay sheet when the worker asks, to respect the right of access (Article 39)? | Lawyer | M3, [[FP-188]] |
| 19 | May sign-in codes, alerts and summaries go through WhatsApp and an email supplier abroad, and which consent is needed for each channel? | Lawyer | M3, [[FP-260]] |

## 8. Review log

| Date | Change |
| --- | --- |
| 2027-01-01 | First draft |
| 2027-01-01 | First full draft, combining the 2026 documents and the decisions of 2027-01-01. The text of the law was read for the first time in this vault, from a scan |
| 2027-01-01 | FR-115 to FR-119 added to the PRD: four kinds of data, five risks, three questions |
| 2027-01-01 | Aniki's answers: email address and two recipients added, access to pay and to accidents corrected, questions 18 and 19 |

## Sources

All read on 2027-01-01.

- Law n° 2024/017, copy stamped by the Presidency: [PDF](https://www.digitalbusiness.africa/wp-content/uploads/2024/12/1055fa3c2251b4c4248fd301f584daaf.pdf)
- End of the transition on 23 June 2026: [Droit Médias Finance](https://droitmediasfinance.com/index.php/actualites/droit-tech-fintech/1297-cameroun-la-loi-sur-la-protection-des-donnees-a-caractere-personnel-entre-en-vigueur-ce-23-juin-2026)
- Commentary: [LEX Africa](https://lexafrica.com/2025/10/cameroon-data-protection-law-compliance/) · [CIO Mag](https://cio-mag.com/la-protection-des-donnees-a-caractere-personnel-au-cameroun-a-la-lecture-de-la-loi-du-23-decembre-2024/)
- [DLA Piper](https://www.dlapiperdataprotection.com/?c=CM&t=law) reports that the implementing decree is not adopted. Its page could not be opened on that day: this comes from a search result
