---
type: backlog
project: "[[Anti-Theft App]]"
created: 2026-10-29
tags: [anti-theft, backlog]
---
# Anti-Theft App - Backlog

One table per phase, in shipping order. To move a feature, cut its row into another phase's table; update Status as you go (Planned, In progress, Shipped, Dropped). IDs keep their area letter: D detection, E evidence, A alerts, R remote, T anti-tamper, L app lock, I AI, S social, X platforms, M monetization. Back to [[Anti-Theft App]] · [[Anti-Theft App - Research]].

## P1a Launch · Jan to Apr 2027 · 12 features

The first Play Store release: catch a failed unlock, photograph it, and get the evidence off the phone reliably. Nothing else.

| ID | Feature | What it does | Effort | Impact | Depends on | Flags | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| D1 | Failed PIN/pattern/password | Fires after N wrong attempts (configurable 1 to 5) | L | H | | Policy | Planned |
| E1 | Silent front-camera photo | No shutter sound, no flash, no preview, works over the lock screen | L | H | D1 | | Planned |
| E2 | GPS + timestamp on every event | Location, accuracy, time zone | M | H | | | Planned |
| A1 | Instant cloud upload | Photo + metadata uploaded as soon as captured | M | H | E1 | | Planned |
| A2 | Offline queue with retry | Stores and resends when network returns | M | H | A1 | Local | Planned |
| A3 | Email alert | Photo + map link to owner's email | S | H | A1 | | Planned |
| A17 | French and English | App UI and alerts bilingual from day one | S | M | | Local | Planned |
| T1 | Uninstall protection | PIN required to deactivate Device Admin | S | H | D1 | Policy | Planned |
| T2 | Auto-start on boot | Re-arms after restart | S | H | | | Planned |
| T3 | Battery-optimization guide | OEM-specific setup screens (Tecno, Infinix, Itel, Xiaomi, Samsung) | M | H | | Local | Planned |
| T4 | Health check screen | Red/green for every permission and service | M | H | | | Planned |
| T15 | Crash monitoring | Crashlytics + silent self-repair | S | M | | | Planned |

## P1b Polish · May to Jun 2027 · 7 features

The first few updates: trust, onboarding and the feedback loop, shipped one per release.

| ID | Feature | What it does | Effort | Impact | Depends on | Flags | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| D5 | SIM change / SIM removal | Alert with new number and carrier | M | H | A1 | Local | Planned |
| E3 | Event metadata | Attempt count, battery, Wi‑Fi SSID, cell ID, network type | S | M | E2 | | Planned |
| E14 | Encrypted local vault | Evidence encrypted at rest, hidden from gallery | M | M | E1 | | Planned |
| T5 | Self-test button | Simulates a failed unlock to prove it works | S | H | D1 | | Planned |
| T7 | App PIN / biometric lock | Settings protected from snoopers | S | M | | | Planned |
| M12 | Onboarding + tutorials | Short setup videos in French and English | M | H | A17 | | Planned |
| M14 | Analytics + feedback widget | In-app feedback and feature voting | S | H | | | Planned |

## P2 Retention · Jul to Dec 2027 · 49 features

The biggest phase and the one most likely to spill into 2028: high-impact rows come first, so work top-down and push the rest back at each quarterly re-rank. The web dashboard (A9) unlocks most remote features, so it goes first.

