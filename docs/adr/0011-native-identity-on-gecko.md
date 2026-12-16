# ADR 0011 – Native identity on Gecko

Status: accepted (owner, 11 Dec 2026)

## Context
The owner wants users to feel they use a native browser, not Mozilla's or Chrome's with a mask on top. The first Windows test package looked like plain Firefox (STATUS, "Identity", 14 Nov 2026). Stage 1 (theme, start page, no Firefox onboarding, no patch) is done. Stage 2 (rebranded build) was announced "with its own ADR": this is it, widened from name and icon to the whole visible surface.

## Options considered
1. **Switch to Chromium** (patched, or a CEF/Electron shell). Rejected for now: heavy rebase on 4-week releases, a browser shell to write and secure ourselves, MV3 limits uBlock Origin (Privacy Engine weaker), no containers (workspaces), more Google hooks to remove. Gecko is also the only independent engine left.
2. **Stay on Gecko, own the whole visible surface.** Chosen.

## Decision
Klin stays on Gecko (ADR 0001 holds: config, then extension, then patch). The visible surface is replaced in three levels, in this order:
- **A. Branding and configuration** (no code): name, icons, installer, process name, title bar, policies that remove Mozilla links and services.
- **B. Strings and internal pages**: locale strings, `about:` pages, error pages, new tab, welcome, update and crash screens.
- **C. Own interface by patch**: tabs, toolbar, menus, Klin settings page replacing `about:preferences`. Each patch gets its own ADR and a per-release rebase.

The user agent keeps its Firefox-compatible form: it is invisible to the user and changing it breaks sites.

## Rule
"No trace" test: `tests/acceptance/identity/scan.py` counts the words Firefox/Mozilla in a built package and in the visible interface. Allowed leftovers are listed in `tests/acceptance/identity/allowlist.txt` with a reason each (licence texts, code comments, user agent). The count of unlisted hits must be zero before any public release.

## Constraints
- Mozilla's trademark policy forbids the Firefox name and logo in a modified build: the rebrand is also a legal duty. Code is MPL 2.0 and may be modified.
- The owner reviews the result on a real Windows package, not only in headless tests.

## Consequences
- Level C patches are the first real use of `patches/`; each needs an ADR and costs a rebase per upstream release.
- Security updates still follow Firefox releases.
- Chromium is not ruled out for ever: revisit only if Gecko blocks a V1 requirement.
