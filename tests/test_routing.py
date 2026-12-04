import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RAG = ROOT / "references/video-rag"


class RoutingTests(unittest.TestCase):
    def test_skill_reference_paths_resolve(self):
        paths = re.findall(r"`(references/[^`\s]+[.]md)`", (ROOT / "SKILL.md").read_text())
        self.assertTrue(paths)
        for path in paths:
            with self.subTest(path=path):
                self.assertTrue(any(p.is_file() for p in ROOT.glob(path)))

    def test_index_covers_shot_templates(self):
        index = (RAG / "00-routing.md").read_text()
        routed = re.findall(r"`(examples/[^`]+[.]md)`", index)
        templates = {p.relative_to(RAG).as_posix() for p in (RAG / "examples").glob("*.md")}
        self.assertTrue(templates)
        self.assertEqual(set(routed), templates)
