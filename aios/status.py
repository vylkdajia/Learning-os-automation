from __future__ import annotations

from pathlib import Path

from .config import AiosConfig


def count_md(path: Path) -> int:
    return len(list(path.rglob("*.md"))) if path.exists() else 0


def latest_md(path: Path) -> Path | None:
    files = list(path.rglob("*.md")) if path.exists() else []
    if not files:
        return None
    return max(files, key=lambda item: item.stat().st_mtime)


def system_status(config: AiosConfig) -> str:
    notes = count_md(config.local_root / "00_Inbox") + count_md(config.local_root / "01_Notes")
    viblo = count_md(config.local_root / config.viblo_drafts_dir)
    facebook = count_md(config.local_root / config.facebook_drafts_dir)
    review = latest_md(config.local_root / "05_Weekly_Reviews")
    unpublished = viblo + facebook
    lines = [
        "AI Learning OS status",
        f"Local root: {config.local_root}",
        f"Drive root: {config.drive_root}",
        f"rclone remote: {config.remote_name}:{config.remote_path}",
        f"Notes: {notes}",
        f"Viblo drafts: {viblo}",
        f"Facebook drafts: {facebook}",
        f"Latest weekly review: {review.name if review else 'none'}",
        f"Unpublished drafts: {unpublished}",
    ]
    return "\n".join(lines)
