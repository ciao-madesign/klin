# Roadmap

State on 11 Dec 2026. Durations are not guaranteed. Mobile and Tor must never delay the desktop V1. Details per item: `STATUS.md` (what is built and tested), `PROPOSALS.md` (P numbers, reasons), `adr/` (decisions). Legend: **Done** = built and tested on Firefox 160.0 headless, not yet in a shippable package; **Next** = chosen order; **Later** = not started.

## Where the project is
Phase 0 is finished in practice: the base is decided (Firefox/Gecko, ADR 0001; Chromium set aside, ADR 0011) and about 20 extensions and the base config are built. **There is no installable Klin yet**: no build, no package, no own interface. The work now moves to Phase 1, starting with the identity.

## Phase 0 – Study and validation: closed
Done: Firefox customisation study, uBlock Origin and WebExtensions tests, storage benchmark (ADR 0003), Ollama check, signing route (ADR 0010), Greenweb bundled by the build (ADR 0004).
Open leftovers, not blocking: traffic/energy baseline against stock Firefox (tools ready, measurement not done); per-site CPU/RAM privileged API; Tor client choice (C tor vs Arti).

## Phase 1 – Standard browser (current)
**1. Native identity (ADR 0011, accepted 11 Dec 2026; `proposals/native-identity.md`) – Next, first.** Order: scanner baseline on stock Firefox, level A (name, icons, installer, process, title bar, Mozilla links off), level B (strings, `about:` and error pages, crash/update screens), then level C (own interface, with the UI below). **Progress 11 Dec 2026:** level A scripts and level B (en-US text) done and tested on Linux; the whole package chain (`make-test-package.py --use-dir`) ran on Linux: strings, rename to `klin`, prefs, bookmarks, visible-text scan 0 not allowed. Windows package built and run by the owner on 16 Dec 2026 (download, unpack, `klin.exe`, icon, title, dark locked, no prompts): ok. `help`, `theme`, `newtab` signed by the owner and pinned (release `extensions-0.2`, 16 Dec 2026); next: rebuild the Windows package and check start page, engine row, theme and help on screen, then level C. Stage 1 (theme, new tab, no onboarding) is done.

**2. First installable package – Next.** Build scripts (`build/`) that fetch Firefox, apply `config/`, `branding/`, `extensions/` and produce a Windows test package; owner reviews it on a real machine. Not done: no full package exists (STATUS, section 4).

**3. Own interface (level C) – Later in Phase 1.** Tabs and toolbar, vertical tabs and workspaces (P1, containers), Klin settings page (replaces `about:preferences`; needed by the privacy levels), dashboard (P28 check-up), Extension Manager, Security Manager. Each patch needs an ADR.

**Done (first versions):** base config (P0, P2, P3 weaker form, P5, P16a, P21); connections page steps 1–2 (P8); self-test (P7); lookalike warning (P14); photo privacy (P6, P6+); honest private window (P22); collection log (P30); presentation page (P37); privacy levels Standard/Advanced (P29, ADR 0007, real-site breakage not verified); alias registry (P26) and mail gateway guide (P44); username check (P38); first-start search choice; Independent Services first release (P42, catalogue list empty: licences not confirmed).

**Still to do in Phase 1:** connections page step 3 (live switches, needs privileged code and an ADR); expiring permissions (P23); DoH choice screen (P4, ADR 0005: built but hidden until the sentences are checked against primary sources and it is wired to DoH); password manager setup (P39); charter approval (P36, draft in `CHARTER.md`); style follow-ups (Italian read-through, logo PNGs; the theme switch is dropped: dark is locked, owner 16 Dec 2026); ADR for Advanced level and for the privileged time-zone helper; EU suspended-media list (domain table unverified, not offered).

