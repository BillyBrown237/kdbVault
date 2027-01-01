---
type: glossary
project: "[[FarmPulse]]"
status: draft
version: 0.3
owner: Aniki
created: 2027-01-01
updated: 2027-01-01
tags: [farmpulse, glossary]
---
# FarmPulse - Glossary

| | |
| --- | --- |
| **Status** | Draft |
| **Owner** | Aniki |
| **Rule** | One meaning per term, used identically in documents, code and UI |

**French words.** Words marked ✓ come from the 2026 documents. All the others are proposals in common use, to read with Aniki's father before the pilot. *Internal* means that farmers never see the term.

The calculation rules themselves are in [[FarmPulse - DD-004 Broiler Batches|DD-004]], [[FarmPulse - DD-005 Pig Breeding and Litters|DD-005]] and [[FarmPulse - DD-006 Sales, Payments and Profit|DD-006]]. This page only says what each word means.

## Farm and people

| Term | French interface word | Meaning |
| --- | --- | --- |
| **Farm** | Ferme | A place where a farmer produces, with its own units, batches, stocks and settings |
| **Organization** | Internal for a small farmer, then Organisation | The owner of the data: a family, a company or a cooperative. It is the boundary that keeps data apart (the *tenant*). Created silently for a small farmer |
| **Member** | Membre | A person who has access to an organization or a farm, with a role. Also a farmer who belongs to a cooperative: write *cooperative member* when it is not clear |
| **Role** | Rôle | What a member may see and do. It belongs to the membership, so one person can be owner here and worker there |
| **Owner** | Propriétaire | Role with all rights on the farm, including money and consent |
| **Manager** | Gérant | Role that runs the daily work of a farm for the owner. Starts with a fixed list of rights and sees no money |
| **Extra right** | Droit en plus | A right that the owner adds to a manager, such as seeing money or paying workers |
| **Worker** | Ouvrier | Role that records daily facts and never sees money, not even their own pay |
| **Agent** | Agent | A cooperative or extension agent who records for a farmer. Not a support agent |
| **Vet** | Vétérinaire | Role that reads and adds to the health records the owner shares |
| **Accountant** | Comptable | Role that reads and exports money records |
| **Cooperative manager** | Responsable de la coopérative | Role that manages members, group purchases and collective sales |
| **Platform administrator** | Administrateur | Person who runs FarmPulse in the web console. Does not see a farm's money without consent |
| **Support agent** | Assistance | Person who helps a farmer, and opens their records only with consent |
| **Government analyst** | Analyste public | Role that reads aggregated figures only |
| **Extension agent** | Conseiller agricole | A person who advises farmers in the field for a public service or a programme |

## How the product describes farm work

| Term | French interface word | Meaning |
| --- | --- | --- |
| **Production unit** | The word of the unit: Bâtiment, Loge, Étang ✓, Champ | The place or group where production happens: house, pen, pond, field |
| **Production cycle** | The word of the activity: Lot ✓, Saison, Campagne | One production run on a unit, from start to end |
| **Batch** | Lot ✓ | The name farmers see for a production cycle of animals: a group that arrives and is followed together |
| **Activity** | Activité | A dated fact in a cycle, such as feeding, a treatment or a weighing. *Farm activity* means a whole kind of production, such as broilers or fish |
| **Movement** | Mouvement | Anything that changes a count or a stock. Counts are calculated from movements |
| **Exit** | Sortie | A movement that takes an animal out of the farm's live animals: death, sale, home use, given away, lost |
| **Event date** | Date | The day something happened. It drives calculations, ages and alerts |
| **Entry date** | Saisi le | The day and time it was typed. Kept for the history |
| **Missed day** | Jour non saisi | A day without an answer about deaths, even if feed was recorded. It is not a day with zero deaths |
| **Correction** | Correction | A new record that voids a wrong one. Both stay visible |
| **Activity pack** | Internal | The words, fields, rules and defaults of one farm activity, published as numbered versions |
| **Country pack** | Internal | The language, currency, units, zones, payment methods and document rules of one country |
| **Farm settings** | Réglages de la ferme | Values a farm can change, such as the limit of the death alert or the size of a feed bag |
| **Calculation case** | Internal | An example with inputs and the expected result, run by the phone and by the server to prove that they agree |

## Animals and health

