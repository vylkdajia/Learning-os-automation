from __future__ import annotations

import shutil
from pathlib import Path

from .config import AiosConfig, ensure_config
from .utils import ensure_dir


DATA_DIRS = [
    "00_Inbox",
    "01_Notes",
    "01_Notes/Computer_Science",
    "01_Notes/Programming",
    "01_Notes/AI",
    "01_Notes/Math",
    "01_Notes/Physics",
    "01_Notes/Japanese",
    "02_Projects",
    "03_Blog_Drafts",
    "03_Blog_Drafts/Viblo",
    "03_Blog_Drafts/Facebook",
    "03_Blog_Drafts/Long_Form",
    "04_Publication_Tracker",
    "05_Weekly_Reviews",
    "06_Templates",
    "07_Assets",
    "07_Assets/images",
    "07_Assets/diagrams",
    "07_Assets/screenshots",
    "08_Backups",
]


TRACKER_FILES = {
    "04_Publication_Tracker/content-calendar.md": "# Content Calendar\n\n| Date | Type | Title | Source | Draft | Status | Next Action |\n|---|---|---|---|---|---|---|\n",
    "04_Publication_Tracker/published-posts.md": "# Published Posts\n\n| Date | Platform | Title | URL | Notes |\n|---|---|---|---|---|\n",
    "04_Publication_Tracker/ideas.md": "# Ideas\n\n- \n",
}


def initialize(config: AiosConfig, repo_root: Path) -> list[Path]:
    created: list[Path] = []
    for directory in DATA_DIRS:
        path = config.local_root / directory
        before = path.exists()
        ensure_dir(path)
        if not before:
            created.append(path)

    for rel_path, content in TRACKER_FILES.items():
        path = config.local_root / rel_path
        if not path.exists():
            ensure_dir(path.parent)
            path.write_text(content, encoding="utf-8")
            created.append(path)

    readme = config.local_root / "README.md"
    if not readme.exists():
        readme.write_text("# AI Learning OS Data\n\nPrivate learning notes, drafts, projects, and reviews.\n", encoding="utf-8")
        created.append(readme)

    template_dest = config.local_root / "06_Templates"
    for template in (repo_root / "templates").glob("*.md"):
        dest = template_dest / template.name
        if not dest.exists():
            shutil.copyfile(template, dest)
            created.append(dest)

    config_file = ensure_config(config.local_root)
    created.append(config_file)
    return created
