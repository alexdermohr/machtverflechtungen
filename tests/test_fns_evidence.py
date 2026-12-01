"""Regression tests for the FNS/IIB evidence boundaries."""
from pathlib import Path
import unittest

import yaml


ROOT = Path(__file__).resolve().parents[1]
STUDY = ROOT / "research" / "flick-nau-fns-schweizer-rechtshilfe-1972-2002.md"


def records(name):
    data = yaml.safe_load((ROOT / "data" / (name + ".yml")).read_text(encoding="utf-8"))
    return {entry["id"]: entry for entry in data[name]}


class FNSEvidenceRegressions(unittest.TestCase):
    def test_study_has_real_final_newline(self):
        raw = STUDY.read_bytes()
        self.assertTrue(raw.endswith(b"\n"))
        self.assertFalse(raw.rstrip().endswith(b"\\n"))

    def test_catalogue_uses_document_date(self):
        self.assertEqual(str(records("sources")["SRC-DE-FLICK-FNS-IIB-KALLIOPE-1952"]["date"]), "1952-03-10")

    def test_bpb_funding_does_not_infer_specific_corroboration_from_context(self):
        self.assertEqual(records("relations")["REL-DE-FLICK-FNS-030"]["sources"], ["SRC-DE-FLICK-FNS-IIB-SPENGLER-1982"])

    def test_observation_date_not_inferred_as_start(self):
        relations = records("relations")
        for rid in ("REL-DE-FLICK-FNS-025", "REL-DE-FLICK-FNS-027", "REL-DE-FLICK-FNS-030"):
            self.assertNotIn("period", relations[rid])
