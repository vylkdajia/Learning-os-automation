from __future__ import annotations

import re
import unicodedata
from datetime import date, datetime
from pathlib import Path


def today() -> date:
    return date.today()


def now_stamp() -> str:
    return datetime.now().strftime("%Y%m%d-%H%M%S")


def slugify(text: str) -> str:
    value = text.strip().lower().replace("đ", "d")
    value = unicodedata.normalize("NFKD", value)
    value = value.encode("ascii", "ignore").decode("ascii")
    value = re.sub(r"[^a-z0-9\s-]", "", value)
    value = re.sub(r"[\s_]+", "-", value)
    value = re.sub(r"-+", "-", value).strip("-")
    return value or "untitled"


def title_from_slug(slug: str) -> str:
    return slug.replace("-", " ").strip().title()


def ensure_dir(path: Path) -> Path:
    path.mkdir(parents=True, exist_ok=True)
    return path


def write_new_file(path: Path, content: str) -> Path:
    ensure_dir(path.parent)
    original = path
    counter = 2
    while path.exists():
        path = original.with_name(f"{original.stem}-{counter}{original.suffix}")
        counter += 1
    if path != original:
        print(f"Output file already exists. Writing alternate file instead: {path}")
    path.write_text(content, encoding="utf-8")
    return path


def read_markdown_title(path: Path) -> str:
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return title_from_slug(path.stem)


def relative_to_root(path: Path, root: Path) -> str:
    try:
        return str(path.relative_to(root))
    except ValueError:
        return str(path)
