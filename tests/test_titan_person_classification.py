from pathlib import Path
import unittest
import yaml

ROOT = Path(__file__).resolve().parents[1]


class TitanPersonClassificationTests(unittest.TestCase):
    def test_titan_entities_use_person_type(self):
        data = yaml.safe_load((ROOT / "data/entities.yml").read_text(encoding="utf-8"))
        entities = {item["id"]: item for item in data["entities"]}
        ids = ['PER-BJ-TITAN-AGENT-2001', 'PER-US-STEVEN-LYNWOOD-HEAD', 'PER-US-ALAN-WASHKOWITZ', 'PER-US-ROBERT-MILLARD', 'PER-US-GENE-W-RAY']
        for entity_id in ids:
            self.assertEqual("person", entities[entity_id]["type"], entity_id)
        content = (ROOT / "docs/generated/entities.md").read_text(encoding="utf-8")
        persons = content.split("## Personen", 1)[1].split("\n## ", 1)[0]
        for entity_id in ids:
            self.assertIn(entity_id, persons)
