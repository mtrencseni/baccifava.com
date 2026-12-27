// System, light or dark (default: system). The page head sets the theme before the first paint.
(() => {
  const h = document.documentElement, mq = matchMedia("(prefers-color-scheme: dark)"), KEY = "baccifava-theme";
  const apply = (m) => {
    h.dataset.mode = m;
    h.dataset.theme = m === "dark" || (m === "system" && mq.matches) ? "dark" : "light";
    document.querySelectorAll(".theme button").forEach((b) => { const on = b.dataset.mode === m; b.setAttribute("aria-checked", on); b.tabIndex = on ? 0 : -1; });
  };
  const pick = (m) => { try { localStorage.setItem(KEY, m); } catch (e) {} apply(m); };
  document.querySelectorAll(".theme").forEach((g) => {
    const bs = [...g.querySelectorAll("button")];
    bs.forEach((b) => b.addEventListener("click", () => pick(b.dataset.mode)));
    g.addEventListener("keydown", (e) => {
      const d = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[e.key]; if (!d) return;
      e.preventDefault(); const n = bs[(bs.indexOf(document.activeElement) + d + 3) % 3]; n.focus(); n.click();
    });
  });
  mq.addEventListener("change", () => apply(h.dataset.mode));
  addEventListener("storage", (e) => { if (e.key === KEY) apply(e.newValue || "system"); });
  apply(h.dataset.mode || "system");
})();
