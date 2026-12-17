// Opens the search engine choice once, when Klin is first installed, and again from the toolbar button.
// Opens no other page and makes no connection.
"use strict";

const PAGE = browser.runtime.getURL("page/choose.html");

async function show() {
  const [open] = await browser.tabs.query({ url: PAGE });
  if (open) {
    await browser.tabs.update(open.id, { active: true });
    await browser.windows.update(open.windowId, { focused: true });
  } else {
    await browser.tabs.create({ url: PAGE });
  }
}

browser.runtime.onInstalled.addListener(async ({ reason }) => {
  if (reason !== "install") return;
  const { engine, offered } = await browser.storage.local.get(["engine", "offered"]);
  if (engine || offered) return;
  await browser.storage.local.set({ offered: true });
  await show();
});

browser.action.onClicked.addListener(show);

// Firefox opens the first tab at start before this extension has taken over the new-tab address, so that tab shows the
// stock page (a reload does not help: it stays stock). At the second start it is not even there yet when this script runs.
// So send every tab that shows the stock page to ours: now, and whenever a tab shows it. An empty new tab loses nothing.
const OURS = browser.runtime.getURL("page/index.html");
const toOurs = (tab) => { if (tab && tab.url === "about:newtab") browser.tabs.update(tab.id, { url: OURS }); };
browser.tabs.onCreated.addListener(toOurs);
browser.tabs.onUpdated.addListener((id, change, tab) => { if (change.url === "about:newtab") toOurs(tab); });
(async () => { for (const t of await browser.tabs.query({})) toOurs(t); })();
