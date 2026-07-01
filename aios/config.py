from __future__ import annotations

import os
import tomllib
from dataclasses import dataclass
from pathlib import Path


CONFIG_DIR_ENV = "AIOS_CONFIG_DIR"
LOCAL_ROOT_ENV = "AIOS_LOCAL_ROOT"


@dataclass(frozen=True)
class AiosConfig:
    local_root: Path
    drive_root: Path
    remote_name: str
    remote_path: str
    default_language: str
    date_format: str
    auto_sync_after_create: bool
    create_draft_only: bool
    viblo_drafts_dir: str
    facebook_drafts_dir: str


def config_dir() -> Path:
    if custom := os.environ.get(CONFIG_DIR_ENV):
        return Path(custom).expanduser()
    xdg_config = os.environ.get("XDG_CONFIG_HOME")
    if xdg_config:
        return Path(xdg_config).expanduser() / "aios"
    return Path.home() / ".config" / "aios"


def config_path() -> Path:
    return config_dir() / "config.toml"


def default_local_root() -> Path:
    if custom := os.environ.get(LOCAL_ROOT_ENV):
        return Path(custom).expanduser()
    return Path.cwd() / "data"


def default_config_text(local_root: Path | None = None) -> str:
    local = local_root or default_local_root()
    user_home = Path.home()
    return f"""[paths]
local_root = "{local}"
drive_root = "{user_home}/Drive/AI-Learning-OS"

[rclone]
remote_name = "gdrive"
remote_path = "AI-Learning-OS"

[behavior]
default_language = "vi"
date_format = "%Y-%m-%d"
auto_sync_after_create = false
create_draft_only = true

[publishing]
viblo_drafts_dir = "03_Blog_Drafts/Viblo"
facebook_drafts_dir = "03_Blog_Drafts/Facebook"
"""


def ensure_config(local_root: Path | None = None) -> Path:
    path = config_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        path.write_text(default_config_text(local_root), encoding="utf-8")
    return path


def load_config() -> AiosConfig:
    path = ensure_config()
    raw = tomllib.loads(path.read_text(encoding="utf-8"))
    paths = raw.get("paths", {})
    rclone = raw.get("rclone", {})
    behavior = raw.get("behavior", {})
    publishing = raw.get("publishing", {})
    return AiosConfig(
        local_root=Path(paths.get("local_root", default_local_root())).expanduser(),
        drive_root=Path(paths.get("drive_root", "~/Drive/AI-Learning-OS")).expanduser(),
        remote_name=str(rclone.get("remote_name", "gdrive")),
        remote_path=str(rclone.get("remote_path", "AI-Learning-OS")),
        default_language=str(behavior.get("default_language", "vi")),
        date_format=str(behavior.get("date_format", "%Y-%m-%d")),
        auto_sync_after_create=bool(behavior.get("auto_sync_after_create", False)),
        create_draft_only=bool(behavior.get("create_draft_only", True)),
        viblo_drafts_dir=str(publishing.get("viblo_drafts_dir", "03_Blog_Drafts/Viblo")),
        facebook_drafts_dir=str(publishing.get("facebook_drafts_dir", "03_Blog_Drafts/Facebook")),
    )
