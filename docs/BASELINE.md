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

Almost all of it is video on two sites: weather.com (`v.w-x.co`, 5.1 MB, downloaded again at every visit) and nasa.gov (6.5 MB while the tabs sit open). Stock Firefox did not download these again.

Check on the same PC (1 run, only these two sites, Klin package): with Klin's autoplay block (`media.autoplay.default` 5, `blocking_policy` 2) the idle tabs downloaded 6.0 MB and nasa.gov's second visit 5.9 MB; with autoplay allowed as in stock Firefox (`--pref media.autoplay.default=1 --pref media.autoplay.blocking_policy=0`) idle was 0.1 MB and nasa.gov's second visit 0 MB, but weather.com's first visit grew from 5.8 to 11.7 MB (the video plays). So blocking all autoplay does not always save data: on some sites the blocked video is fetched again and again. Single run, two sites: a hint, not a result. Decision on the autoplay setting: open (owner).

## Not measured

- CPU: the first run's CPU numbers are wrong (some negative): processes that closed during a step were dropped from the sum. Fixed in the tool (CPU now counts ended processes too); CPU must be measured again.
- Energy: Windows gives no energy counter to this tool; CPU time is the indicator.
- Video page scenario and the 30 min idle of the method (`PHASE0.md`): not run.
- The first page of each Klin run includes some uBlock Origin filter-list traffic (seen in the trial).
