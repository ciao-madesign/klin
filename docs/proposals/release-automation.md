# Automated release watch, testing and update (proposal)

Status: **proposed by the owner, 21 Dec 2026**. Not started. To design before Klin is given to anyone.

## Why

Klin is built on Firefox without a fork (ADR 0001). Every Mozilla release can change behaviour under Klin. Seen already: Firefox 160 re-downloads some videos at every visit and 161 does not (`docs/BASELINE.md`); two acceptance tests broke because of Firefox or upstream changes (`cookie-banners`, `private-window`). Also, `DisableAppUpdate` means Klin gets no Firefox security fixes unless Klin itself is rebuilt. So problems can come back at every Mozilla update, and updates cannot wait for someone to notice.

## What the owner asked for

1. **Release watch and test team (automated agents, experts in code, infrastructure and systems).** Periodically:
   - check for new Firefox releases (release channel; ESR to decide);
   - build Klin on the new release and run all tests (acceptance tests, identity scan, branding, prefs, the baseline measurement);
   - point out what broke or changed, with evidence;
   - design the Klin update (changes to prefs, policies, patches, extensions, tests).
2. **DevOps team (automated).** Deploy updated versions without interrupting the service:
   - prepare a development branch for each new release;
   - switch to production at the right moment.

## Constraints already decided (must hold)

- No telemetry and no connection from Klin to Klin's servers for this; the automation runs on the project side (CI or scheduled sessions), never inside users' browsers.
- Firefox downloads are checked against Mozilla's signed SHA512SUMS (key 14F2 6682 D091 6CDD 81E3 7B6D 61B7 B526 D98F 0353), as in `build/make-test-package.py`.
- Mozilla signing keys for Klin's extensions stay with the owner (ADR 0010): agents cannot sign. A release that needs new extension versions waits for the owner.
- Switching to production needs the owner's approval, at least until the process has proved itself.
- Report what was and was not tested.

## Open questions

- Where the agents run (GitHub Actions on a schedule, scheduled Claude sessions, or both) and with which permissions.
- How Klin reaches users' computers: Klin's own update path is not designed yet (needed anyway, see `ROADMAP.md`). "Without interrupting the service" depends on it (download in the background, switch at next start, roll back if the new version fails).
- Windows testing: the Windows package can only be checked on a Windows machine (owner's PC today); a Windows runner is needed for automation.
- Release channel: Firefox release (every 4 weeks) or ESR (fewer changes, slower features).
- Rate of real-site measurements (they take about 80 min and depend on the day's sites).
