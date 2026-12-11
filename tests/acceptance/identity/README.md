# Identity: no trace of Firefox or Mozilla (ADR 0011)

```bash
python3 tests/acceptance/identity/scan.py PACKAGE_DIR --allowlist tests/acceptance/identity/allowlist.txt
python3 tests/acceptance/identity/scan.py PACKAGE_DIR --show 200   # full list, to find the real size of the work
```
Run it first on a stock Firefox: the count is the baseline. Release rule: zero hits not in the allowlist.

Limits: reads text only, inside folders and archives (`omni.ja`, `.jar`, `.xpi`). It does not read executables or images: window title, icon, process name and installer pages are checked by the owner on a Windows package. A word found is not always visible to the user; the allowlist records each exception and why.
