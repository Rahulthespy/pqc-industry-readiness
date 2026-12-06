import struct
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class PresentationTests(unittest.TestCase):
    def test_cover_svg_is_accessible_and_self_contained(self):
        path = ROOT / "assets" / "pqc-readiness-cover.svg"
        root = ET.parse(path).getroot()
        self.assertEqual(root.attrib["viewBox"], "0 0 1600 640")
        self.assertEqual(root.attrib["role"], "img")
        self.assertEqual(root.attrib["aria-labelledby"], "title desc")
        content = path.read_text(encoding="utf-8")
        rendered_text = " ".join("".join(root.itertext()).split())
        for label in ["PQC Implementation", "Readiness Guide", "GOVERN", "DISCOVER", "PRIORITIZE", "DESIGN", "VERIFY", "ASSURE"]:
            self.assertIn(label, rendered_text)
        self.assertNotIn("<script", content)
        self.assertNotIn("http://", content.replace('http://www.w3.org/2000/svg', ""))
        self.assertNotIn("https://", content)

    def test_cover_png_and_readme_entry_points(self):
        data = (ROOT / "assets" / "pqc-readiness-cover.png").read_bytes()
        self.assertEqual(data[:8], b"\x89PNG\r\n\x1a\n")
        self.assertEqual(struct.unpack(">II", data[16:24]), (1600, 640))
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn('src="assets/pqc-readiness-cover.png"', readme)
        self.assertIn('href="#quick-start"', readme)
        self.assertIn("## The problem", readme)
        self.assertIn("## What this repository provides", readme)
        self.assertIn("## Quick start", readme)
        self.assertIn("git clone https://github.com/Rahulthespy/pqc-industry-readiness.git", readme)


if __name__ == "__main__":
    unittest.main()
