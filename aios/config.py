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


class ConfigError(Exception):
    pass


MINIMAL_CONFIG_EXAMPLE = """[paths]
local_root = "/home/USER/Workspace/ai-learning-os/data"
drive_root = "/home/USER/Drive/AI-Learning-OS"

[rclone]
remote_name = "gdrive"
remote_path = "AI-Learning-OS"
"""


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
    return parse_config_file(path)


def parse_config_file(path: Path) -> AiosConfig:
    try:
        raw = tomllib.loads(path.read_text(encoding="utf-8"))
    except tomllib.TOMLDecodeError as exc:
        raise ConfigError(
            f"Config file is not valid TOML: {path}\n"
            f"Problem: {exc}\n\n"
            f"Minimal valid config example:\n{MINIMAL_CONFIG_EXAMPLE}"
        ) from exc

    paths = section(raw, "paths", path)
    rclone = section(raw, "rclone", path)
    behavior = section(raw, "behavior", path)
    publishing = section(raw, "publishing", path)
    return AiosConfig(
        local_root=Path(string_value(paths, "local_root", str(default_local_root()), path)).expanduser(),
        drive_root=Path(string_value(paths, "drive_root", "~/Drive/AI-Learning-OS", path)).expanduser(),
        remote_name=string_value(rclone, "remote_name", "gdrive", path),
        remote_path=string_value(rclone, "remote_path", "AI-Learning-OS", path),
        default_language=string_value(behavior, "default_language", "vi", path),
        date_format=string_value(behavior, "date_format", "%Y-%m-%d", path),
        auto_sync_after_create=bool_value(behavior, "auto_sync_after_create", False, path),
        create_draft_only=bool_value(behavior, "create_draft_only", True, path),
        viblo_drafts_dir=string_value(publishing, "viblo_drafts_dir", "03_Blog_Drafts/Viblo", path),
        facebook_drafts_dir=string_value(publishing, "facebook_drafts_dir", "03_Blog_Drafts/Facebook", path),
    )


def section(raw: dict, name: str, path: Path) -> dict:
    value = raw.get(name, {})
    if not isinstance(value, dict):
        raise ConfigError(
            f"Config section [{name}] must be a table in {path}.\n\n"
            f"Minimal valid config example:\n{MINIMAL_CONFIG_EXAMPLE}"
        )
    return value


def string_value(section_data: dict, key: str, default: str, path: Path) -> str:
    value = section_data.get(key, default)
    if not isinstance(value, str):
        raise ConfigError(
            f"Config value '{key}' must be a string in {path}.\n"
            f"Example: {key} = \"{default}\"\n\n"
            f"Minimal valid config example:\n{MINIMAL_CONFIG_EXAMPLE}"
        )
    return value


def bool_value(section_data: dict, key: str, default: bool, path: Path) -> bool:
    value = section_data.get(key, default)
    if not isinstance(value, bool):
        example = "true" if default else "false"
        raise ConfigError(
            f"Config value '{key}' must be true or false in {path}.\n"
            f"Example: {key} = {example}\n\n"
            f"Minimal valid config example:\n{MINIMAL_CONFIG_EXAMPLE}"
        )
    return value
