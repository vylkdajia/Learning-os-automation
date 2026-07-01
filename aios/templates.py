from __future__ import annotations

from pathlib import Path

PACKAGE_ROOT = Path(__file__).resolve().parent.parent
TEMPLATE_ROOT = PACKAGE_ROOT / "templates"


def load_template(name: str) -> str:
    path = TEMPLATE_ROOT / name
    return path.read_text(encoding="utf-8")


def render_template(name: str, **values: str) -> str:
    content = load_template(name)
    for key, value in values.items():
        content = content.replace("{{ " + key + " }}", value)
    return content
