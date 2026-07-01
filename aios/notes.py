from __future__ import annotations

from pathlib import Path

from .config import AiosConfig
from .templates import render_template
from .utils import slugify, today, write_new_file


def create_note(config: AiosConfig, topic: str) -> Path:
    date_text = today().strftime(config.date_format)
    slug = slugify(topic)
    path = config.local_root / "00_Inbox" / f"{date_text}-{slug}.md"
    content = render_template(
        "note-template.md",
        title=topic.strip(),
        date=date_text,
        topic=topic.strip(),
        language=config.default_language,
    )
    return write_new_file(path, content)
