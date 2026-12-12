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


    def test_oversight_dossier_sources_resolve_to_canonical_catalog(self):
        dossier = (DOCS / "quellen/aufsicht-klassifikation-gao-1992-2006.md").read_text(encoding="utf-8")
        catalog = (DOCS / "quellen/index.md").read_text(encoding="utf-8")
        registered = yaml.safe_load((ROOT / "data/sources.yml").read_text(encoding="utf-8"))["sources"]
        expected = {
            "SRC-US-HOUSE-BCCI-HEARING-19910911": "https://archive.org/details/BCCIHearingsBeforeTheCommitteeOnBankingFinanceAndUrbanAffairs",
            "SRC-US-FED-BCCI-SETTLEMENT-19980203": "https://www.federalreserve.gov/boarddocs/press/enforcement/1998/19980203/Attachment.pdf",
            "SRC-US-FED-CCAH-ORDER-19810825": "https://fraser.stlouisfed.org/files/docs/publications/FRB/1980s/frb_091981.pdf",
            "SRC-US-FED-BCCI-TESTIMONY-199111": "https://fraser.stlouisfed.org/title/federal-reserve-bulletin-62/november-1991-20834/fulltext",
            "SRC-US-OCC-QMD-AML-2005": "https://www.govinfo.gov/content/pkg/CHRG-112shrg76646/pdf/CHRG-112shrg76646.pdf",
            "SRC-US-GAO-BCCI-GGD9296-1992": "https://www.gao.gov/assets/ggd-92-96.pdf",
            "SRC-US-GAO-BSA-06386-2006": "https://www.gao.gov/assets/gao-06-386.pdf",
            "SRC-US-TREASURY-OIG-OTS-03095-2003": "https://www.govinfo.gov/content/pkg/GOVPUB-T72-PURL-LPS81699/pdf/GOVPUB-T72-PURL-LPS81699.pdf",
            "SRC-US-TREASURY-OIG-OTS-08034-2008": "https://oig.treasury.gov/system/files/Documents/oig08034.pdf",
        }
        for sid, url in expected.items():
            with self.subTest(source=sid):
                rows = [row for row in registered if row["id"] == sid]
                self.assertEqual(len(rows), 1)
                self.assertEqual(rows[0]["url"], url)
                self.assertTrue(rows[0]["primary"])
                self.assertEqual(rows[0]["tier"], "A")
                self.assertEqual(sum(row["url"] == url for row in registered), 1)
                self.assertIn(f"(index.md#{sid.lower()})", dossier)
                self.assertEqual(catalog.count(f'<a id="{sid.lower()}"></a>'), 1)
        for marker in ("180 von 986", "bei 21 blieben Verstöße unkorrigiert",
                       "82 von 95", "möglicherweise zufällig",
                       "weder gleichgesetzt noch als repräsentative Zeitreihe",
                       "nicht jede Vorgabe des gemeinsamen Prüfungshandbuchs",
                       "23.04.1981", "Die vollständige Akte wurde nicht eingesehen",
                       "nicht als unabhängige Bestätigung", "Neun kleinere Banken",
                       "keine fehlende Nachverfolgung", "nicht ohne Weiteres addierbar",
                       "Serial No. 102-69", "S. 485–487", "nicht adjudizierte oder anerkannte Vorwürfe",
                       "HSBC02880705", "noch nicht eingereicht", "921c78207eb20028d53aa9b0b50c60ca23c18fe5770d6a2585e1f0f9cb29511b",
                       "Alle drei Briefseiten", "keine vollzogene Syndizierung", "nicht als zusätzliche Auszahlung",
                       "Original-BAII-Kreditvertrag"):
            self.assertIn(marker, dossier)

    def test_bcci_oversight_edges_are_documented_proceedings_not_knowledge_claims(self):
        relations = {row["id"]: row for row in
                     yaml.safe_load((ROOT / "data/relations.yml").read_text())["relations"]}
        dossier = (DOCS / "quellen/aufsicht-klassifikation-gao-1992-2006.md").read_text(encoding="utf-8")
        expected = {
            "REL-INT-BCCI-007": ("ORG-US-OCC", "ORG-US-FEDERAL-RESERVE", "1981-03-12",
                                 "SRC-US-HOUSE-BCCI-HEARING-19910911"),
            "REL-INT-BCCI-008": ("ORG-US-FEDERAL-RESERVE", "ORG-AN-CCAH", "1981-08-25",
                                 "SRC-US-FED-CCAH-ORDER-19810825"),
        }
        study = yaml.safe_load((ROOT / "data/research-integrations.yml").read_text())["studies"]["bcci-cia-treasury-first-american-1972-1998.md"]
        for rid, (start, end, date, source) in expected.items():
            r = relations[rid]
            self.assertEqual((r["from"], r["to"], r["period"]["start"]), (start, end, date))
            self.assertEqual(r["sources"], [source])
            self.assertEqual(r["evidence_level"], "established")
            self.assertIn("kein Nachweis", r["label"])
            self.assertIn(rid, study["relation_ids"])
            self.assertIn(f"relation={rid}", dossier)


if __name__ == "__main__":
    unittest.main()
