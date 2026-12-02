"""Public atlas projection must be lossless, typed, deterministic and source-bound."""
from __future__ import annotations

import json
from pathlib import Path
import shutil
import subprocess
import unittest

from scripts import build_indexes as b


class AtlasTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cases = b.records()
        cls.entities = b.load_yaml(b.DATA / "entities.yml")["entities"]
        cls.relations = b.load_yaml(b.DATA / "relations.yml")["relations"]
        cls.sources = b.load_yaml(b.DATA / "sources.yml")["sources"]
        cls.mechanisms = b.load_yaml(b.DATA / "mechanisms.yml")["mechanisms"]
        cls.studies = b.load_yaml(b.DATA / "research-integrations.yml")["studies"]
        cls.payload = b.render_atlas_data(
            cls.cases, cls.entities, cls.relations, cls.sources, cls.mechanisms, cls.studies,
        )
        cls.atlas = json.loads(cls.payload)

    def test_exact_projection_and_deterministic_bytes(self):
        atlas = self.atlas
        self.assertEqual(atlas["schema"], "machtverflechtungen-atlas.v1")
        self.assertEqual(
            self.payload,
            b.render_atlas_data(self.cases, self.entities, self.relations, self.sources, self.mechanisms, self.studies),
        )
        self.assertEqual(set(atlas["nodes"]), {e["id"] for e in self.entities} | {
            m["id"] for m, _ in self.cases
        })
        self.assertEqual(set(atlas["relations"]), {r["id"] for r in self.relations})
        self.assertEqual(set(atlas["sources"]), {s["id"] for s in self.sources})
        self.assertEqual(set(atlas["claims"]), {
            c["id"] for m, _ in self.cases for c in m["claims"]
        })
        for relation in self.relations:
            edge = atlas["relations"][relation["id"]]
            for key, value in relation.items():
                self.assertEqual(edge[key], value, (relation["id"], key))
            for endpoint in ("from", "to"):
                self.assertIn(edge[endpoint], atlas["nodes"])
            for source in edge["sources"]:
                self.assertIn(source, atlas["sources"])
            for claim in edge["claim_ids"]:
                self.assertIn(claim, atlas["claims"])

    def test_case_membership_and_study_references_are_not_edges(self):
        atlas = self.atlas
        for meta, path in self.cases:
            case = atlas["cases"][meta["id"]]
            self.assertEqual(case["url"], b.atlas_href(path))
            self.assertEqual(case["actors"], meta["actors"])
            for actor in meta["actors"]:
                self.assertIn(meta["id"], atlas["nodes"][actor]["cases"])
        expected = {name: decision["relation_ids"] for name, decision in self.studies.items()
                    if decision["status"] == "network"}
        self.assertEqual(set(expected), set(atlas["studies"]))
        for name, relation_ids in expected.items():
            study = atlas["studies"][name]
            self.assertEqual(study["relations"], relation_ids)
            self.assertEqual(study["url"], b.atlas_href("research/" + name))
            for key in relation_ids:
                self.assertIn(name, atlas["relations"][key]["studies"])
        for edge in atlas["relations"].values():
            self.assertEqual(set(edge["studies"]), {
                name for name, ids in expected.items() if edge["id"] in ids
            })

    def test_generated_links_keep_original_targets_and_fallbacks(self):
        entities = b.render_entities(self.entities, self.relations)
        network = b.render_network(self.cases, self.entities, self.relations)
        sources = b.render_sources(self.sources, self.relations)
        for node in self.entities:
            self.assertIn(f'../atlas/#focus={node["id"]}"', entities)
        for relation in self.relations:
            key = relation["id"]
            self.assertIn(f'<a id="{key.lower()}"></a>', network)
            self.assertIn(f'../atlas/#focus={relation["from"]}&amp;relation={key}"', network)
            for src in relation["sources"]:
                self.assertIn(f'../generated/atlas/#source={src}"', sources)
                self.assertIn(f'<a id="{src.lower()}"></a>', sources)
        page = b.render_atlas(self.relations)
        self.assertIn('id="mv-atlas"', page)
        for fallback in ("entities.md", "network.md", "network-graph.md",
                         "../research/index.md", "../quellen/index.md"):
            self.assertIn(f"]({fallback})", page)

    def test_javascript_syntax(self):
        node = shutil.which("node")
        if not node:
            self.skipTest("Node not installed")
        result = subprocess.run(
            [node, "--check", str(b.DOCS / "assets" / "atlas.js")],
            capture_output=True, text=True, timeout=15,
        )
        self.assertEqual(result.returncode, 0, result.stderr)


if __name__ == "__main__":
    unittest.main()
