from __future__ import annotations

from pathlib import Path

from .config import AiosConfig
from .templates import render_template
from .utils import ensure_dir, slugify, today


PROJECT_FILES = {
    "README.md": "project-template.md",
    "learning-log.md": "project-learning-log-template.md",
    "tasks.md": "project-tasks-template.md",
    "prompts.md": "project-prompts-template.md",
    "article-ideas.md": "project-article-ideas-template.md",
}


def create_project(config: AiosConfig, name: str) -> list[Path]:
    slug = slugify(name)
    project_dir = config.local_root / "02_Projects" / slug
    ensure_dir(project_dir)
    created: list[Path] = []
    for filename, template in PROJECT_FILES.items():
        path = project_dir / filename
        if path.exists():
            continue
        content = render_template(template, project_name=name.strip(), date=today().isoformat(), slug=slug)
        path.write_text(content, encoding="utf-8")
        created.append(path)
    return created
