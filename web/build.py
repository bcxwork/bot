#!/usr/bin/env python3
"""Build a static, dependency-light report library for GitHub Pages."""
from __future__ import annotations

import argparse
import html
import posixpath
import re
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from urllib.parse import quote, urlsplit, urlunsplit

import bleach
import markdown
from visuals import load_visual, render_visual
from markdown.extensions.toc import slugify_unicode

REPOSITORY = "https://github.com/bcxwork/bot"
ROOT = Path(__file__).resolve().parents[1]
TAGS = set(bleach.sanitizer.ALLOWED_TAGS) | {
    "p", "br", "hr", "h1", "h2", "h3", "h4", "h5", "h6", "pre",
    "code", "blockquote", "ul", "ol", "li", "strong", "em", "del",
    "table", "thead", "tbody", "tr", "th", "td", "div", "span",
}
ATTRS = {"a": ["href", "title"], "h2": ["id"], "h3": ["id"],
         "h4": ["id"], "code": ["class"], "th": ["align"], "td": ["align"]}


def esc(value: object) -> str:
    return html.escape(str(value), quote=True)


def label(slug: str) -> str:
    special = {"techintelligence": "Tech Intelligence"}
    return special.get(slug, re.sub(r"[-_]+", " ", slug).title())


def safe_date(run: str) -> str:
    match = re.match(r"^(\d{4}-\d{2}-\d{2})", run)
    if match:
        try:
            return date.fromisoformat(match[1]).isoformat()
        except ValueError:
            pass
    return ""


@dataclass
class Report:
    source: str
    project: str
    run: str
    title: str
    day: str
    status: str
    body: str
    summary: str
    visual: dict | None = None

    @property
    def output(self) -> str:
        return f"reports/{self.project}/{self.run}/index.html"


def summary_of(body: str) -> str:
    for paragraph in re.split(r"\n\s*\n", body):
        line = paragraph.strip()
        if not line or line.startswith(("#", "-", "*", ">", "\x60\x60\x60", "|")):
            continue
        line = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", line)
        line = re.sub(r"[*_\x60]", "", line)
        line = " ".join(line.split())
        if line:
            return line if len(line) <= 230 else line[:227].rsplit(" ", 1)[0] + "…"
    return "Open the report to read the full findings."


def discover(root: Path) -> list[Report]:
    reports = []
    for path in sorted(root.glob("projects/*/results/*/result.md")):
        rel = path.relative_to(root).as_posix()
        parts = rel.split("/")
        body = path.read_text(encoding="utf-8")
        heading = re.search(r"^#\s+(.+?)\s*$", body, re.M)
        title = heading[1] if heading else label(parts[3])
        meta = path.with_name("metadata.yaml")
        metadata = meta.read_text(encoding="utf-8") if meta.exists() else ""
        status = re.search(r"^status:\s*['\"]?([a-zA-Z_-]+)", metadata, re.M)
        reports.append(Report(rel, parts[1], parts[3], title, safe_date(parts[3]),
                              status[1] if status else "unmarked", body, summary_of(body), load_visual(path)))
    return sorted(reports, key=lambda r: (r.day, r.run, r.project), reverse=True)


def rewrite_links(content: str, report: Report, destinations: dict[str, str]) -> str:
    def replace(match: re.Match) -> str:
        href = html.unescape(match[1])
        url = urlsplit(href)
        if url.scheme or url.netloc or not url.path or url.path.startswith("/"):
            return match[0]
        target = posixpath.normpath(posixpath.join(posixpath.dirname(report.source), url.path))
        if target == ".." or target.startswith("../"):
            return 'href="#"'
        if target in destinations:
            path = posixpath.relpath(destinations[target], posixpath.dirname(report.output))
        else:
            path = REPOSITORY + "/blob/main/" + quote(target, safe="/")
        return 'href="' + esc(urlunsplit(("", "", path, url.query, url.fragment))) + '"'
    return re.sub(r'href="([^"]*)"', replace, content)


def render_markdown(report: Report, destinations: dict[str, str]) -> tuple[str, str]:
    body = re.sub(r"^#\s+.+?\n", "", report.body, count=1)
    md = markdown.Markdown(extensions=["fenced_code", "tables", "sane_lists", "toc"],
                           extension_configs={"toc": {"slugify": slugify_unicode, "toc_depth": "2-3"}})
    rendered = md.convert(body)
    clean = bleach.clean(rendered, tags=TAGS, attributes=ATTRS,
                         protocols=["http", "https", "mailto"], strip=True)
    toc = bleach.clean(md.toc, tags=TAGS, attributes={"a": ["href"], "div": ["class"],
                        "ul": ["class"], "li": ["class"]}, protocols=["http", "https"], strip=True)
    return rewrite_links(clean, report, destinations), toc


