#!/usr/bin/env python3
"""DRM on demand acceptance run: with Klin's setting (media.eme.enabled false) the browser does not
download Google's Widevine module by itself; a page that asks for protected video gets the browser's
"enable DRM" bar, and one click enables it.

    run.py FIREFOX_DIR
"""
import http.server, pathlib, sys, threading, time

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "tests/tools"))
from marionette import Firefox

PORT = 8895
PAGE = b"""<!doctype html><p>protected video</p><script>
  window.__r = 'pending';
  navigator.requestMediaKeySystemAccess('com.widevine.alpha', [{initDataTypes: ['cenc'],
    videoCapabilities: [{contentType: 'video/mp4; codecs="avc1.42E01E"'}]}])
    .then(() => window.__r = 'granted', (e) => window.__r = e.name);</script>"""

class Site(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200); self.send_header("Content-Type", "text/html"); self.end_headers(); self.wfile.write(PAGE)
    def log_message(self, *args): pass

failures = []
def check(label, ok, detail=""):
    print(("ok   " if ok else "FAIL ") + label + ("" if ok or not detail else " - " + str(detail)))
    if not ok: failures.append(label)

def klin_pref(name):
    for line in (ROOT / "config/prefs/klin.js").read_text().splitlines():
        if line.startswith('pref("%s",' % name):
            return line.split(",", 1)[1].split(")", 1)[0].strip()

def main(firefox_dir):
    check("Klin's prefs switch DRM off until needed", klin_pref("media.eme.enabled") == "false", klin_pref("media.eme.enabled"))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", PORT), Site)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        with Firefox(firefox_dir, prefs={"media.eme.enabled": False}) as ff:
            hidden = ff.chrome_script("""
                const { GMPUtils } = ChromeUtils.importESModule("resource://gre/modules/GMPUtils.sys.mjs");
                arguments[0](GMPUtils.isPluginHidden({ id: "gmp-widevinecdm", isEME: true }));""")
            check("the Widevine module is not installed or updated by itself", hidden is True, hidden)
            ff.navigate("http://127.0.0.1:%d/" % PORT); time.sleep(2)
            check("a page asking for protected video is refused for now", ff.script("return window.__r") == "NotSupportedError", ff.script("return window.__r"))
            bar = ff.chrome_script("""
                const win = Services.wm.getMostRecentWindow("navigator:browser");
                const box = win.gBrowser.getNotificationBox(win.gBrowser.selectedBrowser);
                const n = box.getNotificationWithValue("drmContentDisabled");
                if (!n) { arguments[0](null); return; }
                const b = [...(n.buttonContainer || n).querySelectorAll("button")].find((x) => !x.classList.contains("close-icon"));
                const label = b ? b.label || b.textContent : null;
                if (b) b.click();
                arguments[0]([label, Services.prefs.getBoolPref("media.eme.enabled")]);""")
            check("the browser shows its 'enable DRM' bar", bar is not None, bar)
            check("one click on it enables DRM", bool(bar) and bar[1] is True, bar)
    finally:
        server.shutdown()
    print("\n%d failure(s)" % len(failures) if failures else "\nall ok")
    sys.exit(1 if failures else 0)

if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
