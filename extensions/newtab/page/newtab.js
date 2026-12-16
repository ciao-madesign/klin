// Sends the typed text to the engine the user chose at the first start (kept on this device), or to the browser's default. No history.
document.getElementById("f").addEventListener("submit", async (e) => {
  e.preventDefault();
  const query = document.getElementById("q").value.trim();
  if (!query) return;
  const { engine } = await browser.storage.local.get("engine");     // the user's choice (choose.html); none: the browser's default
  const known = engine && (await browser.search.get()).some((e) => e.name === engine);
  browser.search.search(known ? { query, engine, disposition: "CURRENT_TAB" } : { query, disposition: "CURRENT_TAB" });
});

// The link opens Klin's presentation page, which belongs to another extension (welcome@klin): ask it to show the page.
document.getElementById("more").addEventListener("click", (e) => {
  e.preventDefault();
  browser.runtime.sendMessage("welcome@klin", { type: "show" }).catch(() => {});
});

// The two shortcuts do the same: ask the other Klin extension to open its page.
for (const link of document.querySelectorAll("[data-open]")) {
  link.addEventListener("click", (e) => {
    e.preventDefault();
    browser.runtime.sendMessage(link.dataset.open, { type: "show" }).catch(() => {});
  });
}

// One click on an engine name to change it, right on the start page. The choice is kept on this device (same storage as choose.html).
(async () => {
  const box = document.getElementById("engines");
  const have = new Set((await browser.search.get()).map((e) => e.name));
  const list = (window.KLIN_ENGINES || []).map((e) => e.name).filter((n) => have.has(n));
  const { engine } = await browser.storage.local.get("engine");
  let current = list.includes(engine) ? engine : (await browser.search.get()).find((e) => e.isDefault)?.name;
  const draw = () => {
    box.textContent = "";
    for (const name of list) {
      const b = document.createElement("button");
      b.type = "button"; b.className = "eng"; b.textContent = name;
      b.setAttribute("aria-pressed", String(name === current));
      b.addEventListener("click", async () => { current = name; await browser.storage.local.set({ engine: name }); draw(); document.getElementById("q").focus(); });
      box.append(b);
    }
  };
  draw();
})();
