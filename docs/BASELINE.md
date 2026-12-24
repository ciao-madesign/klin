# Energy and traffic baseline

First measurement: 21 Dec 2026, owner's Windows 10 PC (12 cores, 32 GB), tool `tests/baseline/tools/measure.py`, 10 sites from `tests/baseline/sites.txt`, 3 runs each, median.
Compared: stock Firefox (installed on the PC) and the real Klin package `Klin-test9` (`--variant package`; uBlock Origin 1.78.0 and all Klin extensions active in every run; no page errors).

## Data received (MB, total of the 10 sites)

| | stock Firefox | Klin |
|---|---|---|
| first visit (empty cache) | 119.2 | 50.2 (−58%) |
| second visit (cache) | 5.0 | 10.6 |
| 10 tabs left open for 5 min | 2.3 | 13.6 |

Other hosts contacted per page were fewer with Klin on most sites (for example CNN 34 → 12, ESPN 58 → 25, Ars Technica 21 → 4). Memory with 10 tabs: 1043 MB stock, 979 MB Klin.

## What makes Klin heavier on the second visit and when idle

Almost all of it is video on two sites: weather.com (`v.w-x.co`, 5.1 MB, downloaded again at every visit) and nasa.gov (6.5 MB while the tabs sit open).

Cause found (21 Dec 2026, same PC, weather.com and nasa.gov, short runs): **Firefox 160 itself**, not Klin. Klin-test9 is built on Firefox 160; the stock Firefox on the PC is 161.

| Test (second visit to weather.com) | MB |
|---|---|
| Klin as built (Firefox 160), 2 runs × 4 autoplay settings | 7.3 to 9.5 |
| Klin without uBlock Origin / without attempts-log / without policies / fingerprinting, referrer or tracking protection reverted | 7.3 to 7.8 |
| plain Firefox 160 (same installer, no Klin change at all) | 9.6 |
| Firefox 161 (2 runs) | 0.3 |
| Firefox 161 with Klin's privacy prefs | 0.3 |

So Firefox 160 does not reuse that video from its cache and 161 does; Klin's settings, policies and extensions do not change it. The autoplay setting is not the cause either: across four combinations the total was the same (about 61 MB for three video sites, 2 runs each); the single-run hint of the first check was noise. On nasa.gov allowing muted autoplay saved about 4 MB on the second visit, a small effect.

Consequence expected then: building Klin on Firefox 161 should remove most of the gap. **Not confirmed** by the measurement on 161 below. This also needs Klin's own update path (Firefox security fixes), which is open.

## Second measurement: Klin on Firefox 161 (22 Dec 2026)

Same PC, same 10 sites, 3 runs: stock Firefox 161.0 vs the Klin package `Klin-test10` (Firefox 161.0). Tool with the CPU fix.

| Total, median of runs | stock 161 | Klin 161 |
|---|---|---|
| first visit (empty cache), MB | 81.6 | 51.8 (−37%) |
| second visit (cache), MB | 4.9 | 12.2 |
| 10 tabs left open for 5 min, MB | 2.3 | 14.3 |
| CPU seconds, first visit (sum of pages) | 39.7 | 51.3 |
| CPU seconds, second visit | 24.4 | 38.8 |
| CPU seconds, 5 min idle | 11.5 | 17.8 |
| memory with 10 tabs, MB | 1015 | 1116 |
| other hosts contacted while idle | 108 | 58 |

Klin still downloads less and contacts fewer other hosts on the first visit. The video gap did **not** go away on 161: in all 3 runs Klin fetched the weather.com video (`v.w-x.co`, about 6 MB) on the second visit and again while idle (5.8 MB), and nasa.gov 3.5 to 8.8 MB; stock 161 fetched no video from these two hosts while idle. So Firefox 160 was not the whole cause.

Short checks on the two video sites (1 run, 2 min idle, Klin 161):

| Test | 2nd visit weather.com, MB | idle, MB |
|---|---|---|
| Klin as built | 6.0 | 12.8 (10 tabs) |
| Klin without uBlock Origin | 6.3 | 11.9 |
| Klin with Firefox's autoplay setting (muted video allowed) | 6.0 | 34.6 |

uBlock Origin is not the cause. Allowing autoplay makes it much worse (the weather.com video streams), so Klin's autoplay block helps.

### Causes found (22 Dec 2026, about 20 short runs on the two video sites)

1. **weather.com: language, not Klin.** The owner's installed Firefox is Italian; the Klin package is built from the en-US installer. weather.com serves English visitors a page with a video and Italian visitors a page without it. Found by elimination: Klin with no policies, no extensions and no Klin prefs still loaded the video; Klin's files with the stock root `omni.ja` (which holds the language) did not. Check: Klin as built with page language Italian (`intl.accept_languages`) gave 0.17 MB on the second visit and no video while idle. So this part of the gap is an unfair comparison, not extra consumption.
2. **nasa.gov: Klin's autoplay block.** Stock Firefox with only Klin's two autoplay prefs (`media.autoplay.default=5`, `blocking_policy=2`) fetches the nasa.gov video again on every visit and while the tab is open (5.5 MB); without them, 0. A blocked video is not kept, so it is fetched again. Turning video preloading off (`media.preload.default/auto=0`) does not help. Allowing muted autoplay fixes nasa.gov but makes English weather.com stream (34 MB idle).

Excluded, each tested: uBlock Origin, all 14 Klin extensions, policies, the branding of `browser/omni.ja`, the program name, the measuring tool's package path.

