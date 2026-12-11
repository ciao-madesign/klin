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
    print("info: appinfo.name=%r vendor=%r (compiled in, level A leaves them; see README)" % (r["name"], r["vendor"]))
sys.exit(1 if fails else 0)
