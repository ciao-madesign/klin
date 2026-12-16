#!/usr/bin/env python3
"""Help extension: Firefox's own help links open Klin's help pages, inside the browser, with no network.

    run.py FIREFOX_DIR

Uses the two help prefs of config/prefs/klin.js. The test starts Firefox with the proxy removed and checks that
the help page makes no request to the network.
"""
import pathlib, re, sys, time
ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "tests/tools"))
from marionette import Firefox

text = (ROOT / "config/prefs/klin.js").read_text()
prefs = {}
for name in ("extensions.webextensions.uuids", "app.support.baseURL"):
    m = re.search(r'^pref\("%s",\s*"((?:[^"\\]|\\.)*)"\)' % re.escape(name), text, re.M)
    prefs[name] = m.group(1).replace('\\"', '"')

fails = []
def check(label, ok, detail=""):
    print(("ok   " if ok else "FAIL ") + label + ("" if ok else " - %s" % (detail,)))
    if not ok: fails.append(label)

with Firefox(sys.argv[1], prefs=prefs) as ff:
    ff.install_addon(ROOT / "extensions/help")
    time.sleep(2)
    before = ff.handles()
    ff.chrome_script("""const done = arguments[arguments.length - 1];
      const w = Services.wm.getMostRecentWindow("navigator:browser");
      w.openHelpLink("cookies-information-websites-store-on-your-computer"); done(true);""")
    ff.switch_to_new_tab(before)
    ff.wait_for("document.readyState === 'complete' && !!document.querySelector('.topic')")
    url = ff.script("return location.href")
    check("help link opens Klin's help page", url.startswith("moz-extension://b80713f6-f760-490f-b0c4-1e4be13ca4af/page/index.html#"), url)
    visible = ff.script("return [...document.querySelectorAll('.topic')].filter(t => !t.hidden).map(t => t.id)")
    check("the cookies topic is the one shown", visible == ["cookies"], visible)
    ff.navigate(url.split("#")[0] + "#something-unknown")
    visible = ff.script("return [...document.querySelectorAll('.topic')].filter(t => !t.hidden).length")
    check("an unknown help link shows every topic", visible == 6, visible)
    external = ff.script("return [...document.querySelectorAll('[src],[href]')].map(e => e.src || e.href).filter(u => /^https?:/.test(u))")
    check("the page loads nothing from the internet", external == [], external)
    h = ff.script("return document.querySelector('.topic h2').textContent")
    ff.navigate(url.split("#")[0] + "?lang=it#cookies")
    time.sleep(1)
    check("Italian text on request", ff.script("return document.querySelector('.topic:not([hidden]) h2').textContent") == "Cookie", h)
sys.exit(1 if fails else 0)
