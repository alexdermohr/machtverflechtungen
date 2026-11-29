"""Guard the distinction between record review, reclassification and recognition."""
from pathlib import Path
import unittest
import yaml

ROOT = Path(__file__).resolve().parents[1]
STUDY = "nsu-altfallpruefung-thueringen-meldehistorie-2015-2026.md"

class NsuAltfallTests(unittest.TestCase):
    def setUp(self):
        self.rows = {r["id"]: r for r in yaml.safe_load(
            (ROOT / "data/relations.yml").read_text()
        )["relations"]}
        self.registry = yaml.safe_load(
            (ROOT / "data/research-integrations.yml").read_text()
        )["studies"][STUDY]
        self.study = (ROOT / "research" / STUDY).read_text()

    def test_incomplete_review_not_proof_of_no_meldungen(self):
        row = self.rows["REL-DE-HWR-TH-MIK-KAN-PRUEFLUECKE-2025-001"]
        self.assertIn("im Landtag verwahrte KAN-Akten nicht erneut geprüft", row["label"])
        self.assertIn("keine Aussage über tatsächliche Meldungen", row["label"])
        self.assertEqual(row["evidence_level"], "strong")
        self.assertIn("Identität mit anderen", self.study)
        self.assertIn("Differenz ist nicht aufgeklärt", self.study)

    def test_publication_not_recognition_and_postreports_not_rejected(self):
        pub = self.rows["REL-DE-TH-MIK-LANDTAG-REXTOTHU-PUBLIKATION-2026-001"]
        self.assertIn("keine Anerkennungsentscheidung belegt", pub["label"])
        hist = self.rows["REL-DE-BMI-KPMD-PMK-NACHMELDESTATUS-2026-001"]
        self.assertIn("Nachmeldungen werden erfasst und ausgewertet", hist["label"])
        self.assertIn("Status und Zeitpunkt nicht statistisch auswertbar", hist["label"])
        self.assertIn("kein Nachweis fehlender technischer Logs", hist["label"])
        self.assertEqual(len(set(self.registry["relation_ids"])), 11)

if __name__ == "__main__":
    unittest.main()
