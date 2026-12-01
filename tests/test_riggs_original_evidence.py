"""Guard facsimile scope, historical identity and non-additive finance claims."""
import unittest
from decimal import Decimal
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[1]

def records(name):
    return {row["id"]: row for row in yaml.safe_load(
        (ROOT / "data" / f"{name}.yml").read_text(encoding="utf-8")
    )[name]}

class RiggsOriginalEvidenceTests(unittest.TestCase):
    def test_partial_facsimile_does_not_certify_eight_transfers(self):
        rel = records("relations")
        src = "SRC-US-SENATE-HEARING-111-540-V1-FACSIMILE-2010"
        self.assertNotIn(src, rel["REL-RIGGS-POST-2004-028"]["sources"])
        for n in (12, 13):
            row = rel[f"REL-RIGGS-ORIGINAL-{n:03}"]
            self.assertIn(src, row["sources"])
            self.assertEqual("strong", row["evidence_level"])
            self.assertIn("keine Addition", row["label"])

    def test_historical_firm_identity_covers_2005_and_2006(self):
        key = "ORG-US-SIDLEY-AUSTIN-2006"
        self.assertIn("2005–2006", records("entities")[key]["name"])
        for n in (1, 4, 5, 6, 7, 8):
            row = records("relations")[f"REL-RIGGS-ORIGINAL-{n:03}"]
            self.assertIn(key, (row["from"], row["to"]))
        self.assertIn("keine allgemeine Herkunftsbescheinigung", records("entities")[key]["notes"])

    def test_documented_arithmetic_without_double_counting(self):
        D = Decimal
        self.assertEqual(D("1100000"), sum(map(D, ["10300000", "29542000", "33799999.99", "145476.50"])) - D("72687476.49"))
        self.assertEqual(D("21086523.97"), sum(map(D, ["19570635.18", "250000", "265887.53", "100001.26", "900000"])))
        self.assertEqual(D("799698.31"), 2 * D("199943") + D("199906.21") + D("199906.10"))
        study = (ROOT / "research/riggs-obiang-korrespondenzbanken-aufsicht-2001-2010.md").read_text(encoding="utf-8")
        self.assertIn("Keine heimliche Zusatzüberweisung", study)
        self.assertIn("Teil/Überlappung", study)