| ID | Feature | What it does | Effort | Impact | Depends on | Flags | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A9 | Web dashboard | Events, photos, map, device status from any browser | L | H | A1 | | Planned |
| M2 | Pro subscription | Video, history trail, remote photo, unlimited storage | M | H | A9 | | Planned |
| M1 | Free tier | Failed-PIN photo, email alert, 7-day history | S | H | M2 | | Planned |
| R1 | Remote locate | Current GPS on demand | M | H | A9 | | Planned |
| R2 | Remote alarm | Max-volume siren even on silent | S | H | A9 | | Planned |
| R3 | Lock-screen message | "This phone is stolen, call +237…" | S | H | A9 | Local | Planned |
| R9 | SMS commands | #LOCATE, #ALARM, #LOCK + secret code from any phone | M | H | | Local, Policy | Planned |
| A5 | SMS alert fallback | Text with location when there's no data | M | H | | Local, Policy | Planned |
| A6 | Trusted contacts | Up to 3 people get the alert too | S | H | A3 | | Planned |
| A12 | Low-battery last location | Sends final location before the phone dies | S | H | E2 | | Planned |
| D17 | Owner mistake filter | Ignores a failed attempt followed by a correct unlock within seconds | S | H | D1 | | Planned |
| E4 | Burst mode | 3 to 5 shots, keep the sharpest | S | H | E1 | | Planned |
| E15 | Evidence report PDF | One-tap police report: photos, map, timeline, IMEI | M | H | E2 | Local | Planned |
| T6 | Watchdog | Detects if the service was killed and restarts it | M | H | T2 | | Planned |
| T16 | Low-resource mode | Runs on 2 GB RAM / Android Go devices | M | H | | Local | Planned |
| L1 | App lock | PIN/biometric on chosen apps | L | H | | Policy | Planned |
| L3 | Mobile Money shield | Extra lock + capture on MoMo, Orange Money, bank apps | M | H | L1 | Local, Pro | Planned |
| D2 | Threshold per trigger | Different thresholds for photo, alarm, alert | S | M | D1 | | Planned |
| D6 | Power-off attempt detection | Detect power menu while locked; capture first | L | M | D1 | Policy | Planned |
| D7 | Reboot / safe-mode detection | Log and alert on unexpected restarts | S | M | T2 | | Planned |
| D8 | Pocket / bag removal | Proximity + motion while armed | M | M | | | Planned |
| D9 | Charger unplug alarm | Alarm if unplugged while armed | S | M | | | Planned |
| D10 | Motion alarm | Any movement of a phone left on a table | S | M | | | Planned |
| D11 | Airplane mode toggle while locked | Treated as a theft signal | S | M | | | Planned |
| D12 | Wi‑Fi / data off while locked | Queue evidence, retry, escalate to SMS | S | M | A2, A5 | Local | Planned |
| D16 | Trusted Wi‑Fi / Bluetooth relax mode | Fewer triggers at home or near your watch/car | S | M | | | Planned |
| D20 | App-open trigger | Capture when someone else opens a protected app | M | M | L1 | | Planned |
| E5 | Best-face picker | Keeps the clearest face from a burst | S | M | E4, I1 | | Planned |
| E6 | Rear camera shot | Surroundings and place context | S | M | E1 | | Planned |
| E7 | Short video clip | 3 to 10 seconds front camera | M | M | E1 | Pro | Planned |
| E17 | Address lookup | GPS to street/neighbourhood name | S | M | E2 | | Planned |
| E18 | Watermark option | Date/location stamped on the photo | S | L | E2 | | Planned |
| A4 | Push to a second device | Alert on your other phone/tablet | M | M | A9 | | Planned |
| A7 | Telegram bot alerts | Photos straight into a Telegram chat | S | M | A1 | | Planned |
| A11 | Location history trail | Map of where the phone travelled after theft | M | M | A9 | Pro | Planned |
| A14 | Data-saver mode | Compressed photos on 2G/3G | S | M | A1 | Local | Planned |
| A15 | Notification digest | Daily or weekly summary instead of instant pings | S | L | | | Planned |
| A18 | Evidence retention settings | Auto-delete after 30/90/365 days | S | M | A1 | | Planned |
| R4 | Remote lock | Force lock with a new PIN | M | M | T1 | Policy | Planned |
| R12 | Remote device info | Battery, network, SIM, IMEI, last unlock | S | M | A9 | | Planned |
| R15 | Command history + confirmations | Each command shows delivered / executed | S | M | A9 | | Planned |
| T13 | Re-install detection | Same account on a new install picks up history | S | M | A1 | | Planned |
| T14 | Factory-reset survival notes | Guide users to enable Google FRP alongside the app | S | M | | | Planned |
| L2 | Snooper capture on app lock | Photo when someone fails the app lock | S | M | L1 | | Planned |
| I1 | Face detection | Discard shots with no face | M | M | E1 | | Planned |
| S8 | Referral program | Free Pro month for each friend invited | M | M | M2 | | Planned |
| M6 | Rewarded ads | Watch an ad to unlock a Pro feature for 24 h | M | M | M2 | | Planned |
| M13 | Store listing localisation | French, English, then Swahili, Portuguese, Arabic | S | M | | | Planned |
| M15 | Public roadmap page | Users vote on the next feature from this backlog | S | L | | | Planned |

## P3 Stand out · 2028 · 41 features

What competitors don't do well: owner face recognition, snatch detection, and Mobile Money protection and payments for the local market.

