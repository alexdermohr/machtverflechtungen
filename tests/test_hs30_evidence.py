"""Regression tests for the independently reviewed HS-30 evidence boundaries."""
from pathlib import Path
import unittest

import yaml


ROOT = Path(__file__).resolve().parents[1]


def records(name):
    data = yaml.safe_load((ROOT / "data" / (name + ".yml")).read_text(encoding="utf-8"))
    return {entry["id"]: entry for entry in data[name]}


class HS30EvidenceRegressions(unittest.TestCase):
    def test_unresolved_given_name_not_encoded_as_identity(self):
        entities = records("entities")
        relations = records("relations")
        key = "PER-CH-KRAEMER-HISPANO-SUIZA"
        self.assertIn("Vorname ungeklärt", entities[key]["name"])
        self.assertNotIn("PER-CH-CONRADO-KRAEMER", entities)
        self.assertEqual(relations["REL-HS30-013"]["to"], key)
        self.assertEqual(relations["REL-HS30-014"]["from"], key)

    def test_reported_payment_not_strongly_established(self):
        self.assertEqual(records("relations")["REL-HS30-020"]["evidence_level"], "plausible")

    def test_membership_start_not_inferred_from_other_events(self):
        self.assertNotIn("period", records("relations")["REL-HS30-022"])

    def test_historical_bmi_anchor_covers_both_years(self):
        entities = records("entities")
        relations = records("relations")
        self.assertIn("1952–1953", entities["ORG-DE-BMI"]["name"])
        for rid in ("REL-HS30-023", "REL-HS30-024"):
            self.assertIn("ORG-DE-BMI", (relations[rid]["from"], relations[rid]["to"]))

    def test_representation_start_not_inferred_from_hs30_negotiations(self):
        self.assertNotIn("period", records("relations")["REL-HS30-014"])

    def test_wight_country_does_not_assume_octogon_membership(self):
        self.assertEqual(set(records("entities")["PER-US-WIGHT-OCTOGON"]["countries"]), {"US", "CH"})

    def test_holzapfel_majority_and_dissent_both_visible(self):
        edge = records("relations")["REL-HS30-016"]
        self.assertIn("Ausschussmehrheit (S. 115)", edge["label"])
        self.assertIn("Minderheit bestreitet", edge["label"])
        self.assertEqual(edge["evidence_level"], "plausible")

    def test_source_locator_covers_cited_pages(self):
        locator = records("sources")["SRC-HS30-BT-V4527"]["locator"]
        for pages in ("S. 5,", "65–66", "100–119"):
            self.assertIn(pages, locator)

    def test_unverified_cia_copy_is_not_strong_evidence(self):
        source = records("sources")["SRC-HS30-CIA-CATIDE-19651102"]
        self.assertIn("nicht eine verifizierte Bildfassung", source["notes"])
        self.assertEqual(records("relations")["REL-HS30-WIG-001"]["evidence_level"], "plausible")

    def test_mandate_start_not_inferred_from_contracts(self):
        self.assertNotIn("period", records("relations")["REL-HS30-021"])

    def test_reported_intermediation_not_strongly_established(self):
        edge = records("relations")["REL-HS30-024"]
        self.assertEqual(edge["evidence_level"], "plausible")
        self.assertNotIn("period", edge)
        self.assertIn("03.09.1953", edge["label"])

    def test_winsemius_activity_countries_are_qualified(self):
        entity = records("entities")["PER-NL-ALBERT-WINSEMIUS"]
        self.assertEqual(set(entity["countries"]), {"NL", "CH", "DE", "SG"})
        self.assertIn("Tätigkeitsorte", entity["notes"])
        self.assertIn("nicht Staatsangehörigkeiten", entity["notes"])

    def test_reported_transaction_location_not_person_country(self):
        self.assertEqual(set(records("entities")["PER-NL-JD-VAN-OENEN"]["countries"]), {"NL", "SG"})
