"""The synthesis is an editorial projection of registered evidence, not a second graph."""
from html import unescape
from pathlib import Path
import re
import unittest
from urllib.parse import parse_qs

import yaml


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"


class SynthesisTests(unittest.TestCase):
    def test_each_drawn_edge_matches_actual_directed_relation_and_sources(self):
        page = (DOCS / "synthese.md").read_text(encoding="utf-8")
        relations = {row["id"]: row for row in
                     yaml.safe_load((ROOT / "data/relations.yml").read_text())["relations"]}
        entities = {row["id"] for row in
                    yaml.safe_load((ROOT / "data/entities.yml").read_text())["entities"]}
        sources = {row["id"] for row in
                   yaml.safe_load((ROOT / "data/sources.yml").read_text())["sources"]}
        flows = re.findall(r'<div class="mv-story-flow">(.*?)</div>', page, re.S)
        self.assertEqual(len(flows), 20)
        self.assertEqual(page.count('<figure class="mv-story-diagram">'), 6)
        ids = set()
        for flow in flows:
            links = re.findall(r'<a class="mv-story-(node|edge)" href="([^"]+)">([^<]+)</a>', flow)
            self.assertEqual([x[0] for x in links], ["node", "edge", "node"])
            states = [parse_qs(unescape(x[1]).split("#", 1)[1]) for x in links]
            start, end = states[0]["focus"][0], states[2]["focus"][0]
            rid = states[1]["relation"][0]
            with self.subTest(relation=rid):
                self.assertNotIn(rid, ids)
                ids.add(rid)
                self.assertIn(start, entities)
                self.assertIn(end, entities)
                self.assertEqual(states[1]["focus"], [start])
                relation = relations[rid]
                self.assertEqual((start, end), (relation["from"], relation["to"]))
                self.assertIn(relation["evidence_level"], {"established", "strong"})
                self.assertIn("belegt" if relation["evidence_level"] == "established" else "stark gestützt", links[1][2])
                self.assertTrue(relation["sources"])
                self.assertTrue(set(relation["sources"]) <= set(sources))

    def test_public_synthesis_keeps_snapshot_scope_and_material_counterfindings(self):
        page = (DOCS / "synthese.md").read_text(encoding="utf-8")
        dossier = (DOCS / "quellen/aufsicht-klassifikation-gao-1992-2006.md").read_text(encoding="utf-8")
        for marker in ("7fbc06295", "CLM-DE-CUMEX-006", "CLM-DE-THS-001",
                       "CLM-DE-GEHLEN-010", "kein Nachweis eines bestimmten Geldtransfers",
                       "keine Barauszahlungen", "nicht in diesem Durchgang vollständig",
                       "keine direkte Verbindung zwischen BCCI, BAFISUD und Riggs"):
            self.assertIn(marker, page)
        for marker in ("GAO/GGD-92-96", "GAO-06-386", "138 geprüften Aufsichtsprüfungen",
                       "17 Instituten", "nicht auf ihre Richtigkeit", "kein Nachweis",
                       "https://www.gao.gov/assets/a157692.html"):
            self.assertIn(marker, dossier)
        for filename in ("index.md", "befunde.md", "forschungsarchiv.md"):
            self.assertIn("(synthese.md)", (DOCS / filename).read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