| ID | Feature | What it does | Effort | Impact | Depends on | Flags | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| I2 | Owner recognition | Enrol your face on-device; never alert on yourself | L | H | I1 | Pro | Planned |
| D4 | Unknown face after successful unlock | Flags strangers who know your PIN | M | H | I2 | Pro | Planned |
| D14 | Snatch detection | Grab-and-run acceleration pattern triggers alarm + capture | M | H | | Local | Planned |
| R7 | Remote wipe | Factory reset as last resort | M | H | T1 | Policy | Planned |
| R10 | Lost mode | Lock + message + tracking every N minutes | M | H | R1, R3, R4 | | Planned |
| R14 | Block Mobile Money apps remotely | Blocks MoMo/Orange Money app launch | M | H | L3, A9 | Local, Pro | Planned |
| M3 | Pay with MTN MoMo / Orange Money | Local payment, not just Google Play billing | M | H | M2 | Local | Planned |
| M4 | Weekly / monthly micro-plans | Small amounts that fit local spending habits | S | H | M3 | Local | Planned |
| E13 | Tamper-proof evidence | Hash + signed timestamp so photos hold up for police | M | H | E15 | Pro, Local | Planned |
| A10 | Live location page | Shareable link for police or a friend | M | H | A9 | | Planned |
| A8 | WhatsApp alerts | Via WhatsApp Business API | M | H | A1 | Local | Planned |
| X4 | iOS companion app | View alerts and control Android devices (no protection on iOS) | L | M | A9 | | Planned |
| D3 | Failed biometric detection | Wrong fingerprint/face where the OS exposes it | M | M | D1 | | Planned |
| D13 | Geofence exit | Phone leaves home/office zone while armed | M | M | E2 | Policy | Planned |
| D15 | Unusual hour unlock | Unlock at a time you never use the phone | S | L | | | Planned |
| D18 | Panic gesture | Press power 5x or shake to trigger SOS mode | M | M | | | Planned |
| E8 | Audio clip | 10 to 30 seconds ambient audio | S | M | E1 | Pro, Policy | Planned |
| E9 | Low-light enhancement | Brighten night captures; screen flash optional | M | M | E1 | | Planned |
| E10 | Post-unlock activity log | Which apps an intruder opened after unlocking | M | M | D4 | Pro, Policy | Planned |
| A13 | Google Drive / Dropbox backup | Evidence copied to user's own storage | M | L | A1 | | Planned |
| A16 | Alert escalation | No reaction in X minutes: notify contacts, raise frequency | S | M | A6 | | Planned |
| R5 | Remote photo / video | Capture on demand from both cameras | M | M | A9, E7 | Pro | Planned |
| R13 | Voice message to thief | Play a recorded message through the speaker | S | L | A9 | | Planned |
| T8 | Disguised icon & name | Looks like Calculator, Notes, etc. | S | M | | Pro, Policy | Planned |
| T10 | Notification hiding | Minimal or disguised foreground notification | S | M | | Policy | Planned |
| L5 | Gallery vault | Hide private photos/videos in the encrypted vault | M | M | E14 | Pro | Planned |
| L7 | Guest mode | Hand phone to a friend; only selected apps open | M | M | L1 | | Planned |
| L9 | Fake crash screen | Locked app shows "App has stopped" to snoopers | S | M | L1 | | Planned |
| L10 | Time-based locks | Lock apps only at work hours or at night | S | L | L1 | | Planned |
| L13 | Lock new apps automatically | Prompt to protect any newly installed app | S | L | L1 | | Planned |
| I3 | Repeat-intruder grouping | "This person tried 4 times this month" | M | M | I2 | Pro | Planned |
| I5 | Risk score per event | Time, place, attempts, movement into low/high | M | M | D2 | | Planned |
| I7 | Smart arming | Auto-arm when you leave home or the phone is idle | M | M | D16 | | Planned |
| I8 | Natural-language event summary | "Someone tried 3 PINs at 14:02 in Akwa" | S | L | E17 | | Planned |
| S3 | Help a friend find their phone | Log in from your app to locate theirs | M | M | A9 | | Planned |
| S7 | Safety tips feed | Short tips on phone safety (FR/EN) | S | L | | Local | Planned |
| S10 | Police-ready contact export | Local police station numbers + report template | S | M | E15 | Local | Planned |
| X1 | Android tablets | Same app, tablet layouts | S | L | | | Planned |
| X3 | Bluetooth separation alert | Phone and watch/earbuds/car disconnect = alert | M | M | | | Planned |
| X6 | Progressive web dashboard | Installable dashboard on any device | S | M | A9 | | Planned |
| M5 | Lifetime licence | One-time purchase option | S | M | M2 | | Planned |

## P4 Ecosystem · 2029 to 2030 · 26 features

One install becomes many: families, businesses, a stolen-phone registry and wearables, all on the same backend.

