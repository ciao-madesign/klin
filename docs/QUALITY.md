# Klin quality pillars: accessibility, speed, appearance

Decided with the project owner on 18 Dec 2026. These three are the product qualities every module is judged on, next to the priority order of `PRINCIPLES.md` (privacy first, then low impact, then security). The owner's definitions, as stated:

- **Accessibility:** anyone can use it, always, with any device, anywhere: no technological barrier (clarified below).
- **Speed:** extreme speed. Find every device that makes it feel fluid, even if only in appearance.
- **Appearance:** it must give the effect of something new and an exceptional experience, without inventing anything.

## 1. Accessibility (access, not interface)
Corrected by the owner on 18 Dec 2026: this is **ease of access for any user on any device, with no technological barrier**. It is not about screens and controls (that is covered by appearance and by the usual interface practice).
- **Any device:** old and weak computers as well as new ones; low memory, slow disks, small screens. Klin states its minimum requirements and tries to lower them.
- **Any system:** Windows, Linux and macOS first, then Android. Where the engine does not allow it (iOS forces its own engine), we say so instead of promising it.
- **Any connection:** a small download, installable offline from a file, updates that can be skipped or delayed, works on slow or metered lines. Klin's own pages never need the network.
- **No barrier to start:** free, no account, no sign-up, no payment, no personal data to download or install. Installing and removing is simple, with no technical knowledge needed.
- **No barrier of language or skill:** several languages, plain wording (`STYLE.md`), sensible defaults that work without any setting.
- **No lock-in:** the user's data leaves in open formats (bookmarks, history, settings) and comes in from other browsers.
- **Assistive tools** (keyboard only, screen reader, magnification, reduced motion) stay supported as part of normal quality, but they are not the definition of this pillar.
- **Honest limit:** "any device" cannot be literal. Firefox itself stops supporting old systems; Klin follows it. For each release we publish the minimum requirements and the systems actually tested.

## 2. Speed
Legitimate devices to make Klin feel fast:
- **Immediate response:** every click shows an effect at once, even if the work ends later.
- **Content first:** screens show their structure while data arrives.
- **Prepare in advance, locally only:** Klin's own pages and data are kept ready. No pre-connection to outside sites: privacy comes first.
- **No useless waiting:** start with the minimum, load the rest afterwards.
- **Rule of honesty:** no fake progress bars, no inflated speed figures. We improve how fast it *feels*; we never mislead about what is real.
- Start-up and page loading no worse than stock Firefox; every module states its cost in time and memory.

## 3. Appearance
- The ingredients are known and proven (workspaces, side tabs, sober motion). The effect comes from the care of the whole, not from inventing new ways to use a browser. References to study: Zen and Floorp for interface and identity.
- One coherent identity (`STYLE.md`); few clean screens; advanced detail collapsed and one click away.
- Care also in the awkward states: errors, first start, no data.
- The distinctive trait is transparency: Klin shows what it does.
- No effect that slows the browser or disturbs someone who asked for reduced motion.

## 4. When they conflict
1. Accessibility comes before everything, appearance included.
2. Privacy comes before speed; the cost is declared.
3. Appearance never justifies a false statement.

## 5. Check for every new module
Fill in when a module is added or changed; keep the answers in the module's README.
| Question | Answer |
|---|---|
| Runs on the minimum hardware and systems we state? Tested on which? | |
| Works offline and on slow or metered connections? Download size? | |
| Needs an account, payment or technical knowledge to use? (must be no) | |
| Data can leave and enter in open formats? | |
| Keyboard alone, screen reader, contrast, reduced motion: tested how? | |
| Cost in start-up time and memory, measured against stock Firefox? | |
| Immediate feedback on each action? Any fake progress or inflated figure? | |
| Follows `STYLE.md`; screenshots updated? | |
| What it does **not** cover (stated on screen and in the README)? | |

## 6. Scope
The pillars and the check apply to every Klin module and to its sub-projects and spin-offs: N4S (P45) and N4S Box (P46) included. For the Box, add: minimum hardware stated, installation with no technical skill, delay in the traffic path measured, bypass on fault tested.

## 7. Not done yet
No list of minimum requirements and tested systems exists yet, no offline install, no import/export of data, no screen reader or keyboard test, no speed comparison against Firefox (a separate session prepares the baseline). Each is a task for Phase 1, with the dashboard and workspaces.
