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

Consequence: building Klin on Firefox 161 should remove most of the gap. This also needs Klin's own update path (Firefox security fixes), which is open.

## Not measured

- CPU: the first run's CPU numbers are wrong (some negative): processes that closed during a step were dropped from the sum. Fixed in the tool (CPU now counts ended processes too); CPU must be measured again, best with Klin on Firefox 161.
- Energy: Windows gives no energy counter to this tool; CPU time is the indicator.
- Video page scenario and the 30 min idle of the method (`PHASE0.md`): not run.
- The first page of each Klin run includes some uBlock Origin filter-list traffic (seen in the trial).
