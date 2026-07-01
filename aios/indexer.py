from __future__ import annotations

from pathlib import Path

from .config import AiosConfig
from .utils import ensure_dir, read_markdown_title, relative_to_root, today


def markdown_rows(paths: list[Path], root: Path, kind: str) -> list[str]:
    rows = []
    for path in sorted(paths):
        title = read_markdown_title(path)
        rows.append(f"| {today().isoformat()} | {kind} | {title} | [{relative_to_root(path, root)}]({relative_to_root(path, root)}) | Draft | |")
    return rows


def update_index(config: AiosConfig) -> list[Path]:
    root = config.local_root
    ensure_dir(root)
    notes = list((root / "00_Inbox").glob("*.md")) if (root / "00_Inbox").exists() else []
    viblo = list((root / config.viblo_drafts_dir).glob("*.md")) if (root / config.viblo_drafts_dir).exists() else []
    facebook = list((root / config.facebook_drafts_dir).glob("*.md")) if (root / config.facebook_drafts_dir).exists() else []
    reviews = list((root / "05_Weekly_Reviews").glob("*.md")) if (root / "05_Weekly_Reviews").exists() else []

    readme = root / "README.md"
    readme.write_text(
        "\n".join(
            [
                "# AI Learning OS Data",
                "",
                f"Updated: {today().isoformat()}",
                "",
                "## Counts",
                "",
                f"- Notes in inbox: {len(notes)}",
                f"- Viblo drafts: {len(viblo)}",
                f"- Facebook drafts: {len(facebook)}",
                f"- Weekly reviews: {len(reviews)}",
                "",
                "## Latest Files",
                "",
                *(f"- [{relative_to_root(path, root)}]({relative_to_root(path, root)})" for path in sorted(notes + viblo + facebook + reviews)[-20:]),
                "",
            ]
        ),
        encoding="utf-8",
    )

    tracker = root / "04_Publication_Tracker" / "content-calendar.md"
    ensure_dir(tracker.parent)
    rows = [
        "# Content Calendar",
        "",
        "| Date | Type | Title | File | Status | Next Action |",
        "|---|---|---|---|---|---|",
    ]
    rows.extend(markdown_rows(viblo, root, "Viblo"))
    rows.extend(markdown_rows(facebook, root, "Facebook"))
    tracker.write_text("\n".join(rows) + "\n", encoding="utf-8")

    published = root / "04_Publication_Tracker" / "published-posts.md"
    if not published.exists():
        published.write_text("# Published Posts\n\n| Date | Platform | Title | URL | Notes |\n|---|---|---|---|---|\n", encoding="utf-8")
    return [readme, tracker, published]
