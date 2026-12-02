"""Build the read-only atlas projection and validate all emitted destination URLs."""
from __future__ import annotations

from collections import Counter
from html.parser import HTMLParser
import importlib.util
import json
from pathlib import Path
from urllib.parse import urljoin, urlsplit

from mkdocs.structure.files import File, Files

_spec = importlib.util.spec_from_file_location("atlas_build_indexes", Path(__file__).with_name("build_indexes.py"))
if _spec is None or _spec.loader is None:
    raise RuntimeError("Cannot load atlas generator")
indexes = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(indexes)

ASSET = "assets/atlas-data.json"
BASE = "https://atlas.invalid/generated/atlas/"


def on_files(files: Files, config, **kwargs) -> Files:
    if not config.use_directory_urls:
        raise ValueError("The atlas uses MkDocs directory URLs")
    if any(file.src_uri == ASSET for file in files):
        raise ValueError("The atlas index is a build artifact, not an editable docs file")
    titles = {}
    for file in files:
        if file.src_uri.startswith("research/") and file.src_uri != "research/index.md":
            for line in file.content_string.splitlines():
                if line.startswith("# "):
                    titles[file.src_uri.removeprefix("research/")] = line[2:].strip()
                    break
    data = indexes.DATA
    projection = indexes.render_atlas_data(
        indexes.records(),
        indexes.load_yaml(data / "entities.yml")["entities"],
        indexes.load_yaml(data / "relations.yml")["relations"],
        indexes.load_yaml(data / "sources.yml")["sources"],
        indexes.load_yaml(data / "mechanisms.yml")["mechanisms"],
        indexes.load_yaml(data / "research-integrations.yml").get("studies", {}),
        study_titles=titles,
    )
    files.append(File.generated(config, ASSET, content=projection))
    return files


class AnchorIndex(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = Counter()

    def handle_starttag(self, tag, attrs):
        self.ids.update(value for key, value in attrs if key == "id" and value)


def check_atlas_targets(site: Path) -> int:
    data = json.loads((site / ASSET).read_text(encoding="utf-8"))
    seen = {}
    count = 0
    for group in ("cases", "claims", "sources", "studies", "relations"):
        for key, record in data[group].items():
            url = urlsplit(urljoin(BASE, record["url"]))
            if url.scheme != "https" or url.netloc != "atlas.invalid":
                raise ValueError(f"Unexpected atlas destination: {key}: {record['url']}")
            page = site / url.path.lstrip("/") / "index.html"
            if not page.is_file():
                raise ValueError(f"Missing atlas destination: {key}: {page}")
            if url.fragment:
                if page not in seen:
                    parser = AnchorIndex()
                    parser.feed(page.read_text(encoding="utf-8"))
                    seen[page] = parser.ids
                if seen[page][url.fragment] != 1:
                    raise ValueError(f"Missing or nonunique atlas anchor: {key}: {url.fragment}")
            count += 1
    return count


def on_post_build(config, **kwargs):
    check_atlas_targets(Path(config.site_dir))
