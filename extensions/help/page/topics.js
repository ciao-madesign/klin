// Help links of the browser (Firefox's "Learn more") arrive as page/index.html#<slug of the old help page>.
// The slug is matched to a Klin topic by keyword; with no match, all topics stay visible. No network, no tracking.
"use strict";
const KEYWORDS = {"tracking": ["track", "fingerprint", "cryptomin", "social", "protection", "privacy"], "cookies": ["cookie", "storage"], "levels": ["level"], "connections": ["connection", "proxy", "dns", "tls", "certificate", "network"], "passwords": ["password", "login", "sync", "backup", "profile", "history", "bookmark"], "broken": ["broken", "not-working", "problem", "troubleshoot", "blocked"]};
function show() {
  const slug = decodeURIComponent(location.hash.slice(1)).toLowerCase();
  const topics = [...document.querySelectorAll(".topic")];
  const hit = Object.keys(KEYWORDS).find((id) => id === slug || KEYWORDS[id].some((k) => slug.includes(k)));
  topics.forEach((t) => { t.hidden = !!hit && t.id !== hit; });
  document.getElementById("all").hidden = !hit;
}
window.addEventListener("hashchange", show);
show();