def shell(title: str, root: str, body: str, script: bool = False, visual: bool = False) -> str:
    js = f'<script defer src="{root}library.js"></script>' if script else ""
    if visual:
        js += f'<script defer src="{root}visual.js"></script>'
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark">
<title>{esc(title)} · Signal Library</title>
<link rel="stylesheet" href="{root}style.css">{js}</head>
<body><a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap top-inner">
<a class="brand" href="{root}index.html"><span class="mark" aria-hidden="true">S</span><span>Signal Library</span></a>
<a class="source" href="{REPOSITORY}">Repository ↗</a>
</div></header>{body}
<footer class="footer wrap">Signal Library <span>·</span> Public research archive</footer></body></html>"""


def index_page(reports: list[Report]) -> str:
    projects = sorted({r.project for r in reports}, key=label)
    options = "".join(f'<option value="{esc(p)}">{esc(label(p))}</option>' for p in projects)
    cards = []
    for r in reports:
        search = " ".join((r.title, label(r.project), r.summary, r.body))
        cards.append(f"""<article class="card" data-project="{esc(r.project)}" data-search="{esc(search)}">
<div class="card-meta"><span class="pill">{esc(label(r.project))}</span><time>{esc(r.day or "Undated")}</time></div>
<h2><a href="{esc(r.output)}">{esc(r.title)}</a></h2>
<p>{esc(r.summary)}</p><a class="read" href="{esc(r.output)}">Read report <span aria-hidden="true">→</span></a>
</article>""")
    empty = '<p class="empty">No reports have been generated yet.</p>' if not reports else ""
    body = f"""<main id="main" class="wrap">
<section class="hero"><div class="eyebrow">Research archive</div>
<h1>Reports, in one place.</h1><p>Browse the latest findings, explore by project, or search the full archive.</p>
<div class="stats"><span><b>{len(reports)}</b> reports</span><span><b>{len(projects)}</b> projects</span></div></section>
<section class="archive" aria-label="Report archive"><div class="section-head"><h2>Report archive</h2><span id="count" aria-live="polite">{len(reports)} reports</span></div>
<div class="filters"><label>Search reports<input id="search" type="search" placeholder="Search titles and content…"></label>
<label>Project<select id="project"><option value="">All projects</option>{options}</select></label></div>
<div class="cards">{''.join(cards)}</div>{empty}
<p id="no-match" class="empty" hidden>No reports match your filters.</p></section></main>"""
    return shell("Report archive", "", body, True)


def report_page(r: Report, reports: list[Report], destinations: dict[str, str]) -> str:
    content, toc = render_markdown(r, destinations)
    peers = [x for x in reports if x.project == r.project]
    pos = peers.index(r)
    links = []
    for idx, caption in ((pos - 1, "Newer report"), (pos + 1, "Older report")):
        if 0 <= idx < len(peers):
            other = peers[idx]
            href = posixpath.relpath(other.output, posixpath.dirname(r.output))
            links.append(f'<a href="{esc(href)}"><small>{caption}</small>{esc(other.title)}</a>')
    reader = f'<div class="reader-grid"><article class="prose">{content}</article><aside class="toc" aria-label="On this page"><b>On this page</b>{toc}</aside></div>'
    if r.visual:
        reader = render_visual(r.visual) + f'<details class="full-report"><summary>Read the full research report and sources</summary>{reader}</details>'
    body = f"""<main id="main" class="wrap reader">
<nav class="crumb" aria-label="Breadcrumb"><a href="../../../index.html">Archive</a> <span>/</span>
<a href="../../../index.html?project={esc(r.project)}">{esc(label(r.project))}</a></nav>
<div class="reader-head"><div class="card-meta"><span class="pill">{esc(label(r.project))}</span><time>{esc(r.day or "Undated")}</time></div>
<h1>{esc(r.title)}</h1><a class="source" href="{REPOSITORY}/blob/main/{quote(r.source, safe="/")}">View Markdown source ↗</a></div>
{reader}
<nav class="related" aria-label="More reports">{''.join(links)}</nav></main>"""
    return shell(r.title, "../../../", body, visual=bool(r.visual))


def build(root: Path, out: Path) -> int:
    reports = discover(root)
    out.mkdir(parents=True, exist_ok=True)
    assets = Path(__file__).resolve().parent
    for name in ("style.css", "library.js", "visual.js"):
        (out / name).write_text((assets / name).read_text(encoding="utf-8"), encoding="utf-8")
    (out / "index.html").write_text(index_page(reports), encoding="utf-8")
    destinations = {r.source: r.output for r in reports}
    for r in reports:
        dest = out / r.output
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(report_page(r, reports, destinations), encoding="utf-8")
    (out / ".nojekyll").touch()
    return len(reports)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    print(f"Built {build(args.root.resolve(), args.out.resolve())} reports")

