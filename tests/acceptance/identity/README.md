# Identity: no trace of Firefox or Mozilla (ADR 0011)

```bash
python3 tests/acceptance/identity/scan.py PACKAGE_DIR --allowlist tests/acceptance/identity/allowlist.txt
python3 tests/acceptance/identity/scan.py PACKAGE_DIR --show 200   # full list, to find the real size of the work
```
Run it first on a stock Firefox: the count is the baseline.

**Release rule (changed 11 Dec 2026, level B): `--visible` finds zero hits not in the allowlist.** `--visible` counts only what a person can read: values of strings and text of pages, not keys, comments, code, tags or URLs. The full count (about 34,000, mostly code, identifiers and licence headers) stays informational; it only goes down with level C patches.

```bash
python3 tests/acceptance/identity/scan.py PACKAGE_DIR --allowlist tests/acceptance/identity/allowlist.txt --visible
```
Measured 11 Dec 2026 on Firefox 160.0 (Linux): stock Firefox 186 visible hits in 37 files; after `brand-package.py` 108 hits in 19 files, all in the allowlist with a reason (licences, other Mozilla products, developer pages, a few TODO).

Limits: reads text only, inside folders and archives (`omni.ja`, `.jar`, `.xpi`). It does not read executables or images: window title, icon, process name and installer pages are checked by the owner on a Windows package. A word found is not always visible to the user; the allowlist records each exception and why.

## Baseline: stock Firefox 160.0 (Linux, en-US), measured 11 Dec 2026
Package `firefox-160.0.tar.xz`, SHA-512 checked against the official `SHA512SUMS`.

| What | Result |
|---|---|
| Text files with the words Firefox/Mozilla | 6,543, with 34,046 hits (most are licence headers, comments and URLs in code: not visible) |
| By type | `json` 11,882; `mjs` 8,987; `js` 5,288; `css` 2,091; `svg` 1,658; `ftl` 475; `xhtml` 360; `html` 357; `properties` 70; `ini` 24 |
| Likely visible to the user | `ftl` + `properties` + `xhtml` + `html` + `ini` = about 1,300 hits (about 1,600 with the 532 hits in the en-US locale files counted once) in roughly 200 files |
| Executables and libraries | 14 files, 3,900 hits (informational; names and resources checked by hand) |

Reading: the real work for level B is about 1,300 strings and pages, not 34,000. The rest is code and licence text and goes into the allowlist after a sample check. Not done: the allowlist is still empty, so the run fails by design; no visible-string review was made; Windows files (installer, resources) are not covered by this Linux baseline.
