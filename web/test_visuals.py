import json
import tempfile
import unittest
from pathlib import Path

import build
import visuals


class VisualTests(unittest.TestCase):
    def test_visual_report_builds_with_full_source(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            report = root / "projects/demo/results/2027-01-01-demo"
            report.mkdir(parents=True)
            (report / "result.md").write_text("# Demo\n\n## Evidence\n\nFull source.")
            (report / "visual.json").write_text(json.dumps({
                "takeaway": "A <safe> summary",
                "explorers": [{"title": "Flow", "items": [
                    {"label": "Sense", "icon": "sense", "description": "Read", "input": "Camera"}
                ]}],
                "cards": [{"title": "Risks", "items": [
                    {"label": "Test", "description": "<script>bad</script>", "url": "javascript:alert(1)"}
                ]}],
                "reliability_demo": True
            }))
            out = root / "site"
            build.build(root, out)
            page = (out / "reports/demo/2027-01-01-demo/index.html").read_text()
            self.assertIn("A &lt;safe&gt; summary", page)
            self.assertIn("Full source.", page)
            self.assertIn('data-explorer', page)
            self.assertIn('data-reliability', page)
            self.assertIn('visual.js', page)
            self.assertNotIn('javascript:', page)
            self.assertNotIn('<script>bad', page)
            self.assertTrue((out / "visual.js").exists())

    def test_invalid_visual_fails_build(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "result.md"
            path.with_name("visual.json").write_text('{"takeaway": 3}')
            with self.assertRaises(ValueError):
                visuals.load_visual(path)

    def test_non_https_links_are_omitted(self):
        self.assertEqual(visuals.link({"url": "javascript:alert(1)"}), "")
        self.assertEqual(visuals.link({"url": "http://example.org"}), "")
        self.assertIn("https://example.org", visuals.link({"url": "https://example.org"}))


if __name__ == "__main__":
    unittest.main()
