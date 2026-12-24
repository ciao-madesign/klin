// Video on click: the network side. Media requests (type "media": <video>/<audio> files) are cancelled
// in a tab until the user has started a video in it; a new page in the tab holds them again. Right after
// the user presses on the page (2 s) they pass too, so that a video the user starts gets its first bytes
// before the start is confirmed.
// This is the backstop for videos written in the page's HTML, which load before any script can act.
// Video players that feed the video themselves (Media Source) are held in the page by main.js.
"use strict";

const KEY = "allowedTabs";
const TOUCH_MS = 2000;
const touched = new Map(); // tab id -> time of the user's last press on the page (sent by content.js)
let allowed = null; // Set of tab ids; kept in storage.session so it survives the background page being unloaded

async function load() {
  if (allowed) return allowed;
  const stored = await browser.storage.session.get(KEY);
  allowed = new Set(stored[KEY] || []);
  return allowed;
}
function save() { return browser.storage.session.set({ [KEY]: [...allowed] }); }

const EMBED_VIDEO_URLS = ["*://*.googlevideo.com/videoplayback*"];

// let the request pass right after a press on the page or once the user started a video in the tab
function hold(tabId) {
  if (Date.now() - (touched.get(tabId) || 0) < TOUCH_MS) return undefined;
  if (allowed && allowed.has(tabId)) return undefined; // fast path, no promise
  return load().then((set) => (set.has(tabId) ? undefined : { cancel: true }));
}

browser.webRequest.onBeforeRequest.addListener((details) => {
  if (details.tabId < 0) return undefined;
  if (details.type === "main_frame") {
    // a new page in the tab: hold its videos again (also when the user's click opened it)
    touched.delete(details.tabId);
    return load().then((set) => { if (set.delete(details.tabId)) save(); return undefined; });
  }
  return hold(details.tabId);
}, { urls: ["<all_urls>"], types: ["main_frame", "media"] }, ["blocking"]);

// Video players embedded from YouTube fetch the video by script (not as "media") from googlevideo.com.
// Inside an embedded frame these fetches are held the same way. On youtube.com itself (top frame) nothing
// changes: there the user came to watch.
browser.webRequest.onBeforeRequest.addListener((details) => {
  if (details.tabId < 0 || details.frameId === 0) return undefined;
  return hold(details.tabId);
}, { urls: EMBED_VIDEO_URLS, types: ["xmlhttprequest", "media", "other"] }, ["blocking"]);

browser.runtime.onMessage.addListener((message, sender) => {
  if (!message || !sender.tab) return undefined;
  if (message.type === "video-hold-touch") { touched.set(sender.tab.id, Date.now()); return undefined; }
  if (message.type !== "video-hold-allow") return undefined;
  return load().then((set) => { set.add(sender.tab.id); return save(); }).then(() => true);
});

browser.tabs.onRemoved.addListener((tabId) => {
  touched.delete(tabId);
  load().then((set) => { if (set.delete(tabId)) save(); });
});
