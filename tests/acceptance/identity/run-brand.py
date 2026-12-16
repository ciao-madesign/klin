#!/usr/bin/env python3
"""Level A branding (build/brand-package.py): on a branded copy, Klin starts under the new program name and
the brand strings say Klin, not Firefox/Mozilla.

    run-brand.py BRANDED_FIREFOX_DIR
"""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "tests/tools"))
from marionette import Firefox

fails = []
def check(label, ok, detail=""):
    print(("ok   " if ok else "FAIL ") + label + ("" if ok else " - %s" % (detail,)))
    if not ok: fails.append(label)

d = sys.argv[1]
exe = "klin.exe" if (pathlib.Path(d) / "klin.exe").exists() else "klin"
with Firefox(d, exe=exe) as ff:
    r = ff.chrome_script("""const done = arguments[arguments.length - 1];
      const b = Services.strings.createBundle("chrome://branding/locale/brand.properties");
      const e = Services.strings.createBundle("chrome://global/locale/appstrings.properties");
      done({err: e.GetStringFromName("fileNotFound"), full: b.GetStringFromName("brandFullName"), short: b.GetStringFromName("brandShortName"),
            name: Services.appinfo.name, vendor: Services.appinfo.vendor});""")
    check("brand full name is Klin", r["full"] == "Klin", r)
    check("brand short name is Klin", r["short"] == "Klin", r)
    check("an error message says Klin (level B)", r["err"].startswith("Klin") and "Firefox" not in r["err"], r["err"])
    r2 = ff.chrome_script("""const done = arguments[arguments.length - 1];
      (async () => {
        const { PlacesUtils } = ChromeUtils.importESModule("resource://gre/modules/PlacesUtils.sys.mjs");
        const found = [];
        for (const g of [PlacesUtils.bookmarks.toolbarGuid, PlacesUtils.bookmarks.menuGuid, PlacesUtils.bookmarks.unfiledGuid]) {
          await PlacesUtils.bookmarks.fetch({ parentGuid: g }, b => found.push(b.title));
        }
        const page = await fetch("about:mozilla").then(r => r.text()).catch(e => "ERR");
        done({ bookmarks: found, page: page });
      })();""")
    check("a new profile has no default bookmarks", r2["bookmarks"] == [], r2["bookmarks"])
    check("about:mozilla is an empty page", "Book of" not in r2["page"] and "<body></body>" in r2["page"], r2["page"][:80])
    r3 = ff.chrome_script("""const done = arguments[arguments.length - 1];
      const w = Services.wm.getMostRecentWindow("navigator:browser");
      done({dark: w.matchMedia("(prefers-color-scheme: dark)").matches, bypass: Services.prefs.getBoolPref("browser.bypassAutoTriggerActions"),
            locked: Services.prefs.prefIsLocked("browser.theme.toolbar-theme") && Services.prefs.prefIsLocked("layout.css.prefers-color-scheme.content-override"),
            onb: Services.prefs.getStringPref("browser.newtabpage.activity-stream.asrouter.providers.onboarding"),
            upd: Services.policies.isAllowed("appUpdate")});""")
    check("dark, locked (no choice)", r3["dark"] and r3["locked"], r3)
    check("no taskbar / default-browser prompts, no onboarding messages", r3["bypass"] and '"enabled":false' in r3["onb"], r3)
    check("no automatic update (it would fetch Mozilla's Firefox over the package)", r3["upd"] is False, r3)
    print("info: appinfo.name=%r vendor=%r (compiled in, level A leaves them; see README)" % (r["name"], r["vendor"]))
sys.exit(1 if fails else 0)
