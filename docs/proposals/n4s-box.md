# Proposal – N4S Box (home network spin-off of N4S), P46

Status: **proposed by the owner on 11 Dec 2026; shape decided the same day** (see "Owner decisions"). Nothing is built. Code lives in a **separate repository**, [`ciao-madesign/n4s`](https://github.com/ciao-madesign/n4s) (created by the owner on 11 Dec 2026); this file stays in Klin as the origin of the idea and the shared rules.

## What it is, in three lines
A small, cheap device (an Orange Pi / NanoPi class board) placed inside the home network that records **which device sends data to which collector**: phones, apps, smart TVs, voice assistants, consoles, not only the browser. By default it only records; with one switch it asks for consent before data leaves for a new collector. Everything stays in the house, together with the estimated value of what was given away and how to take it back.

In short: a "reverse Pi-hole". Pi-hole stops ads coming in; the Box makes visible, and optionally stops, data going out.

## Owner decisions (11 Dec 2026)
1. **Spin-off of Klin**, under Klin's principles (`PRINCIPLES.md`, `CHARTER.md`), with its own repository for the code. Shares with N4S (P45) the ledger format, the value table and the recipient cards.
2. **Full mode only:** the Box sits physically in the path of the traffic (two network ports, bridge), so it sees every connection, including devices that bypass the home DNS. The DNS-only mode is kept, at most, as a trial or emergency mode.
3. **Record only by default.** The Box must never limit the user experience unless the user asks for it.
4. **Protection mode with one switch:** the Box asks for consent before data leaves for a collector. The way of asking must be simple and must not get in the way of browsing (see "Protection mode").
5. **Immediate bypass** in case of fault or malfunction, usable by anyone.
6. **The Box must not become a weakness of the network nor an obstacle to browsing.**
7. **Only kinds of data are stored**, never values (same as N4S decision 6). Region and currency Italy / EU by default.

## Why a device, if N4S already exists
N4S (P45) lives in the browser and sees **what** is sent (form fields, identifiers), but only from the browser. Most personal data today leaves from elsewhere: phone apps, smart TVs (automatic content recognition), voice assistants, cameras, consoles. Those devices cannot run an extension; the network is the only place where they can be observed.

| | N4S (browser) | N4S Box |
|---|---|---|
| Browser on a computer | ✅ also **what** is sent | only **to whom** |
| Phone apps | ❌ | ✅ |
| Smart TV, assistants, consoles, cameras | ❌ | ✅ |
| Real blocking | ✅ in the browser | ✅ for the whole house |

The two work together: N4S sends what it sees to the Box over the home network (optional, local only), so the Box becomes **the single ledger of the house**.

## The honest limit
Almost all traffic is encrypted (HTTPS). The Box sees **which device** contacts **which host**, **when** and **how much**, not the content. From the host it deduces the company and, from the company's category, the **probable** kinds of data (for example: smart TV → viewing habits; weather app → location; advertising SDK → advertising identifier, device data). These are shown as **"deduced"**, always distinct from **"observed"** (what N4S saw in the browser).

Two further limits to state:
- **Encrypted Client Hello (ECH)** hides the name of the host inside the TLS handshake. Where it is used, the Box falls back to the DNS answer and to the IP address → company mapping, which is less precise.
- **Reading the content** is possible only by opening the traffic (see "Optional: opening the traffic"), only on computers and phones, and many apps refuse it.

## How it works for the user
1. **Installation:** the Box goes between the home router and the rest of the network (see "Hardware and placement"). A first-start page on the local network sets the password and the region.
2. **Record only (default):** every new collector contacted by a device goes into the ledger silently. The dashboard shows per device and per company: kinds of data (observed or deduced), first and last time, volume, estimated value.
3. **Recipient card** (same as N4S): company, role, privacy-policy link, declared retention, how to withdraw consent and ask for erasure, opt-out pages; for devices, a guide to the setting that turns the collection off (for example the "viewing information" setting of a TV). Each field shows its source and date, or "unknown".
4. **Taking back:** a GDPR request (art. 7(3), 15, 17, 21) prepared from the card, ready to send by the user. The Box sends nothing by itself.
5. **Periodic summary** (for example monthly): "This month your devices sent data to N companies; estimated value to them X–Y €". Shown on the dashboard and, if the user wants, as a notification.

## Protection mode: asking without getting in the way
The aim: ask few times, at the right moment, and never block what is needed.

1. **Consent per company, not per connection.** "The TV wants to send what you watch to Example Ltd." One answer, remembered.
2. **Essential services always pass.** Banks, email, operating system updates, the sites and services the user opens directly, content delivery networks. Only **data collectors** (advertising, profiling, analytics, data brokers) are asked about. The classification comes from the company data (shared with N4S, P33) and the user can change it.
3. **First decisions in one go.** After some days in record-only mode, switching to protection shows the list: "In 7 days 23 companies received data: Allow / Deny", with a suggested answer per category. One pass instead of 23 notifications.
4. **New collectors: held and notified.** A collector not seen before is held (its connections are dropped) and a notification offers **Allow always / Only today / Deny**. The notification reaches the phone (local web push or a local notification service on the Box, to choose) and the browser through N4S. Holding a collector rarely breaks a site or an app, because collectors are seldom needed for the service to work.
5. **Escape valve:** **"Pause 10 minutes"** for one device, from the notification or the dashboard, when something stops working. The pause is recorded.
6. **Rules per category (optional):** for example "always deny advertising and profiling", so that questions almost disappear.
7. **No answer = the default the user chose** (deny or allow), never an endless wait.

Switches in the dashboard, for the whole house or per device: **Protection** (on/off), **Ask for new collectors**, **Block known collectors** (Pi-hole style list), **Open the traffic** (off, per device).

## Fail-safe: bypass and robustness
- **Recording never sits in the data path.** In record-only mode packets are forwarded by the Linux kernel bridge; the analysis reads a copy. If the analysis stops or slows down, browsing does not notice; only part of the ledger is lost.
- **Automatic fail-open:** a watchdog checks the analysis and the rules. If they fail, the Box removes every rule and goes back to a plain bridge (a "smart cable").
- **Manual bypass, even with the Box switched off:** a small **mechanical A/B network switch** between router and Box (about 15–25 €; to verify that the chosen model is gigabit). One lever and the router is connected straight to the house. No skills needed. The installation guide shows it with a picture.
- **Power cut or board failure:** without the A/B switch the house would be offline; that is why the switch is part of the recommended kit, not an extra.

## The Box must not become a weakness
- **Invisible from the internet:** it works as a bridge, with no address on the outside and no open ports towards the internet.
- **Dashboard only from the home network**, protected by password. No remote access by default; SSH off by default.
- **Minimal software**, automatic security updates (from the distribution; the update route of the Box's own software needs an ADR in the new repository).
- **Ledger of kinds only**, encrypted with a password (same reasoning as N4S decision 7): whoever steals it finds little.
- **Opening the traffic** is the most delicate part (see below): off by default.
- **Speed:** a board with two gigabit ports (NanoPi R3S / R4S class) is expected to handle connections up to 1 Gbit/s; to measure before any promise. On faster connections the Box would be a bottleneck; the product sheet says so.

## Optional: opening the traffic
To see what an app or a page sends, the Box can act as a local proxy that opens HTTPS, but only for a device where the user installs the Box's certificate.
- Off by default, enabled **device by device**, revocable with one click (the key is then destroyed).
- The key never leaves the Box.
- Apps that refuse it (certificate pinning: banks, many social apps) are detected and excluded automatically, so they keep working.
- Shown with a clear warning: whoever controls the Box can read that device's traffic.
- Needs an ADR in the new repository before it is built.

## Hardware and placement
- **Board:** two gigabit network ports, 2–4 GB of memory, eMMC or a good microSD. Candidates: FriendlyElec NanoPi R3S / R4S, Orange Pi R1 Plus LTS (models and prices to verify; about 40–70 €). Plus the A/B switch, power supply and case. *Note 11 Dec 2026:* first choice for the bench is the NanoPi R3S 1 GB; complete kit about 76 € (board 40 €), a 40 € bench is possible only with recovered parts and without the A/B switch; details in the Box repository, `docs/hardware.md`.
- **Placement:** after the router, before the devices. In many Italian homes the ISP modem is also the Wi-Fi router: devices connected to its Wi-Fi would bypass the Box. Supported setup: ISP modem-router → Box → a Wi-Fi access point (or switch) for the house, with the modem's Wi-Fi turned off. The guide must explain this simply; it is the most likely installation mistake.
- **Software (proposed):** Debian or Armbian, Linux bridge with nftables (bridge family) for the rules, passive reading of DNS answers and TLS host names, traffic classification (for example nDPI, licence to check), SQLite ledger, local web dashboard. Final choices in the new repository.

## What is shared with Klin
| Piece | Source | Use in the Box |
|---|---|---|
| Ledger format | N4S (P45) | Same records, so N4S and the Box merge into one ledger |
| Value table `values.json` and methodology | N4S step 0 (Greenweb format) | Same ranges, sources and reliability; never re-invented in the Box |
| Recipient cards and company data | N4S, P33 | Same cards; the Box adds device guides |
| GDPR requests | Data Footprint Manager (P25, P27) | Same templates |
| Tracker and company lists | to choose | **Licences to check:** some well-known lists (for example DuckDuckGo Tracker Radar) do not allow commercial use |

Klin stays the source of these shared parts; the Box pins a version of them. A change goes to Klin first.

## What it does not do (shown in the dashboard)
- It does not see the content of encrypted traffic, unless the user opens it for a device.
- Kinds of data from the network are **deduced** from who receives them, not observed.
- It does not see what a company stores, combines or sells after receiving the data.
- Values are estimates of what data is worth to others, not money the user can get.
- It cannot guarantee erasure.
- It does not protect devices that do not pass through it (mobile data, the modem's Wi-Fi if left on).
- It sells nothing and sends nothing outside the house.

## Steps (proposed)
0. **Shared parts ready:** N4S step 0 (value table) and the ledger format, in Klin. *Status 11 Dec 2026:* table in `extensions/n4s/data/values.json`, 20 values, all sourced (Duke, CNIL, OECD, Meta, BEUC, ECB rate, Winegar and Sunstein, noyb, Prince); no European per-record price in public sources (the EDPB broker study has none); ledger format not started.
1. **Prototype on the bench:** bridge, fail-open watchdog, measured speed, A/B switch. No ledger yet. *Status 11 Dec 2026:* plan and scripts prepared in the Box repository (`docs/step1-bench-plan.md`, `scripts/`), checked only by dry run; no real board test yet. Nothing in this step touches the browser extension, which stays in `extensions/n4s`.
2. **Ledger, record only:** devices, collectors, deduced kinds, value ranges, dashboard. *Status 11 Dec 2026:* ledger, report and local dashboard written in the Box repository (`docs/step2-ledger-plan.md`) and tested with sample events; traffic capture not yet written. The Box keeps a copy of `values.json`, updated from here.
3. **Recipient cards and taking back:** cards, device guides, GDPR requests.
4. **Protection mode:** the switches, holding new collectors, notifications, pause, rules per category.
5. **Link with N4S:** the browser extension sends its observations to the Box (local only, opt-in).
6. **Opening the traffic** (optional, per device), after its ADR.

## Open points
- Name of the device ("N4S Box" is a working name). Repository: `ciao-madesign/n4s` (decided 11 Dec 2026: Box only; the N4S extension stays in Klin). Licence of the repository: MIT (decided 11 Dec 2026), like the original code of Klin.
- How notifications reach the phone without any outside service (local web push, a local notification server on the Box, or N4S only).
- Default for "no answer" in protection mode: deny or allow.
- List of essential services and the classification of collectors: from which data, with which licence.
- Measured speed and temperature of the chosen board.
- Relation with the Geographic Traffic Controller proposal (deferred by ADR 0006): the Box is a natural place for country rules, but they stay out of scope.

## ADRs to write (in `ciao-madesign/n4s`)
- Update route of the Box's software.
- Opening the traffic (local proxy and certificate).
- Network lookups for recipient cards (same question as N4S, to keep aligned).
