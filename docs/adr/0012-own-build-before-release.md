# ADR 0012 – Prototype on stock Firefox, own build before the first public release

Status: **accepted** (owner, 18 Dec 2026), on condition that the own build proves possible and sustainable (see "Conditions").

## Context
ADR 0001 rules out a full fork of Firefox but allows config, branding, minimal patches and built-in extensions applied on top of upstream by build scripts. ADR 0011 (native identity, accepted 11 Dec 2026, on branch `claude/sweet-noether-vzpcbc`) decides that the whole visible surface becomes Klin, in three levels (branding, strings and pages, own interface by patch), and records that Mozilla's trademark policy forbids the Firefox name and logo in a modified build.

What was not decided: **when** Klin stops shipping Mozilla's own binary with Klin's configuration on top, and starts shipping a browser **built by Klin from Mozilla's source**; and under which conditions that is sustainable for a very small team.

Three paths were compared (owner, 18 Dec 2026):
| | A. Stock Firefox + config + extensions (today) | B. Own build from Mozilla's source, few patches (LibreWolf, Mullvad Browser, Zen model) | C. Full fork (Waterfox model) |
|---|---|---|---|
| Security updates | automatic, from Mozilla | rebuilt by Klin within days of each Firefox release | entirely Klin's |
| Name and look | Firefox with a theme; repackaging a modified binary still raises the trademark issue | Klin, fully | Klin |
| Own interface (workspaces, sidebar, dashboard) | limited to extensions and fragile workarounds | possible | possible |
| Today's blockers (address-bar engine, live switches on the connections page, Firefox's own fixed time zone) | not solvable, or only with workarounds | solvable by small patches | solvable |
| Cost | almost none | build machine or service (hours per build), Windows and macOS code-signing certificates (yearly fee), own update channel | not sustainable |

## Decision
1. **Now, prototype on A.** Phase 1 interface work (workspaces, sidebar, dashboard, modes P48) is prototyped on stock Firefox. Firefox's own autoconfig (privileged script at start-up) may be used **for prototypes only**, never shipped as a public release, because it is fragile and runs with full privileges.
2. **Meanwhile, prepare B.** In this order: a build test (compile Firefox from the release source with Klin's branding, measure time, disk, memory); check Mozilla's trademark policy against what Klin ships; choose between the regular release and ESR (extended support: fewer rebases, new Firefox features arrive later; Tor Browser and Mullvad Browser use ESR); design the automated pipeline and the update channel.
3. **Before the first public release, switch to B**, if the conditions below hold. ADR 0011's levels apply on top of B.
4. **C stays excluded.** Klin does not carry or maintain the Firefox source tree (ADR 0001).

## Conditions (B is adopted only if all hold)
- **Automated:** a new Firefox release (security or regular) triggers build, tests and packaging without manual steps.
- **Security deadline:** a Klin build follows each Firefox security release within a stated number of days (to fix, proposal: 3). If Klin cannot keep it, it says so on its site and in the browser.
- **Few patches:** each patch has its own ADR (ADR 0001); the number of patches and the rebase time per release are recorded in `patches/README.md`.
- **Costs known and accepted** by the owner: build machine or service, signing certificates, hosting of downloads.
- **Update channel** with its own ADR: it is a network connection. Updates are signed; no identifier is sent.
- **Platforms:** the first build covers the platforms already planned for the first package (Windows first, ADR 0011 decisions); Linux and macOS follow with their own signing.

## What this does not do
- It does not make Klin safer by itself: a delayed security update is worse than any missing feature.
- It does not promise a date for the switch: it depends on the build test and on the costs.
- It does not change the order "config, then extension, then patch": an own build makes patches possible, not preferred.

## Build test, first attempt (18 Dec 2026)
Linux, cloud machine (4 cores, 15 GB memory). Firefox 160.0 release source from `archive.mozilla.org` (SHA-512 checked against `SHA512SUMS`), about 0.8 GB download, 4.9 GB unpacked. Branding copied from `browser/branding/unofficial` with the names set to Klin; `--with-app-name=klin`. Needed: clang/LLVM 19 or newer (Ubuntu's clang 18 is refused; clang 20 used), cbindgen 0.29.4 or newer, lld, the GTK 3 and audio development packages; Mozilla's toolchain download (`mach bootstrap`) was not used, because its host is not reachable from the cloud session. **Configure succeeded. The compile itself was stopped by the owner's choice at the start** (to avoid using paid compute in the cloud), so build time, disk and memory are not measured yet. Next attempt: on the owner's computer.

## Consequences
- `ROADMAP.md`: the switch to B is a gate before the first public release; Phase 1 interface work starts as a prototype on A.
- `patches/` gets its first real patches only after the switch, each with an ADR.
- The build test, the trademark check, the release-versus-ESR choice and the update channel are tasks before the switch.
