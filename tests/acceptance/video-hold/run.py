#!/usr/bin/env python3
"""Video on click acceptance run: installs extensions/video-hold in a real Firefox and checks, on a local
test site, which video files the browser really asks the server for.

    run.py FIREFOX_DIR

Firefox gets Klin's autoplay setting (block all). If ffmpeg is installed a real one-second video is served,
so the run also checks that a released video plays; otherwise the video files are dummy bytes and only
the downloads are checked.
"""
import http.server, pathlib, shutil, subprocess, sys, tempfile, threading, time

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "tests/tools"))
from marionette import Firefox

PORT = 8894
BASE = "http://127.0.0.1:%d" % PORT
YT = "http://rr1---sn-klin.googlevideo.com:%d/videoplayback?id=1" % PORT  # resolved to 127.0.0.1 by the pref below
PREFS = {"media.autoplay.default": 5, "media.autoplay.blocking_policy": 2,
         "network.dns.localDomains": "rr1---sn-klin.googlevideo.com"}

PAGES = {
    # a video written in the HTML, as news sites do for background videos
    "/html.html": b'<!doctype html><video id=v src="/a.webm" autoplay muted width=320 height=180></video>',
    # a video set up by script, started by the page itself
    "/js.html": b"""<!doctype html><video id=v width=320 height=180></video><script>
      const v = document.getElementById('v'); window.__play = 'pending';
      v.src = '/b.webm'; v.load(); v.play().then(() => window.__play = 'played', (e) => window.__play = e.name);
      window.__src = v.src;</script>""",
    # a player that feeds the video itself (Media Source), as most video players do
    "/mse.html": b"""<!doctype html><video id=v width=320 height=180></video><button id=b>play</button><script>
      const v = document.getElementById('v'); window.__open = false;
      const ms = new MediaSource(); ms.addEventListener('sourceopen', () => window.__open = true);
      v.src = URL.createObjectURL(ms);
      document.getElementById('b').onclick = () => v.play().catch(() => {});</script>""",
    # the site's own play button
    "/button.html": b"""<!doctype html><video id=v width=320 height=180></video><button id=b>play</button><script>
      const v = document.getElementById('v'); v.src = '/d.webm'; window.__play = 'none';
      document.getElementById('b').onclick = () => v.play().then(() => window.__play = 'played', (e) => window.__play = e.name);
      window.__forge = () => { window.dispatchEvent(new CustomEvent('klin-video-hold-request'));
        document.getElementById('b').dispatchEvent(new MouseEvent('click', {bubbles: true})); v.dispatchEvent(new MouseEvent('click', {bubbles: true})); };
    </script>""",
    # a YouTube-like player embedded in a page: it fetches the video by script from googlevideo.com
    "/embed.html": b'<!doctype html><p>news</p><iframe id=f src="/player.html" width=400 height=200></iframe>',
    "/player.html": ("""<!doctype html><button id=b>play</button><script>
      const get = () => fetch('%s', {mode: 'no-cors'}).catch(() => {});
      get(); document.getElementById('b').onclick = get;</script>""" % YT).encode(),
    # youtube.com itself (top frame): the user came to watch, nothing is held
    "/top.html": ("""<!doctype html><script>fetch('%s', {mode: 'no-cors'}).catch(() => {});</script>""" % YT).encode(),
    # a camera-like stream (no download) must pass through untouched
    "/stream.html": b"""<!doctype html><video id=v></video><canvas id=c width=8 height=8></canvas><script>
      const s = document.getElementById('c').captureStream(); const v = document.getElementById('v');
      v.srcObject = s; window.__same = v.srcObject === s;</script>""",
}

requests = []
VIDEO = b"\x1a\x45\xdf\xa3" + b"\0" * 2000  # dummy WebM header; replaced by a real video if ffmpeg exists


