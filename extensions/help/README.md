# help

Klin's help pages, inside the browser, no network (owner decision, 11 Dec 2026). Part of native identity level A (ADR 0011).

- Six short topics (tracking, cookies, protection levels, connections, passwords and data, a site that does not work), in English and Italian, in Klin's style.
- Firefox's own "Learn more" and help links are redirected here by two prefs in `config/prefs/klin.js`: `app.support.baseURL` points at this extension's page, and `extensions.webextensions.uuids` pins the extension's address so the link always works. The old help page name arrives after `#` and is matched to a topic by keyword (`page/topics.js`); an unknown name shows every topic.
- The page loads nothing from the internet.

Test: `python3 tests/acceptance/help/run.py FIREFOX_DIR` (5 checks, passed on Firefox 160.0 Linux, headless).

Limits:
- Six topics only; the text is a first draft and needs the owner's review (Italian especially). Firefox has hundreds of help pages: any link not matched shows all topics, not a specific answer.
- Not yet signed or bundled: needs `build/sign-extensions.py` (owner) and an entry in `build/third-party.json`. Until then the help prefs point to an extension that is not in a package, so the "Learn more" buttons would open an empty address. Do not ship the prefs without the bundled extension.
- The pinned address is an ordinary random UUID chosen once; it is not secret.
