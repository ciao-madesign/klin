// Video on click: the judge. Runs in the extension's own (isolated) world, where the page cannot reach.
// It remembers when the user really touched the page (events the browser marks as trusted, which page
// scripts cannot forge). When main.js asks to let video through, it says yes only right after such a
// touch, tells the background to stop cancelling media in this tab, then answers main.js.
// Each press is also reported to the background at once (it comes before the click that starts a video).
"use strict";

(() => {
  const WINDOW_MS = 5000; // same length as Firefox's user activation
  let lastTouch = -Infinity;
  let lastReport = -Infinity;
  const mark = (event) => {
    if (!event.isTrusted) return;
    lastTouch = performance.now();
    if (lastTouch - lastReport > 300) { lastReport = lastTouch; browser.runtime.sendMessage({ type: "video-hold-touch" }).catch(() => {}); }
  };
  for (const type of ["pointerdown", "mousedown", "click", "keydown", "touchstart"]) {
    window.addEventListener(type, mark, true);
  }

  let granted = false;
  window.addEventListener("klin-video-hold-request", (event) => {
    if (granted) { window.dispatchEvent(new CustomEvent("klin-video-hold-go")); return; }
    if (performance.now() - lastTouch > WINDOW_MS) return; // no real user action: the page asked by itself
    browser.runtime.sendMessage({ type: "video-hold-allow" }).then(() => {
      granted = true;
      window.dispatchEvent(new CustomEvent("klin-video-hold-go"));
    }, () => {});
  }, true);
})();
