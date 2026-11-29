"""Regression: Hamburger Senatsantwort 22/10312 nicht überinterpretieren."""
import hashlib
from pathlib import Path
import unittest
import yaml

ROOT = Path(__file__).resolve().parents[1]
SOURCE = "SRC-DE-HH-NSU-AKTEN-2210312"
STUDY = "nsu-hamburg-aktenmoratorium-2012-2022.md"
RELATIONS = {
    "REL-DE-NSU-HH-BIS-LFV-MORATORIUM-2017-001",
    "REL-DE-NSU-HH-LFV-AKTEN-2017-001",
    "REL-DE-NSU-HH-BIS-POL-MORATORIUM-2017-001",
    "REL-DE-NSU-HH-POL-AKTEN-2017-001",
    "REL-DE-NSU-HH-STA-GBA-AKTEN-001",
}

class HamburgRecordsTest(unittest.TestCase):
    def test_source_links_and_limits(self):
        rels = {r["id"]: r for r in yaml.safe_load(
            (ROOT / "data/relations.yml").read_text())["relations"]}
        self.assertTrue(RELATIONS <= rels.keys())
        for rid in RELATIONS:
            self.assertIn(SOURCE, rels[rid]["sources"])
        self.assertEqual(rels["REL-DE-NSU-HH-BIS-POL-MORATORIUM-2017-001"]["period"]["start"], "2017-12-07")
        self.assertNotIn("period", rels["REL-DE-NSU-HH-BIS-LFV-MORATORIUM-2017-001"])
        self.assertNotIn("period", rels["REL-DE-NSU-HH-LFV-AKTEN-2017-001"])
        self.assertNotIn("period", rels["REL-DE-NSU-HH-POL-AKTEN-2017-001"])
        self.assertNotIn("period", rels["REL-DE-NSU-HH-STA-GBA-AKTEN-001"])
        self.assertEqual(rels["REL-DE-NSU-HH-STA-GBA-AKTEN-001"]["to"], "ORG-DE-GBA")
        self.assertNotIn("period", rels["REL-DE-NSU-HH-GBA-2026-001"])
        self.assertIn("nicht zuvor", rels["REL-DE-NSU-HH-LFV-AKTEN-2017-001"]["label"])
        self.assertIn("Übermittlung offen", rels["REL-DE-NSU-HH-POL-AKTEN-2017-001"]["label"])

    def test_earlier_sources_and_limits(self):
        rels = {r["id"]: r for r in yaml.safe_load((ROOT / "data/relations.yml").read_text())["relations"]}
        original = rels["REL-DE-NSU-HH-BIS-LFV-MORATORIUM-2017-001"]
        self.assertIn("SRC-DE-HH-NSU-2014-2011661", original["sources"])
        self.assertIn("Verhältnis der Anordnungen offen", original["label"])
        self.assertIn("Zustimmung nicht dokumentiert", rels["REL-DE-NSU-HH-SENAT-PKA-2017-001"]["label"])
        self.assertNotIn("period", rels["REL-DE-NSU-HH-LFV-FORSCHUNG-BESTAND-2025-001"])
        self.assertIn("Zugang nicht belegt", rels["REL-DE-NSU-HH-LFV-FORSCHUNG-BESTAND-2025-001"]["label"])

    def test_selection_not_destruction_or_completed_transfer(self):
        rels = {r["id"]: r for r in yaml.safe_load((ROOT / "data/relations.yml").read_text())["relations"]}
        sel = rels["REL-DE-NSU-HH-LFV-AUSWAHL-2025-001"]
        self.assertIn("im ausgewählten Bestand", sel["label"])
        self.assertEqual(sel["to"], "DOC-DE-NSU-HH-LFV-AUSWAHL-2025")
        self.assertIn("Vollzug nicht belegt", rels["REL-DE-NSU-HH-POL-ARCHIV-2025-001"]["label"])
        self.assertIn("noch ausstehend", rels["REL-DE-NSU-HH-POL-GBA-FREIGABE-2023-001"]["label"])
        self.assertIn("Anfang 2012", rels["REL-DE-NSU-HH-STA-GBA-AKTEN-001"]["label"])
        self.assertIn("kein Beweis", (ROOT / "research" / STUDY).read_text())

    def test_italian_tip_and_information_limits(self):
        rels = {r["id"]: r for r in yaml.safe_load((ROOT / "data/relations.yml").read_text())["relations"]}
        first = rels["REL-IT-DE-NSU-SISDE-BFV-HINWEIS-2003-001"]
        self.assertNotIn("period", first)
        self.assertIn("kein erwiesener NSU-Bezug", first["label"])
        later = rels["REL-IT-DE-NSU-AISI-BFV-HINWEIS-2011-001"]
        self.assertEqual(later["period"]["start"], "2011-12-14")
        self.assertNotEqual(first["from"], later["from"])
        self.assertIn("Freigabeanfragen offen", rels["REL-DE-NSU-HH-SENAT-BUERGERSCHAFT-THIRD-PARTY-2023-001"]["label"])
        self.assertIn("anderweitige Überlieferung offen", rels["REL-DE-NSU-HH-POL-PMK-LUECKE-2023-001"]["label"])

    def test_historical_access_not_current_inventory(self):
        rels = {r["id"]: r for r in yaml.safe_load((ROOT / "data/relations.yml").read_text())["relations"]}
        self.assertIn("kein Nachweis aktuellen Bestands", rels["REL-DE-NSU-GBA-ERMITTLUNGSBEAUFTRAGTER-HH-001"]["label"])
        self.assertIn("heutiger Bestand offen", rels["REL-DE-NSU-HH-POL-ERMITTLUNGSBEAUFTRAGTER-001"]["label"])
        self.assertIn("ungeschwärzter Akten zu fünf Quellen", rels["REL-DE-NSU-BFV-ERMITTLUNGSBEAUFTRAGTER-001"]["label"])
        self.assertIn("SRC-DE-BT-NSU-ERMITTLUNGSBEAUFTRAGTER-2013", rels["REL-IT-DE-NSU-SISDE-BFV-HINWEIS-2003-001"]["sources"])
        self.assertNotIn("period", rels["REL-IT-DE-NSU-SISDE-BFV-HINWEIS-2003-001"])

    def test_procurement_planning_not_execution(self):
        rels = {r["id"]: r for r in yaml.safe_load((ROOT / "data/relations.yml").read_text())["relations"]}
        self.assertIn("keine Zahlungsnachweise", rels["REL-DE-NSU-HH-BUERGERSCHAFT-RUB-VERGABE-2024-001"]["label"])
        plan = rels["REL-DE-NSU-HH-BUERGERSCHAFT-LFV-FREIGABEPLAN-2024-001"]
        self.assertIn("Einrichtung und Vollzug nicht nachgewiesen", plan["label"])
        self.assertEqual(plan["period"]["start"], "2024-11-20")
        self.assertIn("keine Vergütungs- oder Unregelmäßigkeitsnachweise", rels["REL-DE-NSU-HH-BUERGERSCHAFT-HEUKING-VERGABE-2024-001"]["label"])

    def test_medium_custody_not_validated_access(self):
        rels = {r["id"]: r for r in yaml.safe_load((ROOT / "data/relations.yml").read_text())["relations"]}
        self.assertIn("Identität mit beantragtem Bestand ungeprüft", rels["REL-DE-NSU-HH-BGR-BUERGERSCHAFT-AKTEN-2026-001"]["label"])
        self.assertIn("keine Weitergabe an Forschung nachgewiesen", rels["REL-DE-NSU-HH-BUERGERSCHAFT-DATENTRAEGER-2026-001"]["label"])
        self.assertIn("kein GBA-Schreiben oder tatsächlicher Transfer belegt", rels["REL-DE-NSU-HH-BUERGERSCHAFT-GBA-UEBERNAHME-2026-001"]["label"])
        self.assertEqual(rels["REL-DE-NSU-HH-BUERGERSCHAFT-GBA-UEBERNAHME-2026-001"]["evidence_level"], "plausible")
        self.assertIn("kein parlamentarischer Untersuchungsausschuss", rels["REL-DE-NSU-HH-BEIRAT-FORSCHUNG-001"]["label"])
        self.assertIn("nicht gegen den GBA im Hamburger NSU-Streit", (ROOT / "research" / STUDY).read_text())

    def test_statutory_authority_not_case_specific_instruction(self):
        rels = {r["id"]: r for r in yaml.safe_load((ROOT / "data/relations.yml").read_text())["relations"]}
        rel = rels["REL-DE-BMJV-GBA-AUFSICHT-001"]
        self.assertEqual(rel["type"], "statutory_supervisory_authority")
        self.assertIn("keine konkrete Weisung", rel["label"])
        self.assertNotIn("period", rel)
        self.assertIn("SRC-DE-GVG-WEISUNGSRECHT", rel["sources"])
        self.assertEqual(rel["from"], "ORG-DE-BMJV-AMRI-2017")
        self.assertIn("nicht § 476", (ROOT / "research" / STUDY).read_text())

    def test_prior_research_not_current_dependency(self):
        rels = {r["id"]: r for r in yaml.safe_load((ROOT / "data/relations.yml").read_text())["relations"]}
        prior = rels["REL-DE-GOSCHLER-BFV-HISTORIE-2011-001"]
        current = rels["REL-DE-GOSCHLER-HH-NSU-FORSCHUNG-2024-001"]
        self.assertNotEqual(prior["to"], current["to"])
        self.assertIn("kein Nachweis persönlicher Abhängigkeit", prior["label"])
        self.assertIn("kein Nachweis Einflussnahme", current["label"])
        self.assertIn("SRC-DE-HH-NSU-RUB-ANGEBOT-20241016", rels["REL-DE-NSU-HH-BUERGERSCHAFT-RUB-VERGABE-2024-001"]["sources"])
        self.assertIn("Keine Übertragung dieser Regelung", (ROOT / "research" / STUDY).read_text())

    def test_budget_resolution_not_execution_and_standard_terms_not_contract(self):
        rels = {r["id"]: r for r in yaml.safe_load((ROOT / "data/relations.yml").read_text())["relations"]}
        rel = rels["REL-DE-NSU-HH-BUERGERSCHAFT-SENAT-VERGABEBESCHLUSS-2024-001"]
        self.assertEqual(rel["period"]["start"], "2024-11-27")
        self.assertIn("Zahlungen nicht nachgewiesen", rel["label"])
        self.assertIn("SRC-DE-HH-NSU-VERGABE-BESCHLUSS-20241127", rel["sources"])
        self.assertIn("kein allgemeiner Zustimmungsvorbehalt", (ROOT / "research" / STUDY).read_text())
        self.assertIn("ihre wirksame Einbeziehung", (ROOT / "research" / STUDY).read_text())

    def test_pua_rejection_and_historical_inventory_not_causality(self):
        rels = {r["id"]: r for r in yaml.safe_load((ROOT / "data/relations.yml").read_text())["relations"]}
        vote = rels["REL-DE-NSU-HH-BUERGERSCHAFT-PUA-2016-001"]
        self.assertEqual(vote["period"]["start"], "2016-01-21")
        self.assertIn("keine direkte Kausalität", vote["label"])
        self.assertIn("SRC-DE-HH-NSU-PUA-PLENUM-2124", vote["sources"])
        self.assertEqual(rels["REL-DE-NSU-HH-INNEN-BUERGERSCHAFT-PUA-2015-001"]["period"]["start"], "2015-11-05")
        self.assertIn("Identität mit 2025 ausgewähltem Bestand offen", rels["REL-DE-NSU-HH-LFV-RECHERCHEBESTAND-2015-001"]["label"])
        self.assertIn("Eine Subtraktion oder Schätzung vernichteter Akten", (ROOT / "research" / STUDY).read_text())

    def test_records_reconstruction_not_current_access(self):
        rels = {r["id"]: r for r in yaml.safe_load((ROOT / "data/relations.yml").read_text())["relations"]}
        req = rels["REL-DE-NSU-UA1-HH-5-AKTENANFORDERUNG-2012-001"]
        self.assertNotIn("period", req)
        self.assertIn("kein vollständiger Aktenbestand", req["label"])
        self.assertIn("heutigen Bestand nicht", rels["REL-DE-NSU-UA1-HH-5-MATERIAL-2012-001"]["label"])
        rec = rels["REL-DE-NSU-BE-LFV-REKONSTRUKTION-2013-001"]
        self.assertIn("56 nicht rekonstruierbar", rec["label"])
        self.assertIn("keine automatische Weitergabefreigabe", rec["label"])
        study = (ROOT / "research" / STUDY).read_text()
        self.assertIn("keine Täter-, Unterstützer- oder V-Personenliste", study)
        self.assertIn("Berliner Rekonstruktionsquote auf Hamburg übertragen", study)

    def test_study_exact_integration(self):
        reg = yaml.safe_load((ROOT / "data/research-integrations.yml").read_text())
        entry = reg["studies"][STUDY]
        self.assertEqual(set(entry["relation_ids"]), RELATIONS | {'REL-DE-NSU-BE-LFV-REKONSTRUKTION-2013-001', 'REL-DE-NSU-UA1-HH-5-AKTENANFORDERUNG-2012-001', 'REL-DE-NSU-UA1-HH-5-MATERIAL-2012-001'} | {'REL-DE-NSU-HH-LFV-RECHERCHEBESTAND-2015-001', 'REL-DE-NSU-HH-INNEN-BUERGERSCHAFT-PUA-2015-001', 'REL-DE-NSU-HH-BUERGERSCHAFT-PUA-2016-001'} | {'REL-DE-NSU-HH-BUERGERSCHAFT-SENAT-VERGABEBESCHLUSS-2024-001'} | {'REL-DE-GOSCHLER-HH-NSU-FORSCHUNG-2024-001', 'REL-DE-BFV-HISTORIE-AUFTRAG-2011-001', 'REL-DE-GOSCHLER-BFV-HISTORIE-2011-001', 'REL-DE-WALA-BFV-HISTORIE-2011-001'} | {'REL-DE-BMJV-GBA-AUFSICHT-001'} | {'REL-DE-NSU-HH-BGR-BUERGERSCHAFT-AKTEN-2026-001', 'REL-DE-NSU-HH-BUERGERSCHAFT-GBA-UEBERNAHME-2026-001', 'REL-DE-NSU-HH-BEIRAT-FORSCHUNG-001', 'REL-DE-NSU-HH-BUERGERSCHAFT-DATENTRAEGER-2026-001'} | {'REL-DE-NSU-HH-BUERGERSCHAFT-RUB-VERGABE-2024-001', 'REL-DE-NSU-HH-BUERGERSCHAFT-LFV-FREIGABEPLAN-2024-001', 'REL-DE-NSU-HH-BUERGERSCHAFT-HEUKING-VERGABE-2024-001'} | {'REL-DE-NSU-UA1-ERMITTLUNGSBEAUFTRAGTER-2012-001', 'REL-DE-NSU-GBA-ERMITTLUNGSBEAUFTRAGTER-HH-001', 'REL-DE-NSU-BFV-ERMITTLUNGSBEAUFTRAGTER-001', 'REL-DE-NSU-HH-POL-ERMITTLUNGSBEAUFTRAGTER-001'} | {'REL-IT-DE-NSU-AISI-BFV-HINWEIS-2011-001', 'REL-IT-DE-NSU-SISDE-BFV-HINWEIS-2003-001', 'REL-DE-NSU-HH-SENAT-BUERGERSCHAFT-THIRD-PARTY-2023-001', 'REL-DE-NSU-HH-POL-PMK-LUECKE-2023-001'} | {'REL-DE-NSU-HH-POL-ARCHIV-2025-001', 'REL-DE-NSU-HH-POL-GBA-FREIGABE-2023-001', 'REL-DE-NSU-HH-LFV-AUSWAHL-2025-001'} | {'REL-DE-NSU-HH-SENAT-PKA-2017-001', 'REL-DE-NSU-HH-LFV-FORSCHUNG-BESTAND-2025-001', 'REL-DE-NSU-HH-BUERGERSCHAFT-FORSCHUNG-2023-001', 'REL-DE-NSU-HH-BUERGERSCHAFT-SENAT-SICHERUNG-2023-001', 'REL-DE-NSU-HH-GBA-2026-001', 'REL-DE-NSU-HH-DSB-PKA-2016-001'})
        self.assertEqual(entry["sha256"], hashlib.sha256((ROOT / "research" / STUDY).read_bytes()).hexdigest())

if __name__ == "__main__":
    unittest.main()