| Term | French interface word | Meaning |
| --- | --- | --- |
| **Broiler** | Poulet de chair | A chicken raised for meat |
| **Layer** | Pondeuse | A hen raised for eggs |
| **Chick** | Poussin | A young chicken, as it arrives on the farm |
| **Placed** | Mis en place | The number of animals at the start of a batch |
| **Live count** | Animaux vivants | The number of live animals that should be in the batch, calculated from movements. Includes isolated animals |
| **Recount** | Recomptage | Counting the animals by hand. A difference creates a correction movement with a reason |
| **Isolation group** | Isolement | A temporary group of sick animals inside a batch. They return or die. It is not a new batch |
| **Split, merge, transfer** | Diviser, Regrouper, Transférer | Moving animals out to a new batch, putting batches together, moving animals to another batch or record. Costs follow the animals |
| **Death rate** | Taux de mortalité | Deaths divided by the animals that came in and stayed (placed + moved in - moved out). Sold animals are not deaths |
| **Death alert** | Alerte mortalité ✓ | Warning when deaths reach a limit on several consecutive days |
| **Treatment** | Traitement ✓ | A medicine or vaccine given on a date to a batch, an isolation group or one animal |
| **Treatment plan** | Programme de soins | The vaccines and treatments expected at each age |
| **Waiting period** | Temps d'attente | The time after the last dose before the animal may be sold or eaten. The technical English term is *withdrawal period*, used only here |
| **Safe-to-sell date** | Vente possible à partir du | The first day when no waiting period blocks the batch |
| **Gumboro, Newcastle** | Gumboro ✓, Newcastle | Two poultry diseases named in the 2026 documents, for which vaccines are planned |
| **Bedding** | Litière | The material on the floor of a poultry house. Never write *litter* for it, because *litter* means piglets here |

## Pigs

| Term | French interface word | Meaning |
| --- | --- | --- |
| **Sow** | Truie | A female pig kept for breeding |
| **Boar** | Verrat | A male pig kept for breeding |
| **Piglet** | Porcelet | A young pig |
| **Fattening pig** | Porc à l'engrais | A pig raised for sale, followed in a batch |
| **Tag** | Boucle ou numéro | What identifies one animal: an ear tag, a number or a name |
| **Heat** | Chaleurs | The days when a sow can be mated |
| **Mating** | Saillie | Service by a boar, or by insemination (*insémination*) |
| **Expected farrowing date** | Mise bas prévue | Mating date plus the gestation length of the pig pack |
| **Farrowing** | Mise bas | The sow gives birth |
| **Stillborn** | Mort-né | A piglet born dead, recorded at the farrowing |
| **Litter** | Portée | The piglets of one farrowing, as a group linked to the sow |
| **Parity** | Rang de portée | How many times a sow has farrowed |
| **Fostering** | Adoption | Giving piglets to another sow to feed |
| **Weaning** | Sevrage | Taking the piglets from the sow. They then join a batch or get their own record |

## Feed and growth

| Term | French interface word | Meaning |
| --- | --- | --- |
| **Feed** | Aliment ✓ (*provende* ✓ is also used) | What the animals eat, bought or made on the farm |
| **Starter, grower, finisher** | Démarrage, Croissance, Finition | Types of feed by age |
| **Feed given** | Aliment distribué | Feed eaten by a batch, which becomes a cost of that batch |
| **Feed left** | Aliment restant | Feed bought minus feed given |
| **Weighted average cost** | Internal | The average price per kg of the feed in stock, where each purchase counts for its quantity |
| **Feed conversion (FCR)** | Indice de consommation, with a short explanation | The kg of feed needed for 1 kg of weight gained. Lower is better |
| **Average daily gain** | Gain de poids par jour | How much weight one animal gains per day, on average |

## Money

| Term | French interface word | Meaning |
| --- | --- | --- |
| **FCFA, XAF** | FCFA ✓ | The currency. Shown as FCFA, stored under its international code XAF, without decimals |
| **Cost of a batch** | Coût du lot | Purchase + feed given + medicine + its other expenses + its optional share of farm costs |
| **Farm costs** | Charges de la ferme | Expenses that belong to no single batch, such as a watchman |
| **Sale** | Vente | Animals or products that leave against a price, for one buyer |
| **Payment** | Paiement | Money received for a sale. A sale can have several |
| **Money owed** | Reste à payer | What a buyer has not paid yet |
| **Write-off** | Impayé définitif | Money owed that the farmer no longer expects. It reduces the profit |
| **Home use** | Consommé à la maison | Animals eaten by the household. Neither a sale nor a death |
| **Given away, lost** | Donné, Perdu | Exits without income. *Lost* means strayed, stolen or missing |
| **Profit** | Bénéfice ✓ | Sales minus costs, paid or not |
| **Margin** | Marge | Profit divided by sales, in % |
| **Cash received** | Argent reçu | The payments received so far |
| **Money account** | Caisse ou compte | A cash box, a Mobile Money account or a bank account of the farm, with a balance calculated from the records |
| **Lowest price that covers costs** | Prix minimum pour couvrir les dépenses | The price per remaining animal that pays back the costs recorded so far. Future costs are not included |
| **Receipt** | Reçu | A document that shows a sale or a payment |

