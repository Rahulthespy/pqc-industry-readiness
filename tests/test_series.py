import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import generate_series_infographics as graphics


class SeriesTests(unittest.TestCase):
    def test_six_stage_guides_have_flows_and_infographics(self):
        guides = sorted((ROOT / "series").glob("0[1-6]-*.md"))
        self.assertEqual(len(guides), 6)
        for guide in guides:
            text = guide.read_text(encoding="utf-8")
            self.assertIn("```mermaid", text)
            self.assertIn("assets/series/stage-", text)
            self.assertIn("Stage exit checklist", text)
            self.assertIn("Worked fictional example", text)

    def test_generated_svgs_are_accessible_and_complete(self):
        with tempfile.TemporaryDirectory() as directory:
            paths = graphics.generate(Path(directory))
            self.assertEqual(len(paths), 6)
            for path, stage in zip(paths, graphics.STAGES):
                root = ET.parse(path).getroot()
                self.assertEqual(root.attrib["viewBox"], "0 0 1600 900")
                self.assertEqual(root.attrib["role"], "img")
                content = path.read_text(encoding="utf-8")
                rendered_text = " ".join("".join(root.itertext()).split())
                self.assertIn(stage["title"], rendered_text)
                self.assertIn(" ".join(stage["footer"].split()), rendered_text)
                self.assertIn('aria-labelledby="title desc"', content)
                self.assertNotIn("<script", content)
                self.assertNotIn("http://", content.replace('http://www.w3.org/2000/svg', ""))
                self.assertNotIn("https://", content)

    def test_generator_cli(self):
        with tempfile.TemporaryDirectory() as directory:
            result = subprocess.run([
                sys.executable,
                str(ROOT / "tools" / "generate_series_infographics.py"),
                "--output", directory,
            ], capture_output=True, text=True, check=False)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(len(list(Path(directory).glob("*.svg"))), 6)

    def test_committed_svgs_match_generator(self):
        for stage in graphics.STAGES:
            path = ROOT / "assets" / "series" / f"stage-{stage['slug']}.svg"
            self.assertTrue(path.exists(), path)
            self.assertEqual(path.read_text(encoding="utf-8"), graphics.render(stage))


if __name__ == "__main__":
    unittest.main()
