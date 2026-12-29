"""Check the files consumed by readers, search engines and Pages before upload."""

import json
from pathlib import Path
import xml.etree.ElementTree as ET

site = Path("dist")
for name in ("index.html", "about/index.html", "posts/index.html", "favicon.svg", "og.png"):
    if not (site / name).stat().st_size:
        raise SystemExit(f"Empty output: {name}")

feed = ET.parse(site / "rss.xml")
if feed.find("channel/link") is None:
    raise SystemExit("Missing RSS channel link")
urls = {node.text for node in ET.parse(site / "sitemap-0.xml").findall(".//{*}loc")}
if "https://ardai.github.io/about/" not in urls:
    raise SystemExit("About page missing from sitemap")
if not json.loads((site / "pagefind/pagefind-entry.json").read_text())["languages"]:
    raise SystemExit("Empty search index")
for path in (".env", "drafts", "templates", "scripts", ".github", "plan.md", "README.md"):
    if (site / path).exists():
        raise SystemExit(f"Unexpected public output: {path}")
