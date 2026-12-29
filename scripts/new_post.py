"""Create a private local draft from the shared AstroPaper template."""

import argparse
from datetime import date
import json
from pathlib import Path
import re
import unicodedata

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("title")
    title = parser.parse_args().title.strip()
    normalized = unicodedata.normalize("NFKD", title.casefold().replace("ı", "i"))
    ascii_title = normalized.encode("ascii", "ignore").decode()
    slug = re.sub(r"[^a-z0-9]+", "-", ascii_title).strip("-")
    if not slug:
        parser.error("Choose a title that includes a letter or number usable in an ASCII URL.")
    if (ROOT / "posts" / slug).exists():
        parser.error(f"posts/{slug} already exists.")
    template = (ROOT / "templates/article.md").read_text(encoding="utf-8")
    content = template.replace("pubDatetime: YYYY-MM-DD", f"pubDatetime: {date.today()}", 1)
    content = content.replace('"Article title"', json.dumps(title, ensure_ascii=False), 1)
    draft = ROOT / "drafts" / slug
    draft.parent.mkdir(exist_ok=True)
    try:
        draft.mkdir()
    except FileExistsError:
        parser.error(f"drafts/{slug} already exists.")
    (draft / "index.md").write_text(content, encoding="utf-8")
    print(f"Created drafts/{slug}/index.md\n"
          f"After review, move drafts/{slug} to posts/{slug}, set draft: false, "
          "then commit and push to main.")


if __name__ == "__main__":
    main()