Next: measure again with the same language on both sides; decide how Klin stops a blocked video from downloading at all (owner idea): an extension that stops video loading until the user clicks, or an engine patch (level C).

Klin uses more CPU than stock (about 30 to 60% more in this run); part of it is the video above. To measure again with the same language.

### With the Video on click extension (24 Dec 2026)

Same two sites, Klin-test10 plus `extensions/video-hold` 0.1.0 (`measure.py --add-addon`), 1 run, 2 min idle, compared with Klin as built without uBlock Origin (the closest earlier run of the same length):

| MB | Klin as built | Klin + Video on click |
|---|---|---|
| nasa.gov, first visit | 12.9 | 9.2 |
| weather.com, first visit | 6.4 | 3.5 |
| nasa.gov, second visit | 5.9 | 1.6 |
| weather.com, second visit | 6.3 | 0.18 |
| 2 tabs open for 2 min | 11.9 | 0.25 |

The videos of nasa.gov and weather.com are no longer downloaded. What remains on nasa.gov (1.5 MB on each visit) is an embedded YouTube player (`googlevideo.com`), which fetches a first piece of video by itself inside its frame; to look at. Stock Firefox 161 for comparison (same tool path): 0.34 / 0.34 MB on the second visits, 0.33 MB idle. One run only: the full 10-site measurement with the extension is still to do.

### Full measurement with Video on click (24 Dec 2026)

Owner's PC, 10 sites, 3 runs: Klin-test10 plus `video-hold` 0.1.0, page language Italian (as the owner's Firefox), against stock Firefox 161 measured on 22 Dec (sites change from day to day, so small differences are noise).

| Total, median of runs | stock 161 (22 Dec) | Klin 161 as built (22 Dec) | Klin 161 + Video on click (24 Dec) |
|---|---|---|---|
| first visit, MB | 81.6 | 51.8 | **33.1 (−59%)** |
| second visit, MB | 4.9 | 12.2 | **4.0 (−18%)** |
| 10 tabs open for 5 min, MB | 2.3 | 14.3 | **1.9 (−15%)** |
| CPU s, first visit | 39.7 | 51.3 | 35.1 |
| CPU s, second visit | 24.4 | 38.8 | 28.5 |
| CPU s, 5 min idle | 11.5 | 17.8 | 12.3 |
| memory with 10 tabs, MB | 1015 | 1116 | 999 |
| other hosts while idle | 108 | 58 | 57 |

Klin now uses less data than stock Firefox in all three cases and contacts about half as many other hosts. CPU is close to stock: lower on first visits, about 15% higher on second visits (mostly theguardian.com and nasa.gov), 6% higher when idle. Left: nasa.gov second visit 0.98 MB (the embedded YouTube player); theguardian.com uses more CPU on the second visit (not looked at).

### YouTube embeds held (video-hold 0.1.1, 24 Dec 2026)

Same 2-site run as above (owner's PC, Klin-test10, 1 run), with `video-hold` 0.1.1: nasa.gov second visit **0.09 MB** (0.1.0: 1.6 MB); the embedded YouTube player no longer fetches video. nasa.gov first visit 9.6, weather.com first visit 3.3, idle 0.25 MB: as with 0.1.0.

The weather.com second visit read 18.7 MB, but 18.1 MB of it came from `dl.google.com` (with `update.googleapis.com` and `aus5.mozilla.org`): the browser fetching Google's Widevine module for protected video (Netflix and the like), once per new profile, which happened to fall in that window. Without it weather.com was 0.5 MB. Firefox does the same by default. Owner decision (24 Dec 2026): Klin fetches it only when a site asks for it (`media.eme.enabled` false; the site shows the browser's "enable DRM" bar).

### CPU on second visits: cause found (24 Dec 2026)

Owner's PC, Klin-test10, page language Italian, 2 runs each, theguardian.com/international second visit (CPU s / requests):

| | CPU s | requests |
|---|---|---|
| stock Firefox 161 (same day) | 1.6 | 47 |
| Klin + Video on click 0.1.1 | 4.4 | 74 |
| Klin, uBlock Origin off | 1.45 | 47 |
| Klin without both cookie-notice lists | 1.75 | 47 |
| Klin with only "EasyList – Cookie Notices" (`fanboy-cookiemonster`) | 1.75 | 47 |
| Klin with only "uBlock filters – Cookie Notices" (`ublock-cookies-easylist`) | 4.7 | 73 |

Cause: the uBlock cookie list does not only hide banners; on sites without a reject button it clicks the site's own "Accept all". On theguardian.com for European visitors (`sourcepoint.theguardian.com##+js(trusted-click-element, button[title="Accept all"], …)`), so the page then loads its advertising and tracking: more requests and three times the CPU. In the list of 22 Dec 2026 about 340 of its 906 click rules press an accept-type button (234 press reject or "necessary only"). Klin's docs did not say this. Owner decision (24 Dec 2026): Klin no longer uses that list. nasa.gov: stock Firefox measured the same day used more CPU than Klin (7.0 against 3.5 s; the site now plays its video in Firefox).

## Not measured

- CPU of the first run (21 Dec): wrong (some negative), tool fixed since; measured again on 161 above.
- Energy: Windows gives no energy counter to this tool; CPU time is the indicator.
- Video page scenario and the 30 min idle of the method (`PHASE0.md`): not run.
- The first page of each Klin run includes some uBlock Origin filter-list traffic (seen in the trial).
