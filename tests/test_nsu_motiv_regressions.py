"""Guard denominators and evidence boundaries of the NSU reform analysis."""
from pathlib import Path
import unittest
import yaml

ROOT = Path(__file__).resolve().parents[1]
STUDY = "nsu-vorurteilskriminalitaet-aktenanalyse-2012-2025.md"

class NsuMotivTests(unittest.TestCase):
    def setUp(self):
        self.rows = {r["id"]: r for r in yaml.safe_load(
            (ROOT / "data/relations.yml").read_text()
        )["relations"]}
        self.registry = yaml.safe_load(
            (ROOT / "data/research-integrations.yml").read_text()
        )["studies"][STUDY]
        self.study = (ROOT / "research" / STUDY).read_text()

    def test_denial_scope_and_positive_counterexample(self):
        denial = self.rows["REL-DE-STA-BERLIN-KFN-AKTENZUGANG-2025-001"]
        self.assertIn("320 angefordert/0 erhalten", denial["label"])
        self.assertIn("125/0", denial["label"])
        self.assertIn("keine Originalablehnung", denial["label"])
        self.assertEqual(denial["evidence_level"], "strong")
        positive = self.rows["REL-DE-LKA-BERLIN-TUB-ZFA-ALTFALL-2018-001"]
        self.assertEqual(positive["evidence_level"], "established")
        self.assertIn("SRC-DE-BT-NSU-192769-20180615", positive["sources"])
        self.assertIn(denial["id"], self.registry["relation_ids"])
        self.assertIn(positive["id"], self.registry["relation_ids"])

    def test_denominators_and_causal_limits(self):
        for phrase in ("265 Verfahren mit Anklage", "29,4 %", "14,7 %",
                       "53,2 % (141 Verfahren)", "15,8 %", "186 analysierten Urteilsschriften",
                       "3,7 Prozentpunkte", "keine isolierte Kausalwirkung"):
            self.assertIn(phrase, self.study)
        self.assertIn("bereinigter Unterschied nicht signifikant", self.rows[
            "REL-DE-RUB-NRW-VORURTEILSGEWALT-2024-001"]["label"])
        self.assertEqual(len(set(self.registry["relation_ids"])), 8)

if __name__ == "__main__":
    unittest.main()
