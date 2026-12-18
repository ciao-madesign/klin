# Roadmap

Durations are not guaranteed. Mobile and Tor must never delay the desktop V1.

- **Phase 0 – Study and validation (2–4 weeks):** Firefox customisation study, uBlock Origin and WebExtensions tests, traffic/energy baseline, Ollama check. Output: prototype and final base decision.
- **Phase 1 – Standard browser:** UI, tabs/workspaces, bookmarks, dashboard, Privacy Engine, Extension Manager, Security Manager, local data. Also, from `PROPOSALS.md`: connections page (P8, step 3 switches), self-test (P7), lookalike warning (P14), honest private window (P22, as an extension), photo-metadata warning and removal (P6, P6+), expiring permissions (P23), DoH choice at first start (P4), privacy levels (P29), collection-attempt log (P30), charter (P36), presentation page (P37), password manager setup (P39).
- **Phase 2 – Low impact:** Traffic Engine, tab suspension, traffic monitor, carbon monitor, saving mode.
- **Phase 3 – Automation and AI:** Automation Engine, Ollama assistant, semantic search, Search Intelligence V2, Data Footprint Manager, including dormant accounts (P25), alias registry (P26), "Find me" (P27); "New identity" (P24, after containers P1); privacy check-up (P28); routing and exclusion rules (P32, P33) with the one-command own-VPN switch (P40); optional download scan (P41); source quality and ethics lists (P34, P35, with Search Intelligence V2); identity rotation (P31).
- **Klin Independent Services (P42):** an extension, included and on from the first start. First release (hub + catalogue import) is built (`extensions/independent-services`); service transparency, federation and the local assistant follow Phases 3–4. Fediverse integration (P43) follows the first release: federated card fields, WebFinger and links on the user's action, one-instance exploration. See `proposals/klin-independent-services.md`.
- **N4S – Not 4 Sale (P45):** an extension in `extensions/n4s` (no Firefox patch). Step 0 under way: the value table, every number sourced. Then the bench prototype, then the extension with record-only by default and its card in Klin's dashboard, next to Greenweb ("what your browsing costs in energy" and "what the data you give away is worth"). The ask-first mode makes requests wait: that cost is measured and stated. To test: whether it runs on Firefox for Android (mobile step one). Proposal: `docs/proposals/n4s.md`.
- **N4S Box (P46):** separate project with its own repository (`ciao-madesign/n4s`), optional, never required by Klin. Covers what the browser cannot see: phone apps, iPhone, smart TVs, assistants (only *to whom* data goes; the kinds are deduced). Under the pillars of `QUALITY.md` it must have an installation with no technical skill, a measured delay in the traffic path and immediate bypass on fault. Buying a board is a barrier to access, so it stays optional. Proposal: `docs/proposals/n4s-box.md`.
- **Phase 4 – Tor mode.** It is the base of the "Maximum" level (P29, formerly "Anonymous") and of routing rules (P32).
- **Phase 5 – Mobile** (never delays the desktop V1; for many people the phone is the only computer, so it weighs on the accessibility pillar of `QUALITY.md`):
  1. **Android, step one:** Klin's extensions (connections, self-test, lookalike warning, Greenweb) installed on Firefox for Android. No app of our own and nothing new to maintain; Klin's preferences do not apply by themselves as on the desktop.
  2. **Android, step two:** a Klin app built on GeckoView with the configuration inside. Large work, updated with every Firefox release; only if step one is not enough.
  3. **iOS: evaluation only.** Apple makes browsers use its own engine (WebKit), so it would not be Klin on Firefox. To verify against current Apple rules and Mozilla's plans before anything is promised; it is stated plainly until then. Coverage of iOS and phone apps comes from N4S Box (P46), at network level.
  4. Local sync. Open for the owner: whether Android step one moves earlier than Phase 5.

Every phase is judged on accessibility, speed and appearance (`QUALITY.md`). Phase 1 adds the list of minimum requirements and tested systems, offline install, data import and export, a keyboard and screen reader test, and the speed comparison with stock Firefox.

**Own build (ADR 0012):** Phase 1 interface work starts as a prototype on stock Firefox; before the first public release Klin switches to its own build from Mozilla's source (few patches, automated, security releases followed within days), if the conditions of ADR 0012 hold. A full fork stays excluded.

Modes (P48): chosen with one click in Phase 1 (minimalist, reading, privacy, productivity base), energy saving in Phase 2, rules set by the user in Phase 3. No adaptation learnt from behaviour.

Search Intelligence V1 (domain filtering, sponsored results, duplicates, rules, original/modified view) ships with Phase 1–2.
Note: AI is "Core" in the spec but scheduled in Phase 3; the roadmap wins.

The full list of proposals, their status and the reasons behind each decision is in `PROPOSALS.md`. Already done in Phase 0 because they are configuration only: P0, P2, P5, P16a, P21 (see `config/prefs/klin.js`), plus working first versions of P7, P8 and P14.
