"""Safe, data-driven visual summaries for public report pages."""
from html import escape
import json
from pathlib import Path
from urllib.parse import urlsplit


def e(value):
    return escape(str(value), quote=True)


def link(item):
    url = item.get("url", "")
    parts = urlsplit(url)
    if parts.scheme != "https" or not parts.netloc:
        return ""
    return f'<a class="viz-link" href="{e(url)}">{e(item.get("label", "Source"))} ↗</a>'


def load_visual(source: Path):
    path = source.with_name("visual.json")
    if not path.exists():
        return None
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or not isinstance(data.get("takeaway"), str):
        raise ValueError(f"{path}: expected an object with a takeaway")
    for group in ("explorers", "cards"):
        if not isinstance(data.get(group, []), list):
            raise ValueError(f"{path}: {group} must be a list")
    for group in data.get("explorers", []):
        if not group.get("items") or not isinstance(group["items"], list):
            raise ValueError(f"{path}: explorer needs items")
    return data


# Fixed local SVG symbols; report data cannot supply markup.
ICONS = {
    "sense": '<circle cx="12" cy="12" r="4"/><path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/>',
    "state": '<path d="m3 8 9-5 9 5-9 5-9-5zm0 5 9 5 9-5M3 18l9 5 9-5"/>',
    "reason": '<rect x="8" y="2" width="8" height="6" rx="2"/><rect x="2" y="16" width="8" height="6" rx="2"/><rect x="14" y="16" width="8" height="6" rx="2"/><path d="M12 8v4M6 16v-4h12v4"/>',
    "act": '<path d="M4 21h16M8 21v-5l5-4-3-5 4-4 5 5-4 4 2 4v5"/><circle cx="13" cy="12" r="2"/>',
    "loop": '<path d="M20 8a9 9 0 0 0-16 1M4 4v5h5M4 16a9 9 0 0 0 16-1m0 5v-5h-5"/>',
}
def icon(name):
    drawing = ICONS.get(name, "")
    return (f'<svg class="viz-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{drawing}</svg>') if drawing else ""


def explorer(group, index):
    ident = f"viz-explore-{index}"
    tabs, panels = [], []
    for i, item in enumerate(group["items"]):
        panel_id = f"{ident}-{i}"
        tabs.append(f'<button type="button" class="viz-tab" aria-controls="{panel_id}" aria-pressed="false">'
                    f'<span class="viz-symbol">{icon(item.get("icon", "")) or format(i+1, "02")}</span><span>{e(item["label"])}</span></button>')
        fields = "".join(
            f'<div class="viz-field"><span>{e(label)}</span><strong>{e(item[key])}</strong></div>'
            for key, label in (("input", "Input"), ("output", "Output")) if item.get(key))
        panels.append(f'<section class="viz-panel" id="{panel_id}"><h3>{e(item["label"])}</h3>'
                      f'<p>{e(item["description"])}</p><div class="viz-fields">{fields}</div>{link(item)}</section>')
    return f'''<section class="viz-block" data-explorer>
<div class="viz-heading"><div><span class="eyebrow">{e(group.get("kicker", "Explore"))}</span>
<h2>{e(group["title"])}</h2></div><span class="viz-hint">Select a step</span></div>
<p class="viz-intro">{e(group.get("intro", ""))}</p>
<div class="viz-tabs" aria-label="{e(group["title"])}">{''.join(tabs)}</div>
<div class="viz-panels">{''.join(panels)}</div>
<div class="viz-controls" hidden><button type="button" data-prev>← Previous</button>
<span data-position aria-live="polite"></span><button type="button" data-next>Next →</button></div></section>'''


def render_visual(data):
    if not data:
        return ""
    take = f'<div class="viz-take"><span class="eyebrow">The takeaway</span><p>{e(data["takeaway"])}</p></div>'
    groups = "".join(explorer(g, i) for i, g in enumerate(data.get("explorers", [])))
    cards = []
    for group in data.get("cards", []):
        items = []
        for item in group["items"]:
            items.append(f'<details class="viz-card"><summary><span>{e(item["label"])}</span>'
                         f'<span class="viz-plus" aria-hidden="true">+</span></summary>'
                         f'<p>{e(item["description"])}</p>{link(item)}</details>')
        cards.append(f'<section class="viz-block"><span class="eyebrow">{e(group.get("kicker", "Explore"))}</span>'
                     f'<h2>{e(group["title"])}</h2><p class="viz-intro">{e(group.get("intro", ""))}</p>'
                     f'<div class="viz-cards">{"".join(items)}</div></section>')
    calculator = ""
    if data.get("reliability_demo") is True:
        calculator = '''<section class="viz-block" data-reliability>
<span class="eyebrow">Try the math</span><h2>Why long tasks are hard</h2>
<p class="viz-intro">Illustration only: if steps succeed independently, overall success is p raised to the number of steps. Real failures may be correlated.</p>
<div class="viz-calculator"><div class="viz-result"><strong data-result>59.9%</strong><span>Illustrative task success</span></div>
<div class="viz-meter" aria-hidden="true"><div data-bar style="width:59.9%"></div></div>
<label>Success per step <output data-prob>95%</output><input data-p type="range" min="50" max="100" value="95"></label>
<label>Number of steps <output data-steps>10</output><input data-n type="range" min="1" max="30" value="10"></label></div></section>'''
    return f'<div class="visual-brief">{take}{groups}{calculator}{"".join(cards)}</div>'