## Phase 2 – Low impact (Later)
Traffic Engine, tab suspension, traffic monitor, carbon monitor (Greenweb is bundled; Klin's own monitor not built), saving mode, adaptive eco-mode (P9), media caps (P10, P11). Search Intelligence V1 ships in Phase 1–2.

## Phase 3 – Automation and AI (Later)
Automation Engine, Ollama assistant, semantic search, Search Intelligence V2, Data Footprint Manager with dormant accounts (P25), "Find me" (P27); "New identity" (P24, after containers P1); privacy check-up (P28); routing and exclusion rules (P32, P33) with the one-command own-VPN switch (P40, ADR 0009); optional download scan (P41); source quality and ethics lists (P34, P35); identity rotation (P31). AI is "Core" in the spec but scheduled here; the roadmap wins.

## Side projects
- **Klin Independent Services (P42, P43):** first release built. Next: licence check of candidate catalogues (needs open internet), then service transparency, federation and local assistant (Phases 3–4); Fediverse (P43) after the first release. Trust rule for signed catalogues needs an ADR before phase 4 of KIS.
- **N4S – Not 4 Sale (P45), proposed 11 Dec 2026:** step 0 in progress (value table: 18 values, 16 sourced, 2 still `to_verify`; checker and methodology page in `extensions/n4s`). Nothing else built. Goes into Phase 3, with the Data Footprint Manager, after step 0 is closed and the owner confirms the open points.
- **N4S Box (P46):** separate repository (`github.com/ciao-madesign/n4s`); outside Klin's phases. Proposal only.
- **Geographic Traffic Controller:** system level, deferred; P32 in the browser comes first (ADR 0006).

## Phase 4 – Tor mode (Later)
Base of the "Maximum" level (P29) and of routing rules (P32). Separate module, isolated profile, own test cycle.

## Phase 5 – Mobile (Later)
Android (GeckoView), local sync, iOS evaluation.

## Decisions taken by the owner (11 Dec 2026)
- The energy/traffic baseline against stock Firefox is done **after** the first package, on the real Klin, not before.
- The first test package is **Windows only**; Linux and macOS later.
- N4S default is **record only, let the data through**; "ask first" is a switch (P45, point 8 confirmed).
- Help is **inside the browser, no network**: "Learn more" and help links open Klin's own pages shipped with the package, never `support.mozilla.org` and never a Klin website. Built (11 Dec 2026): `extensions/help` and the help prefs, tested on Linux; signed and pinned 16 Dec 2026; still to do: owner review of the text.
- Extensions: Klin uses the **Mozilla add-ons catalog** (`addons.mozilla.org`) for search and install. Listed in the connections page as "Add-on search" (user action only; no recommendations fetched by themselves).

## Decisions still waiting for the owner
Review of the Italian text; charter approval (P36). (Theme switch dropped: dark is locked.)

- Next (paused 16 Dec 2026): finish signing the 6 remaining extensions (daily Mozilla limit), upload to `extensions-0.2`, pin all, rebuild the package (`Klin-test8`) and check on screen.

- Done 17 Dec 2026: all extensions signed and pinned (`extensions-0.2`). Next: rebuild `Klin-test8` on Windows and check on screen (first tab, slogan, links, icons, theme, help, restart), then level C.
- Done 17 Dec 2026: `newtab` 0.1.4 (second-start fix) signed and pinned. Next: `Klin-test9` on Windows, check the second and third start, connections chip, help, restart.
- Done 17 Dec 2026: first Windows test package (`Klin-test9`) checked on screen: all fine. Next: energy and traffic baseline, Klin's own update path (before giving Klin to anyone), then level C.
- 17 Dec 2026: baseline tool can measure the real Klin package (`--variant package`). Next: owner runs stock and package on Windows, then compare.
- Done 21 Dec 2026: first baseline (`docs/BASELINE.md`). Extra video traffic caused by Firefox 160, not Klin; autoplay kept. Next: build Klin on Firefox 161, measure again (CPU too).
- 21 Dec 2026: package script moved to Firefox 161.0, checked on Linux. Next: `Klin-test10` on Windows, check on screen, measure again (traffic and CPU). Fix the two old test failures (cookie-banners pin, private-window temporary install).
- 22 Dec 2026: `Klin-test10` (Firefox 161) checked on screen and measured on Windows. Video gap and higher CPU remain. Next: find which Klin setting makes weather.com and nasa.gov load their video (stock with half of Klin's prefs at a time), then CPU by part (video, uBlock Origin, extensions). Two old test failures still open.
- 22 Dec 2026: video gap explained (weather.com: language of the comparison; nasa.gov: autoplay block re-fetches the blocked video). Next: measure again with the same language on both sides; make a blocked video not download at all (extension first, engine patch at level C); then CPU by part.
- 22 Dec 2026: extension `video-hold` (P47) built and tested on Linux. Measured on the owner's PC 24 Dec (2 sites: video traffic gone, YouTube embed still 1.5 MB). Next: YouTube embeds, full 10-site measurement, owner signs it, pin in the bundle.
- 24 Dec 2026: full measurement with `video-hold`: Klin below stock Firefox on data in all cases (first visit −59%, second −18%, idle −15%), CPU close. Next: owner signs `video-hold`, pin in the bundle; YouTube embeds; CPU on second visits.
- 24 Dec 2026: `video-hold` 0.1.0 signed by the owner and pinned in the bundle (bundle test passes). Next: test package `Klin-test11` on screen; YouTube embeds; CPU on second visits.
- 24 Dec 2026: `video-hold` 0.1.1 holds embedded YouTube players too (test 18/18). Measured: nasa.gov second visit 0.09 MB (was 1.6). Next: owner signs 0.1.1; owner decision on the Widevine download (18 MB from Google per profile); CPU on second visits.
- 24 Dec 2026: DRM only when needed (owner decision): Widevine is fetched only when a site asks and the user agrees (test `acceptance/drm` 5/5). Next: owner signs `video-hold` 0.1.1 and `connections` 0.1.5; CPU on second visits.
- 24 Dec 2026: CPU on second visits: cause is the uBlock cookie list that clicks "Accept all" (theguardian.com). Owner decision: list removed (Klin never accepts cookies for the user). Next: owner signs `video-hold` 0.1.1 and `connections` 0.1.5; new test package.
- 21 Dec 2026, owner: problems can come back at every Mozilla release. Plan an automated release-watch and test team (agents for code, infrastructure, systems: check new releases, test Klin on them, report problems, design the update) and an automated DevOps team (development branch per release, switch to production without interrupting the service). Proposal: `proposals/release-automation.md`. Goes with Klin's own update path, before giving Klin to anyone.
