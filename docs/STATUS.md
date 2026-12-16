# Project status and handoff

Read this first, in any new session. It is the single place that says where the project stands, who did what and what is open. Keep it current: update it in the same commit as the work it describes. Last update: 11 Dec 2026 (native identity: ADR 0011 accepted).

## 1. Sessions and branches
State on 11 Dec 2026. **Default branch: `claude/inspiring-mccarthy-prcv1e`** (all earlier branches were merged into it by pull requests 1 to 42). Checked on 11 Dec 2026: every remote branch is contained in it, except two commits, which were merged into `claude/sweet-noether-vzpcbc` (this session's branch): `dazzling-shannon` (search-choice test message) and `n4s-step0e` (pull request 43, N4S survey values). Native identity work (ADR 0011) is on `sweet-noether`. Open: pull request from `sweet-noether` to the default branch, only when the owner asks.
| Branch | What it holds | State |
|---|---|---|
| `inspiring-mccarthy-prcv1e` | Default branch | up to date with all work to PR 42 |
| `brave-ride`, `pensive-archimedes`, `amazing-ritchie`, `zealous-maxwell`, `dazzling-shannon`, `practical-hypatia` | Earlier sessions (style, proposals, benchmarks, greenweb, search choice) | merged; can be deleted by the owner |
| `n4s-box`, `n4s-licence`, `n4s-step0`, `0b`, `0c`, `0d` | N4S sub-project | merged |
| `n4s-step0e` | N4S survey values (PR 43, open) | merged into `sweet-noether` |
| `sweet-noether-vzpcbc` | Native identity (ADR 0011), roadmap rewrite | current |

Note: ADR number 0008 does not exist on any branch (never committed); numbering continues at 0012.

## 2. Where things live
`docs/` specification, architecture, roadmap, principles and audit (`PRINCIPLES.md`), proposals (`PROPOSALS.md`), connections audit (`CONNECTIONS.md`, generated), Phase 0 findings (`PHASE0.md`), decisions (`adr/`), this file. `config/` prefs and policies. `extensions/` one folder per module, each with a README that lists its **limits**. `tests/` acceptance tests and the shared Firefox driver. `build/` pinned third-party components, doc generator. `branding/` empty.

## 3. What is built (all verified in Firefox 160.0, Linux, headless)
| Module | Folder | Proposal | Test |
|---|---|---|---|
| Base config: telemetry, speculation, privacy, fingerprint, advertising and AI off, cookie-notice lists | `config/` | P0, P2, P3, P5, P16a, P21 | `tests/acceptance/self-test`, `cookie-banners` |
| Connections page (what the browser contacts by itself) | `extensions/connections` | P8 | `acceptance/connections` |
| Self-test: what the current site can read | `extensions/self-test` | P7 | `acceptance/self-test` |
| Lookalike-domain warning | `extensions/lookalike` | P14 | `acceptance/lookalike` (+ `unit.js`) |
| Photo privacy (upload and drop; not paste) | `extensions/photo-privacy` | P6, P6+ | `acceptance/photo-privacy` (+ `unit.js`) |
| Honest private window | `extensions/private-window` | P22 | `acceptance/private-window` |
| Collection log (badge and popup, memory only) | `extensions/attempts-log` | P30 | `acceptance/attempts-log` (+ `run-ubo.py`) |
| Presentation page, first start and info button, with the linked Klin and Greenweb page | `extensions/welcome` | P37 | `acceptance/welcome` |
| Klin look: theme and start page / new tab; Firefox onboarding off (stage 1 of the identity, no patch) | `extensions/theme`, `extensions/newtab`, `config/` | owner feedback 14 Nov | `acceptance/newtab` |
| Build step that bundles Greenweb (signed `.xpi`, sha256 checked, in `distribution/extensions`, removable for good) | `build/bundle-third-party.py` | ADR 0004 | `acceptance/bundle` |
| Privacy level (Standard / Advanced; Anonymous waits for Tor) | `extensions/privacy-level` | P29 | `acceptance/privacy-level` |
| Klin Independent Services (hub, catalogue import with preview, profiles; first release) | `extensions/independent-services` | P42 | `acceptance/independent-services` (`run.py`, `run-import.py`, `unit.js`, `unit-catalogue.js`) |
| Mail gateway guide ("Protect your email": service or own domain, 5–6 steps) | `extensions/alias-registry` (`page/guide.html`) + card in `extensions/welcome` | P44 | `acceptance/alias-registry/run-guide.py` |
| Alias registry (which alias went to which site, who leaked it) | `extensions/alias-registry` | P26 | `acceptance/alias-registry` (+ `unit.js`, `run-disposable.py`) |
| Username check: where a username exists (Sherlock site list, pinned) | `extensions/username-check` | P38 | `acceptance/username-check` (+ `unit.js`) |

Not built yet: workspaces/tabs UI, dashboard, Traffic Engine and monitors, Automation, AI, Search Intelligence, Data Footprint, Tor, mobile. Not shippable yet: see section 6.

## 4. Decisions taken (owner, 13 Nov 2026; full text in `PRINCIPLES.md`)
Standard is the default level; privacy comes first, then low impact, then security; ethics and source lists are third-party public lists used as published, chosen by the user, labelled and never hidden (Klin does not curate them); decoy traffic is opt-in and off by default; Safe Browsing stays on, explained and switchable; Firefox's own AI stays off; the honest private window is an extension (no patch). Earlier: OCSP off, DoH chosen by the user at first start with an optional preselected default (ADR 0005), a Mozilla-signed pre-installed extension model (ADR 0004). Greenweb 0.1.0 was signed (unlisted) and released on 14 Nov 2026; pinned in `build/third-party.json` with its sha256 checked against the release asset. Bundled by `build/bundle-third-party.py` (14 Nov 2026): the script checks the hash and copies the `.xpi` to `distribution/extensions/`; checked on Firefox 160.0 (installed in a new profile, signature accepted, can be switched off, removed, and stays removed after a restart). A `normal_installed` policy entry was tried and rejected: it reinstalls the extension at every start. Not tested: a Klin update after the user removed it, and a full Klin package (there is none yet).

**Windows test (owner, 16 Dec 2026):** first run worked (`klin.exe`, welcome page). Fixed from his screenshot: double logo on the start page (the wordmark is now a real "Klin" wordmark), dark by default through prefs (the theme is still unsigned), no pin-to-taskbar prompt, no first-start splash, Klin logo wherever the Firefox one was drawn. To re-check on Windows with the next package.

**Identity (owner, 14 Nov 2026):** after trying the Windows test package the owner found Klin looks like plain Firefox. Decided: stage 1 without patch (theme, start page, icons, no Firefox onboarding), stage 2 a rebranded build (name, icon, title bar) later with its own ADR. Stage 1 is written; `theme` and `newtab` are **not signed yet** (the owner signs them with `build/sign-extensions.py`, which skips the ten already signed). The style session was told (it owns the look).

**Native identity (owner, 11 Dec 2026):** the user must never feel they use Mozilla's or Chrome's browser, even though Gecko stays underneath. Chromium was explored and set aside (ADR 0011, proposed). This is stage 2 of the identity above, widened to the whole visible surface. Plan and checklist: `docs/proposals/native-identity.md`; scanner `tests/acceptance/identity/scan.py`. **Baseline measured 11 Dec 2026 on stock Firefox 160.0 (Linux)**: 34,046 hits in 6,543 text files, of which about 1,300 in strings and pages the user can see (see the README of the test); not yet run on a Windows or Klin package. Placed at the start of Phase 1 (`ROADMAP.md`). ADR 0011 accepted by the owner on 11 Dec 2026.

**Owner decisions, 11 Dec 2026:** baseline measurement after the first package; first package Windows only; N4S default record-only confirmed. See `ROADMAP.md`.

**Home page / search (owner, 14 Nov 2026):** the user chooses a search engine at the first start, it becomes the home page and the address-bar engine and is kept; each option is explained; Klin takes no money from any engine. Candidates are listed in `docs/proposals/search-engines.md`; the owner removed Bing and Yahoo and may prune more. **Home page decided: Klin's own start page (logo and one wide search bar, no connection until a search), separate from the welcome page; at the bottom a short text about Klin and a link to the presentation page (it works through a message to `welcome@klin`, version 0.1.1, to be signed again).** Startpage removed from the engines; Order decided: Ecosia (preselected), Mojeek, DuckDuckGo, Qwant, SearXNG, Google, Brave Search last. **Screen built** (14 Nov 2026, in `extensions/newtab`, tested): first-start choice, kept on the device, used by the start page's search bar; **it does not change the address bar's engine** (no extension API for it; stays Ecosia by policy). SearXNG not offered yet. `newtab` needs a new signature. **DNS check 23 Nov 2026: Mullvad's public DNS ended on 2 Nov 2026 (removed); Quad9 and Cloudflare sentences corrected against their own pages; owner decided: three options, Quad9, Cloudflare, keep the current one (`docs/proposals/dns-resolvers.md`). The step stays hidden only until the choice is wired to DoH.** **First-start flow built as two steps** (search engine, then DNS service; owner chose this form, 23 Nov 2026): the DNS step exists in `extensions/newtab/page/dns.js` but stays hidden (`KLIN_DNS_READY = false`) until its sentences are checked against the primary documents (`docs/proposals/dns-resolvers.md`) and the choice is wired to DoH (ADR 0005); the choice is only stored (`dns`). Test: `tests/acceptance/search-choice/flow.py`.

**EU suspended-media list (14 Nov 2026):** converter and data file written and tested (`tests/acceptance/eu-list`, no Firefox needed); 32 outlets from Annex XV of the consolidated regulation of 24 Jul 2026. The domain table is **unverified** and the list is not offered anywhere yet.

## 5. Open questions
- **Style and tone of Klin: decided and applied on 13 Nov 2026**, see `docs/STYLE.md` and `docs/STYLE-CHANGES.md` (what was done, what remains). Existing screens use the shared style (`extensions/_shared`, copied by `build/sync-shared.py`) and have Italian and English strings. Still open: the owner's read-through of the Italian and the logo PNG exports. Decided in the style session: level names (Standard, Avanzato, Massimo), a light/dark switch and a language switch are not built yet (dark and the browser's language for now), technical readouts are translated.
- Charter (P36): **draft written** in `docs/CHARTER.md`, with the rule for the ethics and source lists: third-party lists, Klin does not curate. The owner approves it and decides the points marked "to confirm". Lists: confirmed again by the owner on 13 Nov 2026 (style session): third-party public lists as published, Klin does not curate or adapt them; any idea of an open review by Klin is only a proposal, not a commitment.
- Geographic Traffic Controller (system level) versus P32 (browser level): answered by ADR 0006 (**accepted**, owner, 13 Nov 2026): P32 first, the system level stays a proposal.
- Privacy levels (P29): **Advanced decided 14 Nov 2026**: Standard plus a fixed time zone, nothing else (measured on Firefox 160.0 with `tests/acceptance/self-test`: `privacy.resistFingerprinting` would also fix screen and window size, touch and canvas; the owner does not want screen and touch hidden). Maximum = the full package plus Tor (Phase 4), still to test. **No test on real sites before release** (owner, 14 Nov 2026): the cost is known and stated on the screen (times on booking and calendar sites can be shifted by one or two hours) and one click goes back to Standard; problems found later are recorded as they come. Still to do for Advanced: the ADR. The pref values are in `docs/PROPOSALS.md` (P29); they are not applied yet because the levels switch does not exist (Phase 1).
- The resolver list for DoH: no default and nothing preselected (decided 13 Nov 2026, ADR 0005). Decided 14 Nov 2026: four options (Quad9, Mullvad DNS, Cloudflare 1.1.1.1, keep the current one), each with an explanation of what it implies; draft in `docs/proposals/dns-resolvers.md`. Still to do before the screen ships: check every sentence about a service against its primary documents (so far only secondary pages and the operators' own blogs were read).
- Languages: Italian and English now, in `_locales` of each extension; more later with human-reviewed machine translation.

- **Klin Independent Services (KIS, P42):** accepted by the owner on 17 Nov 2026 (decisions in `docs/proposals/klin-independent-services.md`). Before the first release offers any catalogue address, the licence of each candidate must be checked (not done). Signature trust rule: ADR before phase 4. Fediverse (P43, part 2 of the same file) accepted the same day, built after the first release: ActivityPub first, links only on the user's action, no social client.

- **N4S – Not 4 Sale (P45), proposed 11 Dec 2026:** a sub-project of Klin, no data market. Owner decisions (same day): only kinds of data stored, simple password encryption, record-only by default with an ask-first switch, sensitive personal data first, Italy/EU values. Proposal in `docs/proposals/n4s.md`; folder `extensions/n4s` holds only a README. Step 0 started 11 Dec 2026: table skeleton, checker and methodology generator in `extensions/n4s`; 18 values, 16 sourced (Duke, CNIL, OECD 2013, Meta, BEUC, ECB rate, Winegar and Sunstein), 2 `to_verify` (noyb, Prince); EDPB broker study read, it has no prices; no European per-record price exists in public sources (Duke broker study, read in full: 0.12 to 0.32 USD per record, add-ons per kind); Meta revenue per user and the survey asking price still `to_verify` (Meta and OECD sites refuse automated access; journal page not yet opened).

- **N4S Box (P46), proposed 11 Dec 2026:** home network spin-off of N4S, a two-port board as a bridge between router and devices. Owner decisions (same day): full mode (in the path of the traffic), record only by default, protection mode with one switch, immediate bypass (fail-open plus a mechanical A/B switch), never a weakness of the network or an obstacle to browsing. Code in a separate repository, `github.com/ciao-madesign/n4s` (Box only; the N4S extension stays in `extensions/n4s`). Proposal in `docs/proposals/n4s-box.md`.

## 6. Pitfalls found (read before changing things)
- **Unsigned extensions cannot be installed permanently in Firefox release.** Every Klin extension must be signed (unlisted, free) or the build must use another route; see ADR 0004. Until then they only run as temporary installs in tests. Update 14 Nov 2026: all Klin extensions are now signed (ADR 0010) and bundled by `build/bundle-third-party.py`; tested on Firefox 160.0 that `onInstalled` fires at the first start (the welcome page opens) and that the `private_browsing` policy grant works for the honest private window.
- Prefs go in `browser/defaults/preferences/`, not `defaults/pref/`.
- Extension pages, `file://` and bare IP addresses are exempt from fingerprinting protection and from uBlock Origin's cosmetic filters: test under a real-looking host name (the tests use a local server as proxy).
- Content scripts: a view over a page's buffer cannot be sliced; arrays made in the extension cannot be passed to a page's function; DataTransfer data set by the extension is unreadable by the page (build the event in `world: "MAIN"`); a script cannot build a paste event with files; a tab's badge is cleared on page commit; record a request synchronously, before its answer can arrive.
- Headless Firefox cannot hold files on the clipboard or take an external drag, and has no WebGL.
- Settings that replace a whole list (uBlock Origin `toOverwrite.filterLists`) must repeat the defaults; re-check on each uBlock Origin update.

## 7. Working rules
English for code and documentation. Config first, then extension, then patch (ADR 0001). No telemetry, no external requests, no accounts; anything that talks to the network needs an ADR. Every user-facing feature states what it does not do. Report what was and was not tested; do not claim more. Commits end with the attribution lines of the session; no pull request unless the owner asks. The owner prefers short, non-technical answers in Italian.

## 8. Set up a test Firefox
```bash
curl -O https://archive.mozilla.org/pub/firefox/releases/160.0/linux-x86_64/en-US/firefox-160.0.tar.xz   # check its SHA-512 against .../releases/160.0/SHA512SUMS
tar xf firefox-160.0.tar.xz && mv firefox klin-ff
mkdir -p klin-ff/browser/defaults/preferences klin-ff/distribution
cp config/prefs/klin.js klin-ff/browser/defaults/preferences/ && cp config/policies/policies.json klin-ff/distribution/
python3 tests/acceptance/self-test/run.py klin-ff        # example
```
Some tests rewrite `distribution/policies.json`: use a copy. Network in the cloud environment: `raw.githubusercontent.com` and `addons.mozilla.org` are reachable, `ublockorigin.github.io` is not.

ADR 0009 (support program for P40 level 2 and P41) is **accepted** (owner, 14 Nov 2026); nothing built yet. Lists: first catalogue is the EU suspended-media list (on by default), Iffy.news and IPFire Violence (off); 1 MB limit; manual updates (`docs/proposals/third-party-lists.md`, section 4).
The pages of `username-check`, `alias-registry` and `privacy-level` are on the shared style and have English and Italian messages (`_locales`), covered by the style check. The Italian is written by the session and still needs the owner's read-through. Errors coming from the mail.tm service ("The service answered 503") stay in English.

## 9. Next steps (suggested order)
00. **Native identity (ADR 0011):** baseline done; level A started; level B (visible text) done for en-US (`build/brand-strings.py`; no default bookmarks; about:mozilla empty; the scan with `--visible` has 0 hits outside the allowlist; Mozilla add-ons catalog kept, decided 11 Dec 2026, listed as "Add-on search" in the connections page), see `tests/acceptance/identity/README.md`: 15 prefs turn off Mozilla promo, report and feedback pages (`config/prefs/klin.js`, test `tests/acceptance/identity/run-prefs.py`, passed on Firefox 160.0 Linux). Help inside the browser: new extension `extensions/help` (6 topics, en/it) plus two prefs that send Firefox's help links to it; test `tests/acceptance/help/run.py` passed on Linux (needs owner signing and a bundle entry before the prefs can ship). Branding script `build/brand-package.py` written: brand strings say Klin, program renamed `klin(.exe)` (test `run-brand.py` passed on Linux; the baseline scan only drops from 34,046 to 34,029 hits, as expected: the rest is level B). Icons made from the logo (`build/make-icons.py`, `branding/icons/`) and put in the package images by the branding script. The .exe icon and version info are set with rcedit on Windows (written, not tested). Still to do for level A: installer, first Windows run; `appinfo.name` stays Firefox, compiled in, help links (owner decision below), update notes. Then level B. 
0. KIS first release (P42) is built (hub and catalogue import, `extensions/independent-services`); licence check of the candidate catalogues attempted on 24 Nov 2026: **no licence could be confirmed and none of the lists is in Klin's format**, so the list of public catalogues stays empty (`proposals/kis-catalogue-sources.md`); needs someone with open internet access to read the licences at the source; written decisions in `docs/proposals/klin-independent-services.md`.
1. Finish the style follow-ups listed in `docs/STYLE-CHANGES.md` (Italian read-through, technical readouts, language switch, logo PNGs).
2. Privacy levels (P29): done in a first form (`extensions/privacy-level`, ADR 0007); next, apply Firefox's own fixed-time-zone protection instead of the in-page approximation (needs a privileged helper), and Maximum with Tor.
3. ~~Signing of the extensions~~ done 14 Nov 2026 (ADR 0010; pre-release `extensions-0.1`, pinned, bundled). Tested in the signed bundle: `onInstalled` and the private-window grant in the signed build.
4. Connections page step 3 (live state and switches; needs privileged code, ADR).
5. Dashboard and workspaces (Phase 1), then Phase 2 monitors.
