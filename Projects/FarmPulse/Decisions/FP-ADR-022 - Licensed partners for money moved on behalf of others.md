---
type: adr
project: "[[FarmPulse]]"
adr: "022"
status: accepted
date: 2027-01-01
deciders: [Aniki]
tags: [farmpulse, adr]
---
# ADR-022 · Licensed partners for money moved on behalf of others

**Status:** accepted · **Date:** 2027-01-01 · **Deciders:** Aniki · [[FarmPulse - Decision Log|Decision log]]

## Context and problem

Two kinds of money will pass near the platform.

1. **Our own income:** a farm pays its subscription (M3).
2. **Other people's money:** a cooperative pays its members, a buyer pays a seller on the marketplace (M4), a lender pays a farmer (M6).

The second kind is regulated. In the CEMAC zone, Regulation 04/18/CEMAC/UMAC/COBAC of 21 December 2018 reserves payment services to credit institutions, microfinance institutions and approved payment institutions (Article 5). Its list includes carrying out transfers and sending funds without an account (Article 3). FarmPulse is none of these.

## Decision drivers

- Never hold money that belongs to someone else
- No licence, capital or compliance work that one developer cannot carry
- Cooperatives and buyers still need payments that are easy and proven
- The rules are changing now

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| **Licensed partners move the money, FarmPulse only records** | Legal responsibility stays with a company made for it. Small work for us. The partner can be replaced | Partner fees. Dependence on its service. Needs a contract before the feature opens |
| FarmPulse collects and redistributes through its own Mobile Money account | Full control, quick to build | This looks like a payment service without approval. Customers' money would sit in Aniki's account |
| FarmPulse becomes an approved payment institution | Independence | Approval, capital, controls: a different company |
| No payments, only records | Nothing to do | Members and buyers pay outside and someone types it again. Kept as the way to start |

## Decision

We choose **licensed partners move the money, FarmPulse only records**. It comes from Aniki's July 2026 architecture and is accepted.

- FarmPulse never receives, keeps or sends money that belongs to others.
- Until a partner is signed, payments between people happen outside, and FarmPulse records them. The cooperative and marketplace features work in this way from the first day.
- When a partner exists, FarmPulse sends it an instruction that the payer confirms with the partner, and records the answer.
- A partner is used only after a check of its approval with the regulator, written down with its date.
- **Subscriptions are different:** FarmPulse is then the seller and receives its own income. It still needs a merchant contract with each operator, or with an approved company that serves both.

## Consequences

- Good: no customer money to protect, and no licence to obtain.
- Good: the code separates the two flows from the start, so one can change without the other.
- Bad: group payouts depend on a signature that can take months. Start the contact before M4.
- Bad: fees reduce what members receive. They must be shown before the payment.
- Bad: if the partner stops, payouts stop. Paying outside and recording remains possible.
- Bad: the rules may move. A draft reform described in July 2026 would create a category for companies that collect payments for others, with approval and capital, from 1 January 2027 ([Droit Médias Finance](https://droitmediasfinance.com/index.php/actualites/droit-tech-fintech/1298-cemac-une-reforme-en-cours-de-la-reglementation-des-services-de-paiements-agregateurs-initiateurs-de-paiement-transfert-dargent-bac-a-sable-reglementaire), read 2027-01-01). No proof of its adoption was found.

This is an engineering reading of the text, not legal advice.

## Confirmation

- No account, table or screen of FarmPulse shows a balance that FarmPulse would have to pay back.
- Before [[FP-208]] and [[FP-214]] use a partner: a lawyer confirms the set-up, and the partner's approval is checked.
- Review when the reform is published.

**Questions for a lawyer:** does recording and sending instructions make FarmPulse a "technical partner" or a "distributor" in the sense of Article 2, and what follows from it? Needed before M4.

## Links

- Text read: [Regulation 04/18, copy published in Congo](https://liziba.cg/wp-content/uploads/2020/11/Reglement-du-21-decembre-2018-relatif-aux-services-de-paiement-dans-la-CEMAC.pdf), read 2027-01-01
- [[FarmPulse - DD-009 Plans, Cooperatives and Channels|DD-009]] · [[FarmPulse - DD-010 Large-Farm and Partner Modules|DD-010]] · [[FP-199]] · [[FP-235]]
