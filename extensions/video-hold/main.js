// Video on click: the page side. Runs in the page's own context (manifest "world": "MAIN") before the
// page's scripts, and holds back every video or audio the page sets up by script, so nothing downloads
// until the user starts it. A video is let through when:
//   - the page calls play() while the user is actually interacting (a click on the site's play button), or
//   - the user clicks on the video itself.
// It is let through at once, inside the user's click, because Klin's autoplay setting accepts a start only
// there. The user's activation is checked by the browser (navigator.userActivation), which pages cannot
// fake; content.js then confirms it from its own world before the tab's video downloads are allowed for good.
// Video streams fed by the page (Media Source, used by most video players) are held too: the player
// waits for the stream to open before downloading, and the stream only opens once the video is released.
"use strict";

(() => {
  const M = HTMLMediaElement.prototype;
  const SRC = Object.getOwnPropertyDescriptor(M, "src");
  const SRC_OBJECT = Object.getOwnPropertyDescriptor(M, "srcObject");
  const SET_ATTRIBUTE = Element.prototype.setAttribute;
  const LOAD = M.load, PLAY = M.play;
  const WAIT_MS = 1500;
  const state = new WeakMap(); // element -> what the page asked for while the element was held
  const waiting = new Set();   // elements asking to be released, until content.js answers

  const of = (el) => { let s = state.get(el); if (!s) { s = { released: false, plays: [] }; state.set(el, s); } return s; };
  const held = (el) => !of(el).released;
  const userActive = () => (navigator.userActivation ? navigator.userActivation.isActive : true);
  const refuse = () => new DOMException("Klin holds this video until you start it.", "NotAllowedError");

  function release(el, play) {
    const s = of(el);
    if (s.released) return;
    s.released = true;
    if (play) s.playOnRelease = true;
    if ("srcObject" in s) SRC_OBJECT.set.call(el, s.srcObject);
    else if ("src" in s) SRC.set.call(el, s.src);
    else LOAD.call(el); // a video written in the HTML: its first download was cancelled, start it again
    const plays = s.plays.splice(0);
    if (s.playOnRelease || plays.length) {
      const p = PLAY.call(el);
      for (const [resolve, reject] of plays) p.then(resolve, reject);
      p.catch(() => {});
    }
  }

  // el = null: only ask content.js to allow this tab's video downloads for good (the video is already released)
  function ask(el) {
    window.dispatchEvent(new CustomEvent("klin-video-hold-request"));
    if (!el) return;
    waiting.add(el);
    setTimeout(() => { // no answer: the user did not act; refuse what is waiting
      if (!waiting.delete(el)) return;
      const s = of(el); s.playOnRelease = false;
      for (const [, reject] of s.plays.splice(0)) reject(refuse());
    }, WAIT_MS);
  }

  window.addEventListener("klin-video-hold-go", () => {
    for (const el of [...waiting]) { waiting.delete(el); release(el, false); }
  }, true);

  Object.defineProperty(M, "src", {
    configurable: true, enumerable: SRC.enumerable,
    get() { const s = state.get(this); return s && !s.released && "src" in s ? s.srcResolved : SRC.get.call(this); },
    set(value) {
      if (!held(this)) return SRC.set.call(this, value);
      const s = of(this); s.src = String(value);
      try { s.srcResolved = new URL(s.src, document.baseURI).href; } catch (e) { s.srcResolved = s.src; }
    },
  });

  Object.defineProperty(M, "srcObject", {
    configurable: true, enumerable: SRC_OBJECT.enumerable,
    get() { const s = state.get(this); return s && !s.released && "srcObject" in s ? s.srcObject : SRC_OBJECT.get.call(this); },
    set(value) {
      // camera and microphone streams download nothing: let them through
      if (!held(this) || (typeof MediaStream !== "undefined" && value instanceof MediaStream)) return SRC_OBJECT.set.call(this, value);
      of(this).srcObject = value;
    },
  });

  Element.prototype.setAttribute = function (name, value) {
    if (this instanceof HTMLMediaElement && String(name).toLowerCase() === "src" && held(this)) { this.src = value; return undefined; }
    return SET_ATTRIBUTE.call(this, name, value);
  };

  M.load = function () { if (held(this)) return undefined; return LOAD.call(this); };

  M.play = function () {
    if (!held(this)) return PLAY.call(this);
    if (!userActive()) return Promise.reject(refuse()); // the page starts it by itself: same answer as Firefox's autoplay block
    if (navigator.userActivation) { // the browser vouches for the user's action: start now, inside the click
      release(this, false); ask(null);
      return PLAY.call(this);
    }
    return new Promise((resolve, reject) => { of(this).plays.push([resolve, reject]); ask(this); });
  };

  // a click on the video itself (also under the site's own buttons laid over it) starts it
  window.addEventListener("click", (event) => {
    if (!event.isTrusted) return;
    const el = document.elementsFromPoint(event.clientX, event.clientY).find((x) => x instanceof HTMLMediaElement);
    if (!el || !held(el)) return;
    release(el, true); ask(null);
  }, true);
})();
