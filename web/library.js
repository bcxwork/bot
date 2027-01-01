(() => {
  const search = document.getElementById("search");
  const project = document.getElementById("project");
  if (!search || !project) return;
  const cards = Array.from(document.querySelectorAll(".card[data-project]"));
  const count = document.getElementById("count");
  const empty = document.getElementById("no-match");
  const params = new URLSearchParams(location.search);
  const initial = params.get("project");
  if (initial && Array.from(project.options).some(o => o.value === initial)) project.value = initial;
  search.value = params.get("q") || "";
  const normalize = s => s.toLocaleLowerCase().normalize("NFKC");
  function filter() {
    const words = normalize(search.value.trim()).split(/\s+/).filter(Boolean);
    let shown = 0;
    for (const card of cards) {
      const text = normalize(card.dataset.search || "");
      const visible = (!project.value || card.dataset.project === project.value) && words.every(w => text.includes(w));
      card.hidden = !visible;
      if (visible) shown++;
    }
    count.textContent = shown + (shown === 1 ? " report" : " reports");
    empty.hidden = shown !== 0 || cards.length === 0;
    const url = new URL(location.href);
    if (project.value) url.searchParams.set("project", project.value); else url.searchParams.delete("project");
    if (search.value.trim()) url.searchParams.set("q", search.value.trim()); else url.searchParams.delete("q");
    history.replaceState(null, "", url);
  }
  search.addEventListener("input", filter);
  project.addEventListener("change", filter);
  filter();
})();