## Sync and technical terms

| Term | French interface word | Meaning |
| --- | --- | --- |
| **Sync** | Synchronisation ✓ | Exchanging changes between the phone and the server |
| **Change log** | Internal | The list of every change made, on the phone and on the server |
| **Sync cursor** | Internal | The place in the server's list up to which a phone is up to date |
| **Conflict** | À vérifier | Two changes that cannot both be right, shown to the user |
| **Audit log** | Journal des actions | The record of who did what on money, access and deletion |
| **Channel** | Canal | The way a message travels to a person: app, SMS, WhatsApp, email |
| **Web console** | Console web | The web application for administration |
| **Web view of the farm** | Ma ferme sur ordinateur | The part of the web application where owners, managers and accountants open their own farm |
| **USSD** | The short code to dial | Menus on any phone by dialling a code, without internet |

## Plans, cooperatives and partners

| Term | French interface word | Meaning |
| --- | --- | --- |
| **Plan** | Abonnement | The subscription of an organization: free, Small, Medium, Large or Enterprise. Never used for a farm plan |
| **Production plan** | Prévision | What a farmer expects for a batch or season: dates, activities, costs, income |
| **Entitlement** | Internal | A feature or limit opened by a plan |
| **Voucher** | Code prépayé | A code bought with cash that pays a subscription |
| **Cooperative** | Coopérative | An organization whose members are farmers |
| **Member account** | Compte du membre | What a cooperative and one member owe each other |
| **Group purchase, collective sale** | Achat groupé, Vente groupée | Buying or selling together, then sharing the cost or the income |
| **Grant** | Autorisation de partage | The farmer's consent to share chosen data with a named receiver. The farmer can stop it at any time |
| **Out-grower** | Producteur sous contrat | A farmer who produces for a company under a contract |
| **Licensed partner** | The partner's name | A company allowed by law to move money for others |
| **Outbreak warning** | Alerte épidémie | A warning about a disease or a pest seen in an area |

## Crops, fish, trees and large farms

| Term | French interface word | Meaning |
| --- | --- | --- |
| **Plot** | Parcelle | A piece of land with a boundary, or a point and a declared area |
| **Campaign** | Campagne | The yearly production period of a tree crop such as cocoa |
| **Nursery** | Pépinière | A place where young plants are grown before planting |
| **Local unit** | Sac ✓, Cuvette ✓, Régime ✓ | A usual measure, converted to kg by the country pack |
| **Laying rate** | Taux de ponte | Eggs laid in a day divided by the number of hens |
| **Hatchery** | Couvoir (poultry), Écloserie (fish) | A place where eggs are hatched |
| **Fingerling** | Alevin | A young fish, ready to be put in a pond |
| **Hive** | Ruche | The home of one bee colony |
| **Processing run** | Transformation | One transformation of inputs into products, for example cassava into gari |
| **Lot** | Lot de traçabilité | A quantity of product followed from its origin to its destination. In French, *lot* alone already means a batch, so the interface always writes *lot de traçabilité* |
| **Grade** | Qualité | The class of a product, by size or quality |
| **Land tenure** | Statut du terrain | How the land is held: owned, leased or by custom |

## Words to avoid

| Do not write | Write | Why |
| --- | --- | --- |
| Current quantity, remaining | Live count | The count has one name |
| Split, for sick birds | Isolation | Sick birds stay in the batch |
| Mortality, when sold birds are included | Death rate | Sold birds are not dead |
| Withdrawal period, in the interface | Waiting period | Farmers understand it better |
| Tenant, in the interface | Farm or organization | Technical word |
| Litter, for the floor of a house | Bedding | Litter means piglets |
| Plan, for a season or a batch | Production plan | Plan means the subscription |

## Change log

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2027-01-01 | First draft |
| 0.2 | 2027-01-01 | First full draft, combining the 2026 documents and the decisions of 2027-01-01 |
| 0.3 | 2027-01-01 | Aniki's answers on managers, pay, the death alert, birds given away and message channels |
