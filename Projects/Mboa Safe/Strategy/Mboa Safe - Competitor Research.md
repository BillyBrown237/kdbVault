---
type: research
project: "[[Mboa Safe]]"
status: draft
owner: Aniki
version: 0.3
created: 2026-11-13
updated: 2026-11-13
tags: [mboa-safe, research, competitors]
---
# Mboa Safe - Competitor Research

| | |
| --- | --- |
| **Status** | Draft · version 0.3 |
| **Owner** | Aniki |
| **Upstream** | [[Mboa Safe]] |
| **Downstream** | [[Mboa Safe - Brief\|Brief]] |
| **Researched** | 2026-11-13, in two passes: two web searches when the project was created, then the planning session (web searches plus the pages listed under Sources, read the same day). The store apps were found through web search and their public store pages; the stores' own search could not be run from a phone in Cameroon (open question 1) |

## Overview
Question asked: does an app like Boreas (an offline emergency guide based on a country's official safety guide) exist for Cameroon? **No Cameroon-specific guide app was found.** The Cameroonian apps found are alert apps (they call for help). Two international apps overlap with the idea and are available to users in Cameroon: the IFRC *First Aid* app (offline first-aid guidance, French and English) and EmerGa (emergency numbers per country plus a short guide). Neither is built on Cameroonian content as far as their public pages show.

No public-facing official safety guide for Cameroon (the equivalent of Poland's guide) was found. The AIMF guide was read in full: it is a planning method for communes and contains no advice for households and no emergency numbers. Mboa Safe's content therefore has to be written, from international first-aid and preparedness references, and reviewed locally (see [[Mboa Safe - Brief#7. Content plan|Brief §7]]).

## A. The model: Boreas (Poland)

Source: the author's own launch post, pasted by Aniki on 2026-11-13. Not checked against the stores.

| Aspect | What the author says |
| --- | --- |
| What it is | An offline guide for emergency situations, based on Poland's official safety guide; available only in Poland for now |
| Platforms | Android (Google Play) and iOS (App Store) |
| Team | One developer, with Claude Code and Claude Design |
| Stack | Kotlin Multiplatform + Compose Multiplatform; business logic and UI shared; thin native shells (an Activity on Android; an AppDelegate and a root view controller on iOS) |
| Structure | Each feature split into domain, data and presentation modules, with no compile-time dependencies between features |
| Process | Before any code: a design brief, a step-by-step plan for each feature, and docs the agent read before touching each area. One skill only, for a recurring task |
| Where the AI agent helped most | iOS: status bar handling and Xcode build phases |

## B. Apps found in Cameroon
| # | App | What it does | How it differs from a guide | Source |
| --- | --- | --- | --- | --- |
| 1 | Traveler | Road-safety app by Achiri Arnold Nji, launched October 2016. Passengers log the vehicle; it alerts emergency services, hospitals and passengers' families after an accident. Does not always need internet. About 5,000 downloads as of January 2017 | Alerting and fleet monitoring, road accidents only. Current status unknown | Africanews, 2017-01-24 |
| 2 | Sipoh | Mobile app paired with a discreet device (jewellery, clothing, bag). Sends geolocated emergency alerts with a voice or written message to relatives or the police. Also has a legal chatbot, prevention content and a mutual-aid community | Personal-danger alerting; prevention content is secondary | We Are Tech Africa (read 2026-11-13) |
| 3 | SOS Cameroon (Caasitech Group) | Sends emergency alerts and location by SMS from a panic button, voice command or gesture; safety check-ins with a group. Listed on Google Play with 10K+ downloads, rating 4.8 from 177 reviews, last updated 2025-06-30. Its listing declares that it may share location and personal information | Alerting only; no guidance on what to do. Collects personal data, which Mboa Safe will not | Google Play listing `com.sosbycaasitech.cameroon` (read 2026-11-13) |

## B2. International apps usable in Cameroon

| # | App | What it does | Overlap with Mboa Safe | Source |
| --- | --- | --- | --- | --- |
| 1 | First Aid - IFRC (Premiers Secours - IFRC) | Free first-aid app by the International Federation of Red Cross and Red Crescent Societies. Step-by-step first aid for everyday emergencies, safety advice, quizzes, emergency numbers callable from the app. Its preloaded content works without a connection. 27 languages including French and English. Version 4.2.5; App Store rating 2.8 from 28 ratings, with reviewers reporting menus that are hard to navigate | The closest existing product for the first-aid part. Its page names country content for several countries but not Cameroon; whether a Cameroon edition (numbers, local hazards) exists inside the app was not checked (open question 3) | App Store listing (Swiss store, French), read 2026-11-13 |
| 2 | EmerGa (successor of FABA) | Free app by EmerGa, an association based in Toulouse. One-tap access to the main emergency numbers of every country, optional location sharing, a guide on how to behave in an emergency, first-aid training finder. On Google Play and the App Store | A worldwide numbers directory with a general guide; not Cameroon-specific. Offline behaviour not stated | 237online, 2025-05-05 (updated 2025-05-06) |

**What this means for Mboa Safe:** the gap is real but narrow. The value is not "a first-aid app exists at all" (the IFRC app does) but a guide that is Cameroon-first: local hazards (floods, landslides, market fires, cholera), verified local numbers, French and English side by side, very few words per screen, and fast navigation on low-end phones.

## C. Official source material
| # | Material | Notes | Reuse | Source |
| --- | --- | --- | --- | --- |
| 1 | *Guide méthodologique de préparation aux situations d'urgence à destination des communes du Cameroun* | **Read in full on 2026-11-13.** Produced with the AIMF and the Communauté Urbaine de Yaoundé, funded by the Bill & Melinda Gates Foundation, from the Yaoundé experience of July 2019 to November 2020. It is a five-step planning method for communes (diagnosis, consultation framework, action plan, formalisation, resources) with annexed grids and templates. It contains **no advice for households and no emergency numbers**. Useful for one thing: it reports the hazard classification used by the Direction de la Protection Civile (DPC) in its annual reports (see section E) | No copyright or licence line found in the document. Not needed as content; cited only as the source of the hazard classification | AIMF PDF |
| 2 | Loi n°2024/015 du 23 décembre 2024 régissant la protection civile au Cameroun | Requires each region, department and arrondissement to have a response plan | Not content | Cameroon Tribune |
| 3 | Direction de la Protection Civile | A directorate of the Ministère de l'Administration Territoriale (MINAT); the natural owner of an official public guide. None was found online on 2026-11-13 | Ask (open question 4) | Camer.be, 2020-08-28 |
| 4 | World Health Organization publications | Fact sheets and guidance (cholera, burns, drowning, snakebite, road safety) | Released under CC BY-NC-SA 3.0 IGO: copying, translating and adapting are allowed for non-commercial purposes with attribution; a translation or adaptation must say WHO did not create it and is not responsible for it, and must carry the same or a similar licence | WHO copyright page (read 2026-11-13) |
| 5 | IFRC first-aid material (the *First Aid* app content; the IFRC international first aid guidelines) | The Universal App Program gives the app and its content to National Red Cross and Red Crescent Societies under a licence contract with the Global Disaster Preparedness Center; the FAQ addresses National Societies only and says nothing about third parties. The guidelines page could not be opened in this session | **Not reusable without permission.** Ask the Croix-Rouge camerounaise or the IFRC (open question 4) | PrepareCenter FAQ (read 2026-11-13) |

**Conclusion on content rights:** no ready-made text can be copied. Version 1 content is written in our own words from these references, each entry naming the references it was checked against, and reviewed by a qualified person before release. If WHO material is adapted, the app's content must be released under the same kind of licence and must stay non-commercial, which fits a free app.

## D. Findings that need checking
### D1. Emergency numbers: status on 2026-11-13

No page of a Cameroonian public body listing the national emergency numbers could be read in this session. What each source says:

| Source | Kind of source | Police | Fire | Medical | Other |
| --- | --- | --- | --- | --- | --- |
| Government of Canada, travel page for Cameroon (last modified 2026-03-19) | Official, but a foreign government | 117 | 118 | 119 (medical assistance) | — |
| Cameroon Tribune, 2020-05-18, article on the Corps National des Sapeurs-Pompiers | State-owned daily, reporting the corps' commander | — | 118 | — | — |
| Intelligent Protection country brief | Private security company | 117 | 118 | 119 | 112 general |
| Hello Travel guide | Travel blog | 117 | 119 | 112 (ambulance) | — |
| Ecomatin, 2020-04-20 | Press | — | — | — | 1510: COVID-19 information call centre in 2020 |
| Ministère de la Santé Publique web portal (read 2026-11-13) | **Official, Cameroonian** | — | — | — | 1510 shown as the toll-free number ("N°vert") of the CCOUSP, the ministry's public health emergency operations centre. What the line answers today is not stated |
| Corps National des Sapeurs-Pompiers pages on the Ministry of Defence site (read 2026-11-13) | Official, Cameroonian | — | No number shown on the pages opened | — | — |
| ART numbering plan sent to the ITU (2014-10-06) | Official (regulator) | — | — | — | Only the range 1XX "services spéciaux"; no individual number listed |

Three of four sources agree on police 117, fire 118 and medical 119, and the two strongest (Canada's government page and Cameroon Tribune) agree on fire 118. The travel blog is the outlier. **This is still not an official Cameroonian confirmation**: no number goes into the app until one is read on an official Cameroonian source or confirmed in writing by the service itself, and tested from a phone on each network (Brief open question 3; story [[MBS-121]]).

### D2. No public-facing official safety guide

Confirmed for what is online: neither the AIMF guide nor anything else found is a public guide. Whether the DPC or the Croix-Rouge camerounaise holds printed or unpublished material is open (open question 4).

## E. Emergencies that matter in Cameroon

Not copied from Poland's list. Each line names why it is relevant and where that comes from. Figures are quoted from the named source and date; nothing here is our own estimate.

| # | Emergency | Evidence that it matters in Cameroon | Source |
| --- | --- | --- | --- |
| 1 | Floods | In the Far North in 2024: 365,060 people affected and at least 30 deaths as of 19 September. Recurrent flooding is the main case of the Yaoundé study in the AIMF guide. Listed in the DPC classification | UNICEF Cameroon Flash Update No. 3 (2024-09-25, via ReliefWeb); AIMF guide |
| 2 | Landslides | Mbankolo, Yaoundé, night of 8-9 October 2023: about 30 dead according to ECHO (2023-10-10), 27 bodies found according to the IFRC (2023-10-23). Limbe, 18-19 July 2023: floods and landslides, 2 dead. Listed in the DPC classification | ReliefWeb disaster page FL-2023-000135-CMR |
| 3 | Fires | Listed in the DPC classification (sociological risks). A press headline reports 564 fires declared from January to July 2015 in one military region (headline only, article not read) | AIMF guide; Camer.be headline |
| 4 | Epidemics, cholera first | 15 major cholera outbreaks since 1971; the largest, 2009-2011, caused 23,152 cases and 843 deaths in seven of ten regions. A national cholera plan was technically validated in September 2025 | WHO Regional Office for Africa, 2025-09-15 |
| 5 | Road accidents | A Cameroonian app (Traveler) was built for this problem alone. No national figure was read in this session; one is needed from WHO or the Ministry of Transport before any is quoted | Africanews, 2017-01-24 |
| 6 | Storms and violent winds | Listed in the DPC classification (climatic risks) | AIMF guide |
| 7 | Volcanic eruptions and gas emissions | Listed in the DPC classification (geological risks) | AIMF guide |
| 8 | Earthquakes | Listed in the DPC classification (geological risks) | AIMF guide |
| 9 | Armed conflict, vandalism | Listed in the DPC classification (sociological risks). Left out of the app on purpose (Brief, out of scope) | AIMF guide |
| 10 | Everyday first-aid emergencies (bleeding, burns, choking, unconsciousness, drowning, snakebite, electric shock, fractures, convulsions) | Not specific to Cameroon; they are what the IFRC app covers and what bystanders meet most often. No Cameroonian statistic was read for any of them | IFRC First Aid app listing |

## F. Store accounts and tooling facts

| Fact | Value | Source (read 2026-11-13) |
| --- | --- | --- |
| Google Play developer account | US$25, paid once. Owner must be 18 or older; identity may be checked with a government ID and a card in the same legal name; prepaid cards are refused; a personal account must verify access to an Android device with the Play Console mobile app | Google Play Console Help, answer 6112435 |
| Google Play testing rule | Personal accounts created after 2023-11-13 must run a closed test with at least 12 testers opted in for 14 consecutive days before applying for production access; Google says the review of the application usually takes up to seven days | Google Play Console Help, answer 14151465 |
| Apple Developer Program | $99 per year (the page shows "$" without naming the currency). Needed to publish on the App Store and to use TestFlight; without it Xcode only installs on one's own devices, with 7-day expiry | Apple Developer, Programs page and Compare memberships page |
| Apple fee waiver | Only for nonprofits, accredited educational institutions and government entities; individuals are excluded | Apple Developer Help, Fee waivers |
| Compose Multiplatform for iOS | Declared stable and production-ready with version 1.8.0 | JetBrains Kotlin blog |
| Expo Application Services, free plan | Up to 15 Android and 15 iOS builds per month, low-priority queue, 45-minute timeout | Expo pricing page |

Whether Cameroon is accepted as a developer country by both stores, and which payment cards work, was not confirmed (open question 5).

## G. Content sources: websites

Every site proposed as a source for guide content, checked on 2026-11-13. "Opened" means the named page was read in this session; "not opened" means it could not be reached or was not tried, and must be read in story [[MBS-137]] before anything is written from it. "Use" is one of: **adapt** (the terms allow adaptation under conditions), **ask** (permission needed before reusing text or pictures), **reference** (read it, then write our own words and cite it).

| # | Organisation and site | What it offers for the guide | Language | Reuse terms | Use | Opened? |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | World Health Organization, fact sheets (who.int) | Cholera fact sheet (symptoms, oral rehydration, prevention); fact sheets on burns, drowning, snakebite, road injuries to locate | French and English | CC BY-NC-SA 3.0 IGO ([terms](https://www.who.int/about/policies/publishing/copyright)) | adapt, non-commercially, with attribution, the "not created by WHO" statement and the same licence | Opened: the terms page and the French cholera fact sheet. Other fact sheets not opened |
| 2 | WHO Regional Office for Africa (afro.who.int) | Cameroon news and the national cholera plan; country office page | French and English | WHO terms as row 1 (to confirm for news pages) | reference | Opened: cholera plan news, country page |
| 3 | IFRC, *International first aid, resuscitation and education guidelines* (ifrc.org) | The reference for every first-aid entry | English confirmed; French not stated on the page | None stated on the page | reference; ask before reusing text | Opened: the document's page only, not the document |
| 4 | IFRC, *Public awareness and public education for disaster risk reduction: key messages*, 2nd edition (ifrc.org) | Household messages for hazards such as floods, landslides, fires and storms (list of hazards to confirm in the document) | Not stated on the page | None stated on the page | reference; ask before reusing text | Opened: the document's page only |
| 5 | Global First Aid Reference Centre (globalfirstaidcentre.org) | First-aid guidelines and education material | Unknown | Unknown | reference | Not opened (request rejected) |
| 6 | IFRC First Aid app | A model for scope and wording length | French and English among 27 languages | Licensed to National Societies through the Universal App Program ([FAQ](https://preparecenter.org/sites/default/files/programme_dapplication_universelle_faqs.pdf)) | reference only | Opened: store listing and programme FAQ |
| 7 | International Committee of the Red Cross (icrc.org) | First-aid material for conflict settings | French and English | Whole copies for non-commercial use only; modifications not allowed ([terms](https://www.icrc.org/en/copyright-and-terms-use)) | reference only | Opened: terms page |
| 8 | Croix-Rouge camerounaise | Local first-aid teaching, leaflets, possible reviewer | French and English expected | Unknown; no official website was found | ask (office 2 in section H) | No website found |
| 9 | Croix-Rouge française (croix-rouge.fr) | French wording for first-aid gestures | French | Unknown | reference for wording only | Not opened (site refused the request) |
| 10 | Ministère de la Santé Publique (minsante.cm) | Cholera and epidemic messages; the 1510 line | French and English expected | Footer shows a 2016 copyright notice, no reuse terms | reference; ask (office 6) | Opened: portal home page; it carries no guidance itself |
| 11 | MINAT, Direction de la Protection Civile (minat.gov.cm) | Any public safety guidance; annual civil protection reports | French and English expected | Unknown | ask (office 1) | Not opened (site does not allow automated reading) |
| 12 | Observatoire National sur les Changements Climatiques (onacc.cm) | Ten-day, monthly and seasonal climate bulletins and early warnings: context for flood and storm entries, not guide text | French and English | Not stated | reference | Opened: home page |
| 13 | Direction de la Météorologie Nationale | Weather warnings | Unknown | Unknown | reference | Not checked |
| 14 | US Centers for Disease Control and Prevention (cdc.gov) | Cholera and other health guidance for the public | English | Most content is public domain, with attribution and a no-endorsement statement ([terms](https://www.cdc.gov/other/agencymaterials.html)) | adapt with attribution | Opened: the terms page. The cholera pages were not reachable |
| 15 | Africa CDC (africacdc.org) | Cholera overview, symptoms and prevention messages | English | "All rights reserved" in the footer | reference | Opened: cholera page |
| 16 | UNICEF Cameroon (unicef.org/cameroon) | Hygiene and cholera communication material, possibly in local use | French and English | Not checked | reference; ask (office 10) | Opened: contact page only |
| 17 | OCHA ReliefWeb (reliefweb.int) | Situation reports that show which emergencies matter (section E); not guidance | French and English | Not read (terms page not reachable); each report belongs to its publisher | reference for facts only | Opened: three reports |
| 18 | UNDRR and PreventionWeb | Country risk profile | English | Unknown | reference | Not opened (page failed) |
| 19 | Ministry of Transport and road-safety bodies of Cameroon | Road-accident guidance and figures | Unknown | Unknown | reference; ask | Not checked |
| 20 | Corps National des Sapeurs-Pompiers (pages on mindef.gov.cm) | Presentation of the corps; a headline about awareness on storing flammable products | French and English | Not stated | ask (office 4) | Opened: presentation and home pages; no advice pages found |
| 21 | AIMF guide for communes | The DPC hazard classification (section E) | French | None stated | reference | Opened: read in full |
| 22 | Cameroon Tribune (cameroon-tribune.cm) | Statements by officials (for example the fire corps and 118) | French and English | Press copyright | reference for facts only | Opened: two articles |

**Reading of the table:** only WHO and CDC publish terms that allow adaptation, and both cover the health entries. For first aid and disasters the references are IFRC documents whose terms are not stated on the pages opened, so they are read and cited, never copied, and permission is asked through the Croix-Rouge camerounaise. Nothing usable was found online from a Cameroonian public body: that material, if it exists, has to be asked for in person (section H).

## H. Offices and organisations to approach

Aniki is in Douala. Contact details appear here only when they were read on an official page on 2026-11-13; "to find" means none was found, and no address, number or person's name has been guessed. "Existence" says how we know the office exists.

| # | Office | City | What to ask for | Contact details | Source of the details or of its existence |
| --- | --- | --- | --- | --- | --- |
| 1 | Direction de la Protection Civile, Ministère de l'Administration Territoriale | Yaoundé | Any public safety guide or leaflets; permission to adapt them; written confirmation of the national emergency numbers; a reviewer for the disaster entries; later, a letter of support | To find | Existence: AIMF guide and press (section C) |
| 2 | Croix-Rouge camerounaise, national headquarters | Yaoundé | First-aid teaching material and permission to adapt it; a first-aid trainer to review the first-aid entries; whether they plan a Cameroon edition of the IFRC app; the contact of the Littoral committee | 2005, rue Henry Dunant, BP 631 Yaoundé; +237 222 224 177; +237 696 06 27 41; cameroon_redcross@yahoo.fr | [ICRC Family Links directory](https://familylinks.icrc.org/organization/cameroon-red-cross-society) |
| 3 | Croix-Rouge camerounaise, Littoral or Douala committee | Douala | The same, in person; first-aid training for Aniki himself | To find (ask office 2) | Existence not confirmed on a page opened |
| 4 | Corps National des Sapeurs-Pompiers, 20th Firefighters Group, command post | Douala | Written confirmation of the fire and rescue number; comments on the fire entry; advice they give the public | To find | Existence: [the corps' presentation page](https://mindef.gov.cm/sapeurs-pompiers/en/presentation/) says the group covers the Littoral and South-West with its command post in Douala |
| 5 | Regional delegation of public health for the Littoral | Douala | Which number the public should call for a medical emergency; the official cholera messages; a health professional to review the health entry | To find | Existence not confirmed on a page opened |
| 6 | Ministère de la Santé Publique, CCOUSP (public health emergency operations centre) | Yaoundé | What the 1510 line covers today; official epidemic messages | Toll-free 1510 | [Ministry portal](https://www.minsante.cm) |
| 7 | Communauté Urbaine de Douala | Douala | Flood-prone areas and the city's own emergency advice; possible relay of the app | To find | Existence: listed as a member by the port-cities network AIVP (search result, page not opened) |
| 8 | World Health Organization, country office | Yaoundé | Pointers to the WHO documents to use for Cameroon; whether adaptation needs anything beyond the licence. A sub-office was set up in the Bali quarter of Douala in 2015; whether it still operates is to confirm | BP 155 Yaoundé, Avenue Jamot, Rue 1821 Mballa 2; (+237) 222 21 02 78; afwcocm@who.int | [WHO Cameroon page](https://www.afro.who.int/countries/cameroon); [WHO news of 2015-11-23](https://www.afro.who.int/node/4416) |
| 9 | IFRC country cluster delegation | Yaoundé | Permission to reuse IFRC first-aid text or pictures; the French edition of the guidelines | To find | Existence: an IFRC "Yaoundé cluster plan 2022" appears in search results (page not opened) |
| 10 | UNICEF Cameroon, country office and Douala hub | Yaoundé and Douala | Hygiene and cholera communication material used locally | Yaoundé: Boulevard de l'URSS, Rue 1801, Bastos, +237 2 22 50 54 12. Douala hub: Bali, rue de Bonamandoné 207 (no phone listed) | [UNICEF Cameroon contact page](https://www.unicef.org/cameroon/contact-us) |
| 11 | Observatoire National sur les Changements Climatiques | Yaoundé | Which bulletins the public can rely on for flood and storm seasons | BP 35032 Bastos, Yaoundé; (+237) 673 82 13 66 | [ONACC site](https://onacc.cm) |
| 12 | A medical faculty or an emergency-medicine teacher (for example at the University of Douala) | Douala | An independent qualified reviewer for all entries | To find | Existence not confirmed on a page opened |
| 13 | Autorité de Protection des Données à Caractère Personnel | To find | Formalities for an app that sends analytics data to Google outside Cameroon | To find; a lawyer's article says a separate text creates and organises it | [CIO Mag, 2026-02-05](https://cio-mag.com/?p=59861) |

Found on an official page: offices 2, 6, 8, 10 and 11. To find: offices 1, 3, 4, 5, 7, 9, 12 and 13.

**Outreach log** (filled by stories [[MBS-122]], [[MBS-138]] and [[MBS-139]]):

| Date | Office | How (letter, visit, call, email) | Asked | Answer |
| --- | --- | --- | --- | --- |
| | | | | |

## I. Firebase and Kotlin Multiplatform facts

Read on 2026-11-13 for MBS-ADR-003, 007, 008 and 009.

| Fact | Source |
| --- | --- |
| Building for iOS needs a Mac with Xcode; the quickstart ties only iOS to macOS, and describes creating and running the other targets from IntelliJ IDEA or Android Studio on Windows | [JetBrains: Kotlin Multiplatform quickstart](https://kotlinlang.org/docs/multiplatform/quickstart.html) |
| Firebase has no official Kotlin Multiplatform SDK: the feature request opened on 2023-04-27 shows 1,293 votes and no reply from the Firebase team | [Firebase feature request](https://firebase.uservoice.com/forums/948424-general/suggestions/46591717-support-kotlin-multiplatform) |
| GitLive firebase-kotlin-sdk: community library by volunteers, Apache-2.0, version 2.7.0, wraps the official SDKs for Android, iOS, JS and JVM. Coverage of each official API according to its README: Crashlytics 88 %, Remote Config 49 %, Performance 35 %, Analytics 16 %, Cloud Messaging 5 %. On iOS the Firebase frameworks must be linked by the app | [GitLive repository](https://github.com/GitLiveApp/firebase-kotlin-sdk) |
| Touchlab CrashKiOS (Apache-2.0; version 0.8.6 in its documentation) makes Kotlin crashes on iOS readable in Crashlytics. Setup: Crashlytics working on each platform first; a start-up call; Kotlin/Native caching disabled for iOS targets; a linker plugin when the shared framework is dynamic; an Xcode script uploading the Kotlin framework's symbols | [CrashKiOS documentation](https://crashkios.touchlab.co/docs/crashlytics) |
| No-cost Spark plan: Analytics, Cloud Messaging, App Distribution, Performance Monitoring and In-App Messaging at no cost; Crashlytics free for mobile apps; Remote Config capped at 100,000 fetch requests per day per project; App Check at no cost within quotas; Firestore 1 GiB stored, 50,000 reads and 20,000 writes per day; Cloud Storage not available on Spark | [Firebase pricing](https://firebase.google.com/pricing) |
| Crashlytics processes installation UUIDs, Firebase installation IDs, crash traces and device details, kept 90 days. Remote Config and Cloud Messaging use Firebase installation IDs. Performance Monitoring uses installation IDs and IP addresses. App Distribution holds testers' names, emails and device identifiers. Google acts as processor and the developer as controller; these services are global, so data may be processed in any Google facility. Google Analytics is under separate terms and is not detailed on that page | [Firebase privacy and security](https://firebase.google.com/support/privacy) |
| For Google Play's Data safety form: Crashlytics collects crash stack traces, app state, device metadata and an installation ID; Remote Config collects country, language, time zone, platform and OS version and app identifiers; data is encrypted in transit | [Firebase: Play data disclosure](https://firebase.google.com/docs/android/play-data-disclosure) |
| Analytics collection can be disabled by default in the app's configuration and enabled at run time after consent; collection of the advertising identifier and ad-personalisation signals can be switched off (the page opened showed the Apple-platform settings) | [Firebase: Configure Analytics data collection](https://firebase.google.com/docs/analytics/configure-data-collection) |
| Crashlytics supports opt-in reporting: automatic collection disabled, enabled from code | [Firebase: Customize crash reports](https://firebase.google.com/docs/crashlytics/customize-crash-reports) |
| Remote Config: in-app default values, fetched values cached on the device, the app controls when they take effect; confidential data must not be stored in it because users can read the values | [Firebase Remote Config](https://firebase.google.com/docs/remote-config) |
| kotlinx.serialization: JSON is stable; CBOR, ProtoBuf and Properties are experimental | [kotlinx.serialization formats](https://github.com/Kotlin/kotlinx.serialization/blob/master/docs/formats.md) |
| YAML libraries for Kotlin: kaml fully supports only the JVM, and its repository was archived on 2025-11-30; yamlkt (version 0.13.0) describes itself as alpha | [kaml](https://github.com/charleskorn/kaml), [yamlkt](https://github.com/Him188/yamlkt) |
| Cameroon, law n° 2024/017 of 23 December 2024 on personal data: applies to data of people established, residing or in transit in Cameroon; compliance deadline 23 June 2026 (Article 73); transfers abroad are regulated (Article 32); the authority is to be organised by a separate text. **Secondary source** (a lawyer's tribune) | [CIO Mag, 2026-02-05](https://cio-mag.com/?p=59861) |
| Same law, as reported by a law-firm site: consent must be explicit, free, informed, specific, revocable and obtained before collection; hosting data abroad needs an equivalent level of protection and prior authorisation from the regulator; fines and prison terms exist. **Secondary source**; the page shows no year | [Droit Médias Finance](https://droitmediasfinance.com/index.php/actualites/droit-tech-fintech/1297-cameroun-la-loi-sur-la-protection-des-donnees-a-caractere-personnel-entre-en-vigueur-ce-23-juin-2026) |

Not confirmed: the text of the law itself was not read; the default data set of Firebase Analytics on Android (the page read described Apple-platform settings and the privacy page defers to Google Analytics terms); whether the Firebase pricing page will read the same on launch day.

## Sources
All pages read on 2026-11-13. Rows in section B come from the first pass (search-result excerpts); everything else was opened and read in the planning session unless marked "headline only".

- [Africanews: Cameroon's Traveler app developers want to improve road safety in Africa](https://www.africanews.com/2017/01/24/cameroon-s-traveler-app-developers-want-to-improve-road-safety-in-africa/)
- [We Are Tech Africa: Sipoh](https://www.wearetech.africa/fr/fils/solutions/cameroun-sipoh-permet-d-envoyer-des-signaux-de-detresse-a-la-police-en-cas-de-danger)
- [Google Play: SOS Cameroon](https://play.google.com/store/apps/details?id=com.sosbycaasitech.cameroon&hl=en)
- [App Store: Premiers Secours - IFRC](https://apps.apple.com/ch/app/premiers-secours-ifrc/id1312876691?l=fr-FR)
- [237online: L'association EmerGa lance une application de secours enrichie issue de FABA](https://www.237online.com/lassociation-emerga-lance-une-application-de-secours-enrichie-issue-de-faba/)
- [AIMF: Guide méthodologique urgence Cameroun (PDF)](https://cdn.aimf.asso.fr/wp-content/uploads/2022/02/guide_methodologique_urgence_cameroun.pdf)
- [Cameroon Tribune: « Nous mettons l'accent sur la prévention »](https://cameroon-tribune.cm/article.html/79611/fr.html/details_2)
- [Camer.be: Catastrophe : la défaillance de la protection civile](https://www.camer.be/81888/11:1/cameroun-catastrophe-la-defaillance-de-la-protection-civile-cameroon.html)
- [Camer.be: 2ème région militaire : 564 incendies déclarés de janvier à juillet 2015](https://www.camer.be/amp/43764/11:1/societe) (headline only)
- [WHO: Copyright and licensing of WHO publications](https://www.who.int/about/policies/publishing/copyright)
- [PrepareCenter: FAQ, Programme d'Application Universelle des Premiers Secours (PDF)](https://preparecenter.org/sites/default/files/programme_dapplication_universelle_faqs.pdf)
- [Government of Canada: Embassies and consulates, Cameroon](https://travel.gc.ca/assistance/embassies-consulates/cameroon)
- [Cameroon Tribune: Corps national de sapeurs-pompiers : premier secours (2020-05-18)](https://cameroon-tribune.cm/article.html/32515/fr.html/details_2)
- [Ecomatin: Covid-19 : le 1510 à nouveau opérationnel](https://ecomatin.net/covid-19-le-1510-a-nouveau-operationnel)
- [ITU: Cameroon national numbering plan, communication of 2014-10-06 (PDF)](https://www.itu.int/dms_pub/itu-t/oth/02/02/T02020000240001PDFF.pdf)
- [Hello Travel: Cameroon safety guide](https://www.travelwithhello.com/blog/cameroon-safety-travel-guide) and [Intelligent Protection: Cameroon country brief](https://www.intelligent-protection.co.uk/cameroon-country-brief.html) (first pass)
- [ReliefWeb: UNICEF Cameroon Humanitarian Flash Update No. 3, floods in the Far North (2024-09-25)](https://reliefweb.int/report/cameroon/unicef-cameroon-humanitarian-flash-update-no-3-floods-far-north-25-september-2024)
- [ReliefWeb: Cameroon: Floods - Jul 2023](https://reliefweb.int/disaster/fl-2023-000135-cmr)
- [WHO Africa: Le Cameroun valide son Plan national de lutte contre le choléra (2025-09-15)](https://www.afro.who.int/node/22301)
- [Google Play Console Help: Get started with Play Console](https://support.google.com/googleplay/android-developer/answer/6112435) and [App testing requirements for new personal developer accounts](https://support.google.com/googleplay/android-developer/answer/14151465)
- [Apple Developer Program](https://developer.apple.com/programs/), [Compare memberships](https://developer.apple.com/support/compare-memberships/) and [Fee waivers](https://developer.apple.com/help/account/membership/fee-waivers)
- [JetBrains: Compose Multiplatform 1.8.0 released](https://blog.jetbrains.com/kotlin/2025/05/compose-multiplatform-1-8-0-released-compose-multiplatform-for-ios-is-stable-and-production-ready/)
- [Expo: Pricing](https://expo.dev/pricing)
- Second pass of 2026-11-13 (after Aniki's decisions): every page linked inside sections G, H and I above, read that day unless the table says otherwise

Pages that could not be opened: the UNDRR disaster risk profile for Cameroon, the Global First Aid Reference Centre guidelines page, the Apple enrolment page, and the ART numbering plan in Word format. In the second pass: the MINAT site, the IFRC terms page, the Croix-Rouge française first-aid page, the CDC cholera page, the ReliefWeb terms page, the Firebase pricing-plans documentation page, and the IFRC Cameroon 2026 plan (PDF not readable).

## Open questions
| # | Question | Owner | Needed by |
| --- | --- | --- | --- |
| 1 | Do small local apps of this kind appear when searching Google Play and the App Store from a phone in Cameroon (in French and in English)? Web search found none | Aniki | Before the Brief is approved |
| 2 | Is Traveler still available and maintained? | Aniki | Before the Brief is approved |
| 3 | Does the IFRC First Aid app offer a Cameroon edition (local numbers, Croix-Rouge camerounaise content) when installed in Cameroon? | Aniki (install it and look) | Before content work starts |
| 4 | Do the DPC or the Croix-Rouge camerounaise hold a public safety guide, and will either allow reuse or review our content? | Aniki (contact them) | Before content work starts |
| 5 | Do Google Play and Apple accept a developer account registered in Cameroon, and with which payment card? | Aniki | Before story MBS-131 and MBS-132 |
| 6 | Contact details of the offices marked "to find" in section H (1, 3, 4, 5, 7, 9, 12, 13) | Aniki | Stories MBS-122, MBS-138, MBS-139 |
| 7 | What does the 1510 line answer today, and is there a separate national number for medical emergencies? | Aniki | Story MBS-139 |

## Change log
| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-11-13 | First version, from the web search done when the project was created |
| 0.2 | 2026-11-13 | Planning session: store apps (SOS Cameroon, IFRC First Aid, EmerGa), AIMF guide read in full, content rights, emergency-number status, list of emergencies with sources, store account facts |
| 0.3 | 2026-11-13 | After Aniki's decisions: content source websites (G), offices to approach (H), Firebase and Kotlin Multiplatform facts (I), the official 1510 finding in D1 |