class Site(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        path = self.path.split("?")[0]
        if path == "/videoplayback":
            requests.append(path); self.send_response(200); self.send_header("Content-Length", "4"); self.end_headers(); self.wfile.write(b"data"); return
        if path.endswith(".webm"):
            requests.append(path)
            self.send_response(200); self.send_header("Content-Type", "video/webm"); self.send_header("Content-Length", str(len(VIDEO)))
            self.end_headers(); self.wfile.write(VIDEO); return
        body = PAGES.get(path)
        if body is None:
            self.send_response(404); self.end_headers(); return
        self.send_response(200); self.send_header("Content-Type", "text/html"); self.end_headers(); self.wfile.write(body)
    def log_message(self, *args): pass


failures = []
def check(label, ok, detail=""):
    print(("ok   " if ok else "FAIL ") + label + ("" if ok or not detail else " — " + str(detail)))
    if not ok: failures.append(label)


def asked(path):
    return path in requests


def open_page(ff, path, wait=2.0):
    requests.clear(); ff.navigate(BASE + path); time.sleep(wait)


def click(ff, css):
    el = ff.find(css)
    ff.cmd("WebDriver:ElementClick", {"id": next(iter(el.values()))})


def main(firefox_dir):
    global VIDEO
    real_video = False
    if shutil.which("ffmpeg"):
        tmp = pathlib.Path(tempfile.mkdtemp()) / "v.webm"
        r = subprocess.run(["ffmpeg", "-loglevel", "error", "-f", "lavfi", "-i", "testsrc=size=160x90:rate=10:duration=1",
                            "-c:v", "libvpx", "-b:v", "50k", str(tmp)], capture_output=True)
        if r.returncode == 0 and tmp.exists():
            VIDEO, real_video = tmp.read_bytes(), True
        shutil.rmtree(tmp.parent, ignore_errors=True)
    print("video served: " + ("real one-second WebM" if real_video else "dummy bytes (no ffmpeg): playback not checked"))

    server = http.server.ThreadingHTTPServer(("127.0.0.1", PORT), Site)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        # Without the extension the test site really downloads its videos (otherwise the checks below prove nothing)
        with Firefox(firefox_dir, prefs=PREFS) as ff:
            open_page(ff, "/html.html")
            check("without Klin Video on click: the video in the HTML is downloaded", asked("/a.webm"), requests)
            open_page(ff, "/js.html")
            check("without Klin Video on click: the video set up by script is downloaded", asked("/b.webm"), requests)
            open_page(ff, "/embed.html")
            check("without Klin Video on click: the embedded player fetches its video", asked("/videoplayback"), requests)

        with Firefox(firefox_dir, prefs=PREFS) as ff:
            ff.install_addon(ROOT / "extensions/video-hold")
            time.sleep(1)

            open_page(ff, "/html.html")
            check("video in the HTML: nothing reaches the server", not asked("/a.webm"), requests)

            open_page(ff, "/js.html")
            check("video set up by script and started by the page: nothing reaches the server", not asked("/b.webm"), requests)
            check("the page is told 'not allowed', as with Firefox's autoplay block", ff.script("return window.__play") == "NotAllowedError", ff.script("return window.__play"))
            check("the page still reads the address it set", ff.script("return window.__src") == BASE + "/b.webm", ff.script("return window.__src"))

            open_page(ff, "/mse.html")
            check("player feeding the video itself: the stream does not open", ff.script("return window.__open") is False)

            open_page(ff, "/button.html")
            ff.script("window.__forge()"); time.sleep(2)
            check("page faking a click or a request: nothing reaches the server", not asked("/d.webm"), requests)
            click(ff, "#b"); time.sleep(2)
            check("user clicks the site's play button: the video is downloaded", asked("/d.webm"), requests)
            if real_video:
                check("... and it plays", ff.wait_for("window.__play === 'played'", 5), ff.script("return window.__play"))

            open_page(ff, "/html.html")
            check("new page in the same tab: held again", not asked("/a.webm"), requests)
            click(ff, "#v"); time.sleep(2)
            check("user clicks on the video in the HTML: it is downloaded", asked("/a.webm"), requests)
            if real_video:
                check("... and it plays", ff.wait_for("document.getElementById('v').currentTime > 0", 5))  # 1 s video: may have ended already

            open_page(ff, "/mse.html")
            click(ff, "#b"); time.sleep(1)
            check("player feeding the video itself: opens after the user clicks play", ff.script("return window.__open") is True)

            open_page(ff, "/embed.html")
            check("embedded YouTube-like player: its video fetch does not reach the server", not asked("/videoplayback"), requests)
            ff.cmd("WebDriver:SwitchToFrame", {"element": next(iter(ff.find("#f").values()))})
            click(ff, "#b"); time.sleep(2)
            ff.cmd("WebDriver:SwitchToParentFrame")
            check("user clicks play inside the embedded player: the video is fetched", asked("/videoplayback"), requests)

            open_page(ff, "/top.html")
            check("youtube.com itself (top frame): its video fetch passes", asked("/videoplayback"), requests)

            open_page(ff, "/stream.html", wait=1)
            check("camera-like stream passes through untouched", ff.script("return window.__same") is True)
    finally:
        server.shutdown()

    print("\n%d failure(s)" % len(failures) if failures else "\nall ok")
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
