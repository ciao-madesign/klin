# Build

Planned: scripts to fetch the latest upstream Firefox release, apply config, branding and patches, and package.

## Available now
- `bundle-third-party.py FIREFOX_DIR [--cache DIR]` puts the pinned third-party extensions that have `"bundle": true` in `third-party.json` (Greenweb and Klin's own ten extensions) into a Firefox directory. It downloads the signed `.xpi` (build time only, never at run time), stops with an error if its sha256 differs from the pin, copies it unchanged to `distribution/extensions/` and copies `config/policies/policies.json` to `distribution/policies.json` without a Greenweb entry (a policy entry would reinstall it at every start, so the user could not remove it; tested on Firefox 160.0). Test: `tests/acceptance/bundle`.
- `make-test-package.py [OUTPUT_DIR]` makes a test copy of Klin for Windows: official Firefox 160.0 installer (SHA-512 checked, unpacked with `/ExtractDir`, not installed), Klin's prefs and policies, the signed extensions, and `Klin.bat` (own profile folder, runs beside the normal Firefox). The unpack step and the Windows launch are **not tested** (written on Linux; the rest was run with `--use-dir`). A test package, not a release.
- `brand-package.py FIREFOX_DIR` level A branding: brand strings say Klin (window title, About), program renamed to `klin(.exe)`, application.ini. Called by `make-test-package.py`. Test: `tests/acceptance/identity/run-brand.py` (Linux, passed; Windows not tested). Logo and icon images inside the package now come from `branding/icons/` (made by `make-icons.py` from the logo). Not done: installer, and the .exe icon/version info is written but **not tested** (on Windows the script downloads rcedit v2.0.0 at build time only, sha256 pinned, then sets icon and version strings; the pin was computed on download, not from a publisher checksum), `Services.appinfo.name` (compiled in, stays Firefox: also names the profile folder), other strings (level B).
- `make-icons.py` draws `branding/icons/*.png` and `klin.ico` from the logo geometry (Pillow).
- `sync-shared.py`, `gen-connections-doc.py`: see their headers.

Not covered: uBlock Origin is still installed by the policy from addons.mozilla.org ("latest"), not bundled; Klin's own extensions are bundled from the signed `extensions-0.1` release (ADR 0010).
