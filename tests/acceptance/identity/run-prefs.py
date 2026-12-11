#!/usr/bin/env python3
"""Level A prefs (ADR 0011): the "Native identity, level A" block of config/prefs/klin.js is accepted by a real
Firefox and reads back with the intended values.

    run-prefs.py FIREFOX_DIR

Note: values are applied as user prefs here; this checks names and values, not that they beat the defaults
inside a package (that is covered by the package scan, scan.py).
"""
import json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "tests/tools"))
from marionette import Firefox

text = (ROOT / "config/prefs/klin.js").read_text()
block = text.split("Native identity, level A", 1)[1]
prefs = {m.group(1): json.loads(m.group(2)) for m in re.finditer(r'^pref\("([^"]+)",\s*(true|false|"[^"]*"|-?\d+)\)', block, re.M)}
print("%d prefs in the level A block" % len(prefs))

fails = []
d = pathlib.Path(sys.argv[1])
exe = "klin.exe" if (d / "klin.exe").exists() else ("klin" if (d / "klin").exists() else None)
with Firefox(sys.argv[1], prefs=prefs, **({"exe": exe} if exe else {})) as ff:
    for name, want in prefs.items():
        got = ff.chrome_script("const done = arguments[arguments.length - 1]; "
                               "const t = Services.prefs.getPrefType(%s); "
                               "done(t === 32 ? Services.prefs.getStringPref(%s) : t === 128 ? Services.prefs.getBoolPref(%s) : t === 64 ? Services.prefs.getIntPref(%s) : null);"
                               % ((json.dumps(name),) * 4))
        ok = got == want
        print(("ok   " if ok else "FAIL ") + name + ("" if ok else " - got %r" % (got,)))
        if not ok: fails.append(name)
sys.exit(1 if fails else 0)
