# Report library

GitHub Pages builds the public report archive from every
projects/<project>/results/<run>/result.md on the main branch. Each report gets
a readable page, source link, table of contents and adjacent-report navigation.
The archive supports full-text search and project filtering without a backend.

## Local build

    python -m pip install -r web/requirements.txt
    python -m unittest discover -s web -p 'test_*.py'
    python web/build.py --out _site
    python -m http.server --directory _site 8000

Open http://localhost:8000. Use a fresh output directory when rebuilding locally.

## Publishing

In repository Settings → Pages, set the build and deployment source to
GitHub Actions. The report-pages workflow builds and deploys on changes to
reports or web assets; it can also be run manually from Actions. Only put
public-safe reports in this repository. The site never reads other repositories.



## Visual briefs

For a visual-first report, add an optional `visual.json` next to `result.md`.
The builder renders a short takeaway, selectable diagrams, expandable cards
and optional illustrative calculator above the complete, collapsible report.
Without this file, the existing Markdown reader still works. All data is
escaped; links must use HTTPS. The page remains readable without JavaScript.

Example:

    {
      "takeaway": "The main conclusion in one or two sentences.",
      "explorers": [{
        "kicker": "System map",
        "title": "Follow the flow",
        "intro": "Select a stage to explore it.",
        "items": [{
          "label": "Sense", "icon": "sense",
          "description": "What happens at this stage.",
          "input": "Sensor data", "output": "State estimate",
          "url": "https://example.org/source"
        }]
      }],
      "cards": [{
        "title": "Open questions", "intro": "Expand a topic.",
        "items": [{"label": "Latency", "description": "Why it matters."}]
      }]
    }

Available icons: sense, state, reason, act, loop. Optional fields include
`kicker`, `intro`, `input`, `output`, `url` and `label` for source links.
Set `reliability_demo: true` only when an independent-step probability
illustration is relevant. Never imply illustrative values are measured results.
Keep the complete evidence and limitations in result.md. Prefer a few useful
visuals, not charts for their own sake.
