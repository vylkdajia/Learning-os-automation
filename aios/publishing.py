from __future__ import annotations

from pathlib import Path
import re

from .config import AiosConfig
from .templates import render_template
from .utils import read_markdown_title, relative_to_root, today, write_new_file


def draft_stem(source: Path) -> str:
    return re.sub(r"^\d{4}-\d{2}-\d{2}-", "", source.stem)


def create_viblo_draft(config: AiosConfig, source: Path) -> Path:
    source = source.expanduser().resolve()
    if not source.is_file():
        raise FileNotFoundError(source)
    date_text = today().strftime(config.date_format)
    title = read_markdown_title(source)
    body = source.read_text(encoding="utf-8")
    path = config.local_root / config.viblo_drafts_dir / f"{date_text}-{draft_stem(source)}.md"
    content = render_template(
        "viblo-template.md",
        title=title,
        date=date_text,
        source_file=relative_to_root(source, config.local_root),
        note_body=body,
    )
    return write_new_file(path, content)


def create_facebook_draft(config: AiosConfig, source: Path) -> Path:
    source = source.expanduser().resolve()
    if not source.is_file():
        raise FileNotFoundError(source)
    date_text = today().strftime(config.date_format)
    title = read_markdown_title(source)
    body = source.read_text(encoding="utf-8")
    excerpt = "\n".join(line for line in body.splitlines() if line.strip())[:1200]
    path = config.local_root / config.facebook_drafts_dir / f"{date_text}-{draft_stem(source)}.md"
    content = render_template(
        "facebook-template.md",
        title=title,
        date=date_text,
        source_file=relative_to_root(source, config.local_root),
        article_excerpt=excerpt,
    )
    return write_new_file(path, content)
