# Native identity: checklist

Goal: a user never feels they use Mozilla's or Chrome's browser. Decision and reasons: ADR 0011. Method: replace every visible Firefox trace, in the order below. Each row says how it is done and how it is checked.

| # | Area | How | Level | Check |
|---|---|---|---|---|
| 1 | Name, icon, installer, process name (`klin.exe`), title bar, window class | branding + build | A | scan.py on the package; owner looks at taskbar, Alt-Tab, Add/Remove programs |
| 2 | Mozilla links and services (Pocket, accounts, sync promo, what's new, help, feedback) — **partly done**: promo/report/feedback prefs; open: help links (`app.support.baseURL`, "Learn more") — owner decided 11 Dec 2026: local help pages inside the browser, no network, release notes, safe-browsing report pages | policies and prefs | A | `connections` test: no Mozilla host |
| 3 | Onboarding, default-browser prompts, update notes | prefs, own pages | A | done in stage 1 (`newtab`), re-check |
| 4 | Words "Firefox" and "Mozilla" in menus, dialogs, settings | locale strings | B | scan.py on the interface strings |
| 5 | `about:` pages (about, support, config warnings, home, newtab) and network error pages | own pages / redirects | B | scan.py + owner walk-through |
| 6 | Crash reporter, update screen, profile manager, first-run | rename and rebrand | B | owner walk-through on Windows |
| 7 | Toolbar, tabs, menus, vertical tabs, workspaces | patch to browser UI | C | ADR per patch |
| 8 | Klin settings page replacing `about:preferences` (levels, theme, language, DNS) | patch + own page | C | ADR; needed also by P29 levels and the theme switch |
| 9 | Fonts, spacing, cut corners, motion = Klin style | `STYLE.md` | B/C | style test |
| 10 | Sounds, cursors, window controls (Windows, later Linux/macOS) | branding | A/B | owner |

Not changed on purpose: the user agent (Firefox-compatible, invisible), licence texts and code comments.

## Order of work
1. Scanner and allowlist (measure first: it gives the real size of rows 4 to 6).
2. Rows 1 to 3 (level A) in a Windows test package.
3. Rows 4 to 6 (level B).
4. Rows 7 to 8 (level C), together with the Phase 1 UI (tabs, workspaces, settings).

Out of scope: a different engine (see ADR 0011).
