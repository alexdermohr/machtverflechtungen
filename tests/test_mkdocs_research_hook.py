"""Integration and adversarial checks for Git-revision-bound MkDocs pages."""
from __future__ import annotations

import posixpath
import re
import subprocess
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from mkdocs.config import load_config
from mkdocs.structure.files import Files, InclusionLevel

from scripts import mkdocs_research_hook as hook

ROOT = Path(__file__).resolve().parents[1]


def git(repo: Path, *args: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(repo), *args], stderr=subprocess.PIPE)


def committed_study_names(repo: Path = ROOT) -> set[str]:
    """An independent Git-tree oracle, not the hook's selection function."""
    entries = git(repo, "ls-tree", "-r", "-z", "HEAD", "--", "research")
    names = set()
    for entry in entries.split(b"\0"):
        if not entry:
            continue
        metadata, filename = entry.split(b"\t", 1)
        mode, object_type, _oid = metadata.split()
        path = filename.decode("utf-8")
        if (
            path.startswith("research/")
            and path.count("/") == 1
            and path.endswith(".md")
            and mode in (b"100644", b"100755")
            and object_type == b"blob"
        ):
            names.add(path.removeprefix("research/"))
    return names


class ResearchPagesTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.config = load_config(config_file=str(ROOT / "mkdocs.yml"))
        # File.generated() expects the active MkDocs plugin event context.
        cls.config.plugins._current_plugin = "hooks"

    def generated(self):
        return hook.on_files(Files([]), self.config)

    def test_every_committed_study_is_published_exactly_once(self):
        expected = committed_study_names()
        self.assertGreater(len(expected), 0)
        files = self.generated()
        uris = [file.src_uri for file in files]
        self.assertEqual(len(uris), len(set(uris)))
        self.assertEqual(
            set(uris),
            {"research/index.md", *(f"research/{name}" for name in expected)},
        )
        revision = git(ROOT, "rev-parse", "HEAD").decode().strip()
        for name in expected:
            file = next(item for item in files if item.src_uri == f"research/{name}")
            # Confirm independently that the site reads Git's blob bytes, not
            # a path which could contain staged or uncommitted changes.
            self.assertEqual(file.content_string, git(ROOT, "show", f"HEAD:research/{name}").decode())
            self.assertEqual(file.edit_uri, f"blob/{revision}/research/{name}")
            self.assertEqual(file.inclusion, InclusionLevel.NOT_IN_NAV)
        self.assertFalse((ROOT / "docs" / "research").exists())

    def test_dynamic_index_contains_every_committed_original(self):
        index = next(
            file for file in self.generated() if file.src_uri == "research/index.md"
        ).content_string
        expected = committed_study_names()
        self.assertIn(f"**{len(expected)} versionierte Studien**", index)
        revision = git(ROOT, "rev-parse", "HEAD").decode().strip()
        self.assertIn(f"**Git-Revision:** `{revision}`", index)
        for name in expected:
            self.assertIn(f"]({name})", index)
            self.assertIn(hook.GITHUB_ROOT + f"blob/{revision}/research/{name}", index)

    def test_topic_groups_are_linkable_and_cover_every_study(self):
        index = next(
            file for file in self.generated() if file.src_uri == "research/index.md"
        ).content_string
        names = committed_study_names()
        for name in names:
            with self.subTest(study=name):
                self.assertEqual(index.count(f"]({name})"), 1)
        self.assertIn("## Themenübersicht", index)
        for label, anchor, _prefixes in hook.STUDY_GROUPS:
            if any(hook.study_group(name) == anchor for name in names):
                self.assertIn(f"[{label}](#{anchor})", index)
                self.assertIn(f"## {label} {{ #{anchor} }}", index)
        self.assertEqual(
            sum(len([name for name in names if hook.study_group(name) == anchor])
                for _label, anchor, _prefixes in hook.STUDY_GROUPS)
            + sum(hook.study_group(name) == hook.OTHER_STUDIES[1] for name in names),
            len(names),
        )
        self.assertIn("[Fallakten nach Themen](../faelle/index.md)", index)
        self.assertEqual(hook.study_group("ein-neues-thema-2099.md"), hook.OTHER_STUDIES[1])

    def test_cross_sector_studies_have_specific_topic_groups(self):
        examples = {
            "p2-rizzoli-corriere-ambrosiano-mediensteuerung-1975-1984.md": "geheimbuende-banken",
            "bcci-cia-treasury-first-american-1972-1998.md": "geheimbuende-banken",
            "angolagate-sonangol-zts-osos-brenco-bank-justiz-1993-2015.md": "krieg-und-finanzierung",
            "jeffrey-sachs-cia-chile-itt-el-mercurio-guatemala-1952-1975.md": "krieg-und-finanzierung",
            "jeffrey-sachs-banken-el-mercurio-cia-chile-1970-1974.md": "krieg-und-finanzierung",
            "woolsey-wirtschaftsaufklaerung-osac-sivam-1985-2008.md": "krieg-und-finanzierung",
            "l3-titan-lehman-staatsauftraege-exportaufsicht-1997-2007.md": "krieg-und-finanzierung",
            "titan-benin-bct-banken-vergleich-1996-2005.md": "krieg-und-finanzierung",
            "riggs-pinochet-banken-aufsicht-medien-1981-2012.md": "geheimbuende-banken",
            "riggs-aequatorialguinea-oelkonzerne-1995-2005.md": "geheimbuende-banken",
            "udo-ulfkotte-bnd-faz-cia-medien-1976-2026.md": "medieneinfluss",
            "ulfkotte-glenn-miller-geheimakten-belegpruefung-1944-1997.md": "quellenkritik",
            "wilhelm-classen-naumann-cia-bnd-archivspuren-1934-1967.md": "nachrichtendienste",
            "okkultismus-geheimbuende-machtverflechtungen-2026-10-26.md": "geheimbuende-banken",
            "epstein-20-todesfaelle-quellenpruefung-2012-2026.md": "missbrauch-justiz",
            "riggs-obiang-gerichtsverfahren-vermoegensrueckfuehrung-2014-2026.md": "geheimbuende-banken",
            "riggs-obiang-korrespondenzbanken-aufsicht-2001-2010.md": "geheimbuende-banken",
            "dutroux-parlament-nihoul-netzwerke-1986-2026.md": "missbrauch-justiz",
        }
        for name, expected in examples.items():
            with self.subTest(study=name):
                self.assertEqual(hook.study_group(name), expected)

    def test_compact_index_keeps_every_relation_accessible_in_study(self):
        files = self.generated()
        index = next(file for file in files if file.src_uri == "research/index.md").content_string
        registry = hook.read_registry(ROOT)
        checked = 0
        for study in files:
            if study.src_uri == "research/index.md":
                continue
            name = study.src_uri.removeprefix("research/")
            decision = registry.get(name, {})
            if decision.get("status") != "network":
                continue
            ids = decision["relation_ids"]
            label = "1 Beziehung" if len(ids) == 1 else f"{len(ids)} Beziehungen"
            self.assertIn(f"[{label}]({name}#netzwerkzuordnung)", index)
            rendered = hook.on_page_markdown(study.content_string, SimpleNamespace(file=study))
            self.assertIn('id="netzwerkzuordnung"', rendered)
            for relation_id in ids:
                self.assertIn(f"../generated/network.md#{relation_id.lower()}", rendered)
            checked += 1
        self.assertGreater(checked, 0)

    def test_study_footer_leads_back_to_research_and_methodology(self):
        files = self.generated()
        study = next(file for file in files if file.src_uri != "research/index.md")
        rendered = hook.on_page_markdown(
            study.content_string, SimpleNamespace(file=study)
        )
        self.assertIn("[Zur Studienübersicht](index.md)", rendered)
        self.assertIn("[Methodik](../methodik.md)", rendered)

    def test_untracked_staged_dirty_nested_and_symlink_studies_are_excluded(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            research = repo / "research"
            research.mkdir()
            (repo / "data").mkdir()
            (repo / "data" / "research-integrations.yml").write_text("studies: {}\n")
            (research / "tracked.md").write_text("# Committed title\n\nCommitted body\n")
            nested = research / "nested"
            nested.mkdir()
            (nested / "not-top-level.md").write_text("# Nested\n")
            (research / "symlink.md").symlink_to("tracked.md")
            git(repo, "init", "-q")
            git(repo, "add", "research")
            git(
                repo, "-c", "user.name=Test", "-c", "user.email=test@example.invalid",
                "commit", "-qm", "Committed research",
            )
            # These inputs are deliberately *not* part of HEAD:
            (research / "draft.md").write_text("# Untracked draft\n")
            (research / "staged.md").write_text("# Staged draft\n")
            git(repo, "add", "research/staged.md")
            (research / "tracked.md").write_text("# Dirty title\n\nLocally modified body\n")

            self.assertEqual(committed_study_names(repo), {"tracked.md"})
            with patch.object(hook, "ROOT", repo):
                files = self.generated()
            self.assertEqual(
                {file.src_uri for file in files},
                {"research/index.md", "research/tracked.md"},
            )
            study = next(file for file in files if file.src_uri == "research/tracked.md")
            index = next(file for file in files if file.src_uri == "research/index.md")
            self.assertEqual(study.content_string, "# Committed title\n\nCommitted body\n")
            self.assertEqual(study.inclusion, InclusionLevel.NOT_IN_NAV)
            self.assertEqual(study.edit_uri, f"blob/{git(repo, 'rev-parse', 'HEAD').decode().strip()}/research/tracked.md")
            self.assertIn("**1 versionierte Studien**", index.content_string)
            self.assertIn("Committed title", index.content_string)
            for excluded in ("draft", "staged", "symlink", "not-top-level", "Dirty"):
                self.assertNotIn(excluded, index.content_string)
            self.assertNotIn("Locally modified body", study.content_string)

    def test_unsafe_committed_study_filename_fails_closed(self):
        # Non-ASCII and whitespace would be URL-escaped in Markdown links
        # without matching the raw MkDocs generated page source URI.
        for unsafe_name in ("überblick.md", "draft name.md", "rate%25.md"):
            with self.subTest(name=unsafe_name), tempfile.TemporaryDirectory() as tmp:
                repo = Path(tmp)
                research = repo / "research"
                research.mkdir()
                (research / "valid.md").write_text("# Valid\n", encoding="utf-8")
                (research / unsafe_name).write_text("# Unsafe slug\n", encoding="utf-8")
                git(repo, "init", "-q")
                git(repo, "add", "research")
                git(repo, "-c", "user.name=Test", "-c", "user.email=test@example.invalid",
                    "commit", "-qm", "Committed research")
                with patch.object(hook, "ROOT", repo):
                    with self.assertRaisesRegex(ValueError, "Unsafe committed research filename"):
                        self.generated()

    def test_committed_index_filename_cannot_replace_generated_catalog(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            research = repo / "research"
            research.mkdir()
            (research / "valid.md").write_text("# Valid\n", encoding="utf-8")
            (research / "index.md").write_text("# Colliding source\n", encoding="utf-8")
            git(repo, "init", "-q")
            git(repo, "add", "research")
            git(repo, "-c", "user.name=Test", "-c", "user.email=test@example.invalid",
                "commit", "-qm", "Committed research")
            with patch.object(hook, "ROOT", repo):
                with self.assertRaisesRegex(ValueError, "research/index.md conflicts"):
                    self.generated()

    def test_no_git_revision_fails_closed_instead_of_publishing_local_drafts(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            (repo / "research").mkdir()
            (repo / "research" / "draft.md").write_text("# Private draft\n")
            with patch.object(hook, "ROOT", repo):
                with self.assertRaises(RuntimeError):
                    self.generated()

    def test_every_relative_markdown_link_resolves_in_site(self):
        files = self.generated()
        uris = {file.src_uri for file in files}
        for file in files:
            if file.src_uri == "research/index.md":
                content = file.content_string
            else:
                content = hook.on_page_markdown(
                    file.content_string, SimpleNamespace(file=file)
                )
                self.assertIn(hook.GITHUB_ROOT + file.edit_uri, content)

            for url in re.findall(r"\]\(([^)]+)\)", content):
                url = url.split("#", 1)[0].split("?", 1)[0]
                if not url.endswith(".md") or "://" in url:
                    continue
                target = posixpath.normpath(posixpath.join("research", url))
                self.assertTrue(
                    target in uris or (ROOT / "docs" / target).is_file(),
                    f"Unresolvable link in {file.src_uri}: {url} => {target}",
                )

    def test_case_anchor_prefers_dedicated_heading_with_indentation(self):
        for indent in ("", "    "):
            with self.subTest(indent=indent):
                marker = chr(96) + "CLM-X-001" + chr(96)
                summary = "- **" + marker + " — summary.**"
                markdown = "# Case\n\n" + summary + "\n\n" + indent + "### " + marker + "\n\n" + indent + "Detailed evidence.\n"
                page = SimpleNamespace(
                    file=SimpleNamespace(src_uri="faelle/de/example.md"),
                    meta={"type": "case", "id": "CASE-X", "claims": [{"id": "CLM-X-001"}]},
                )
                rendered = hook.on_page_markdown(markdown, page)
                anchor = '<a id="claim-clm-x-001"></a>'
                self.assertEqual(rendered.count(anchor), 1)
                self.assertIn(indent + "### " + anchor + marker, rendered)
                self.assertIn(summary, rendered)
                fallback = hook.on_page_markdown("# Case\n\n" + summary + "\n", page)
                self.assertIn("- **" + anchor + marker, fallback)

    def test_non_research_pages_are_unchanged(self):
        unchanged = hook.on_page_markdown(
            "# Source index", SimpleNamespace(file=SimpleNamespace(src_uri="quellen/index.md"))
        )
        self.assertIsNone(unchanged)


if __name__ == "__main__":
    unittest.main()