# video-hold

Video on click: videos and audio download only when you start them. Pages that start a video by themselves (news sites, background videos) no longer spend your data. Owner request, 22 Dec 2026, after the baseline (`docs/BASELINE.md`): with Klin's autoplay block Firefox still downloaded blocked videos, and fetched them again at every visit.

Status: **v0.1.1, tested in Firefox 161 on Linux. In the package: 0.1.0, signed by Mozilla 24 Dec 2026 (ADR 0010); 0.1.1 (YouTube embeds) not yet signed.**

How it works:
- **Videos set up by the page's scripts** (most sites and players) are held in the page (`main.js`, runs in the page's own context before the page's scripts): the address is kept aside and given to the video only when it is started. Players that feed the video themselves (Media Source) wait for the stream to open, so they download nothing either.
- **Videos written in the page's HTML** load before any script can act: the background (`background.js`) cancels their downloads (requests of type "media") until a video has been started in the tab. A new page in the tab holds them again.
- **Starting a video:** a click on the site's play button (the site calls `play()` during your click) or a click on the video itself. It starts at once, inside your click, because Klin's autoplay setting accepts a start only there. Whether you really clicked is checked by the browser (`navigator.userActivation`) and again by `content.js`, in the extension's own world, which pages cannot reach or fake.
- A page that starts a video by itself gets the same answer as with Firefox's autoplay block ("not allowed").
- Camera and microphone streams are not touched (they download nothing).
- Fully local: no settings, nothing stored except, for the browser session, which tabs you started a video in.

Test: `python3 tests/acceptance/video-hold/run.py FIREFOX_DIR` (local test site; counts which video files the browser really asks for; with ffmpeg it also checks that the started video plays). Passed on Firefox 161.0 Linux, 24 Dec 2026: 18/18 (also an embedded YouTube-like player).

Limits (known, not yet measured on real sites):
- For 2 seconds after each press on a page, downloads of HTML videos are not cancelled, so that the video you start gets its first bytes at once. A video that a page writes into its HTML in that moment (for example a site that changes page without loading a new one, after your click) can download.
- After you start one video in a tab, HTML videos of that page are no longer cancelled; videos set up by script stay held until you start them.
- A page that really wants to bypass this can (for example by taking the video functions from a fresh frame). It is meant for ordinary sites, not for hostile ones.
- Video in `<embed>`/`<object>` and sound made with Web Audio are not covered.
- No per-site setting yet ("always allow video here").
- Measured on the owner's PC (24 Dec 2026, 1 run): nasa.gov and weather.com second visits 1.6 and 0.18 MB instead of 5.9 and 6.3; two tabs idle 0.25 instead of 11.9 MB. An embedded YouTube player still fetched about 1.5 MB per visit (`googlevideo.com`): since 0.1.1 its video fetches inside an embedded frame are held too, until the user presses in the page (youtube.com itself, as top page, is not touched). Measured 24 Dec 2026 on nasa.gov: second visit 0.09 MB instead of 1.6.
