# Klin quality pillars: accessibility, speed, appearance

Decided with the project owner on 18 Dec 2026. These three are the product qualities every module is judged on, next to the priority order of `PRINCIPLES.md` (privacy first, then low impact, then security). The owner's definitions, as stated:

- **Accessibility:** anyone can use it, always, by any means, anywhere.
- **Speed:** extreme speed. Find every device that makes it feel fluid, even if only in appearance.
- **Appearance:** it must give the effect of something new and an exceptional experience, without inventing anything.

## 1. Accessibility
- **Anyone:** different sight, hearing, movement and attention; different age and skill. Keyboard, screen reader, voice control, magnification, high contrast.
- **Always:** works offline, on a slow connection and on old computers. Klin's own pages never need the network.
- **By any means:** keyboard, mouse, touch, and the system settings (theme, reduced motion, text size).
- **Anywhere:** every planned platform (Windows, Linux, macOS, later Android) and several languages, including right-to-left scripts.
- **Honest limit:** "any means" cannot be guaranteed literally. For each feature we state what was tested, on which tools (for example which screen readers), and what was not.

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
| Usable with the keyboard alone? Tested how? | |
| Screen reader tested? Which? Result? | |
| Contrast and text size checked (WCAG 2.1 AA)? Reduced motion respected? | |
| Works offline and on slow connections? | |
| Cost in start-up time and memory, measured against stock Firefox? | |
| Immediate feedback on each action? Any fake progress or inflated figure? | |
| Follows `STYLE.md`; screenshots updated? | |
| What it does **not** cover (stated on screen and in the README)? | |

## 6. Not done yet
No automated accessibility check exists yet, no screen reader test, no speed comparison against Firefox (a separate session prepares the baseline). Each is a task for Phase 1, with the dashboard and workspaces.
