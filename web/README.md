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
