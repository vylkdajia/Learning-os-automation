from __future__ import annotations

from datetime import timedelta
from pathlib import Path

from .config import AiosConfig
from .templates import render_template
from .utils import read_markdown_title, today, write_new_file


def week_bounds():
    current = today()
    start = current - timedelta(days=current.weekday())
    end = start + timedelta(days=6)
    return start, end


def create_weekly_review(config: AiosConfig) -> Path:
    start, end = week_bounds()
    year, week, _ = start.isocalendar()
    notes = []
    for directory in [config.local_root / "00_Inbox", config.local_root / "01_Notes"]:
        if directory.exists():
            for path in sorted(directory.rglob("*.md")):
                mtime = path.stat().st_mtime
                file_date = today().fromtimestamp(mtime)
                if start <= file_date <= end:
                    notes.append(path)

    note_lines = []
    for path in notes:
        title = read_markdown_title(path)
        note_lines.append(f"- [{title}](../{path.relative_to(config.local_root)})")

    content = render_template(
        "weekly-review-template.md",
        week=f"{year}-W{week:02d}",
        start_date=start.isoformat(),
        end_date=end.isoformat(),
        notes="\n".join(note_lines) if note_lines else "- No notes found for this week yet.",
    )
    path = config.local_root / "05_Weekly_Reviews" / f"{year}-W{week:02d}.md"
    return write_new_file(path, content)
