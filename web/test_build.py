import tempfile
import unittest
from pathlib import Path

import build


class LibraryTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.out = self.root / "_site"
        self.addCleanup(self.tmp.cleanup)

    def report(self, project, run, body, status="complete"):
        folder = self.root / "projects" / project / "results" / run
        folder.mkdir(parents=True)
        (folder / "result.md").write_text(body, encoding="utf-8")
        (folder / "metadata.yaml").write_text(f"status: {status}\n", encoding="utf-8")

    def test_discovery_and_navigation(self):
        self.report("techintelligence", "2026-12-31-first", "# First\n\nA useful report.\n\n## Details\n\nText.")
        self.report("techintelligence", "2027-01-04-next", "# Next\n\nNew findings.\n\n[Earlier](../2026-12-31-first/result.md)")
        reports = build.discover(self.root)
        self.assertEqual([r.title for r in reports], ["Next", "First"])
        self.assertEqual(build.build(self.root, self.out), 2)
        index = (self.out / "index.html").read_text()
        self.assertIn("Tech Intelligence", index)
        page = (self.out / reports[0].output).read_text()
        self.assertIn("../2026-12-31-first/index.html", page)
        self.assertIn("Older report", page)
        self.assertIn("View Markdown source", page)

    def test_untrusted_content_is_sanitized(self):
        self.report("demo", "2027-01-01-demo", '# <script>alert(1)</script>\n\n[bad](javascript:alert) and <img src=x onerror=alert(1)>\n\n## Heading\n\nSafe.')
        reports = build.discover(self.root)
        page = build.report_page(reports[0], reports, {})
        self.assertNotIn("<script>alert", page)
        self.assertNotIn("javascript:", page)
        self.assertNotIn("<img", page)
        self.assertIn('id="heading"', page)

    def test_empty_and_invalid_date(self):
        self.assertEqual(build.build(self.root, self.out), 0)
        self.assertIn("No reports have been generated", (self.out / "index.html").read_text())
        self.assertEqual(build.safe_date("2027-99-99-test"), "")

    def test_source_links_stay_in_public_repository(self):
        self.report("demo", "2027-01-01-demo", "# Demo\n\n[Notes](../../context/notes.md) [Escape](../../../../../private.md)")
        r = build.discover(self.root)[0]
        html, _ = build.render_markdown(r, {})
        self.assertIn("https://github.com/bcxwork/bot/blob/main/projects/demo/context/notes.md", html)
        self.assertIn('href="#"', html)


if __name__ == "__main__":
    unittest.main()
