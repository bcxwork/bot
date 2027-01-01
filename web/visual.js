(() => {
  for (const explorer of document.querySelectorAll("[data-explorer]")) {
    const tabs = [...explorer.querySelectorAll(".viz-tab")];
    const panels = [...explorer.querySelectorAll(".viz-panel")];
    const controls = explorer.querySelector(".viz-controls");
    const prev = explorer.querySelector("[data-prev]");
    const next = explorer.querySelector("[data-next]");
    let active = 0;
    function select(index) {
      active = Math.max(0, Math.min(index, tabs.length - 1));
      tabs.forEach((tab, i) => {
        tab.setAttribute("aria-pressed", String(i === active));
        panels[i].hidden = i !== active;
      });
      explorer.querySelector("[data-position]").textContent = (active + 1) + " of " + tabs.length;
      prev.disabled = active === 0;
      next.disabled = active === tabs.length - 1;
    }
    tabs.forEach((tab, i) => {
      tab.addEventListener("click", () => select(i));
      tab.addEventListener("keydown", event => {
        if (event.key === "ArrowRight" || event.key === "ArrowLeft") {
          event.preventDefault();
          select(i + (event.key === "ArrowRight" ? 1 : -1));
          tabs[active].focus();
        }
      });
    });
    prev.addEventListener("click", () => select(active - 1));
    next.addEventListener("click", () => select(active + 1));
    controls.hidden = false;
    select(0);
  }
  for (const demo of document.querySelectorAll("[data-reliability]")) {
    const p = demo.querySelector("[data-p]"), n = demo.querySelector("[data-n]");
    function update() {
      const result = (Number(p.value) / 100) ** Number(n.value) * 100;
      demo.querySelector("[data-prob]").textContent = p.value + "%";
      demo.querySelector("[data-steps]").textContent = n.value;
      demo.querySelector("[data-result]").textContent = result.toFixed(1) + "%";
      demo.querySelector("[data-bar]").style.width = result + "%";
    }
    p.addEventListener("input", update);
    n.addEventListener("input", update);
    update();
  }
})();