| ID | Feature | What it does | Effort | Impact | Depends on | Flags | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S1 | Family group | Protect up to 5 phones from one account | M | H | A9, M2 | Pro | Planned |
| S2 | Family map | All family phones on one map | M | H | S1 | Pro | Planned |
| S4 | Stolen device registry | Users report an IMEI as stolen | L | H | A9 | Local | Planned |
| S5 | IMEI checker for buyers | Free public check before buying a used phone | M | H | S4 | Local | Planned |
| M7 | Business / fleet plan | Companies protect staff phones (agents, riders) | L | H | S1 | Pro | Planned |
| M8 | Admin console for fleets | Device list, alerts, remote lock per employee | L | H | M7 | | Planned |
| M9 | Phone retailer partnership | Pre-install or bundle with phones sold in shops | M | H | | Local | Planned |
| X2 | Wear OS companion | Watch buzzes when the phone leaves you; alarm from wrist | L | M | X3 | Pro | Planned |
| X9 | Public API / webhooks | Events to home automation or business systems | M | M | A9 | Pro | Planned |
| E11 | Post-unlock screenshots | Periodic screenshots during an intruder session | M | M | E10 | Pro, Policy | Planned |
| E16 | Nearby devices snapshot | Wi‑Fi networks and Bluetooth devices around the phone | S | L | E3 | | Planned |
| R6 | Remote audio listen | Record surroundings for X seconds | M | M | R5 | Pro, Policy | Planned |
| R8 | Selective wipe | Delete only photos, contacts or app data | M | M | R7 | Pro | Planned |
| R11 | Remote data backup | Pull contacts/photos to cloud before wiping | L | M | A13 | Pro | Planned |
| T9 | Hidden icon + dialer code | Open via a secret dialer code | M | M | T8 | Policy | Planned |
| T11 | Block settings access while locked | Stops quick-settings airplane toggle | L | M | | Policy | Planned |
| L4 | USSD protection | Guard Mobile Money USSD flows when someone else holds the phone | L | M | L3 | Local, Policy | Planned |
| L6 | Notification privacy | Hide previews when an unknown face is looking | M | M | I2 | | Planned |
| L8 | Kids mode | Lock a child into games; capture on exit attempts | M | M | L7 | | Planned |
| L12 | Privacy report | Which apps used camera/mic/location this week | M | L | | | Planned |
| I4 | Known-people labels | Tag faces: "Brother", "Colleague" | M | M | I3 | Pro | Planned |
| I6 | Theft vs. snoop classifier | Different response for a curious friend vs. a thief | L | M | I5 | | Planned |
| I9 | Photo enhancement | Deblur/upscale the intruder face | M | L | I1 | Pro | Planned |
| I11 | Anomaly learning | Learns your unlock habits, flags outliers | L | M | I5 | | Planned |
| S9 | Recovery stories | Users share how they got their phone back | S | L | | | Planned |
| S11 | Elderly / parent mode | Simplified UI to protect a parent's phone remotely | M | M | S1 | | Planned |

## P5 Moonshots · 2030+ · 12 features

Research-heavy or policy-sensitive ideas: some may need a separate sideload build or partners rather than the Play Store app.

| ID | Feature | What it does | Effort | Impact | Depends on | Flags | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| M10 | Insurance partnership | Discounts with phone insurers for protected devices | M | H | E13 | Local | Planned |
| M11 | Telecom bundle | Sold through carrier data bundles | M | H | M3 | Local | Planned |
| S6 | Theft hotspot map | Anonymised heatmap of reported thefts by neighbourhood | M | M | S4 | Local | Planned |
| D19 | Duress PIN | A second PIN that unlocks a decoy and silently alerts | L | M | D1 | Policy | Planned |
| T12 | Fake shutdown | Screen goes black but tracking continues | L | M | D6 | Policy | Planned |
| E12 | Typed-PIN capture | Records the wrong PIN entered | M | L | D1 | Policy | Planned |
| L11 | Shoulder-surf alert | Detects a second face behind you | M | L | I1 | Pro | Planned |
| I10 | Voice command | "Hey app, arm" | M | L | | | Planned |
| I12 | Scam call / SMS shield | Warns on known fraud patterns targeting Mobile Money | L | M | | Local, Policy | Planned |
| X5 | Windows / macOS laptop agent | Intruder photo on failed laptop login | L | M | A9 | Pro | Planned |
| X7 | Bluetooth tag support | Pair with cheap BLE tags for bags/keys | L | L | X3 | | Planned |
| X8 | Android Auto alerts | Show alerts on the car display | M | L | A4 | | Planned |
