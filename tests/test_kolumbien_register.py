import unittest
from pathlib import Path

import yaml


class ColombiaEvidence(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        path = Path(__file__).resolve().parents[1] / "data/relations.yml"
        cls.edges = {
            r["id"]: r for r in yaml.safe_load(path.read_text())["relations"]
            if r["id"].startswith("REL-CO-KOL-")
        }

    def test_bid_is_not_an_award_or_payment(self):
        bids = [r for r in self.edges.values() if r["from"] == "ORG-CO-UT-IDC-2027"]
        self.assertEqual([r["type"] for r in bids], ["registered_bid"])
        self.assertIn("SRC-CO-KOL-BID", bids[0]["sources"])
        members = [r for r in self.edges.values() if r["to"] == "ORG-CO-UT-IDC-2027"]
        self.assertEqual(len(members), 3)
        self.assertEqual({r["from"] for r in members}, {
            "ORG-IDNET-TGS-GUERNSEY", "ORG-CO-KOL-TPS", "ORG-CO-KOL-SECURID"
        })
        for edge in members:
            self.assertIn("SRC-CO-KOL-GROUP", edge["sources"])
            self.assertNotIn("period", edge)

    def test_operator_and_authority_are_not_payment_equivalents(self):
        metro = [r for r in self.edges.values() if r["from"] == "ORG-CO-METRO-OPERADOR"]
        self.assertEqual({(r["type"], r["to"]) for r in metro}, {
            ("reported_settlement_payment", "ORG-CO-CHA-METRO"),
            ("reported_complaint_withdrawal", "ORG-CO-SIC"),
        })
        for edge in metro:
            self.assertEqual(edge["sources"], ["SRC-CO-KOL-METRO"])
