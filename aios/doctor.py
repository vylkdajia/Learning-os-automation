from __future__ import annotations

import shutil
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

from .config import AiosConfig, ConfigError, config_path, parse_config_file
from .sync import remote_spec


EXPECTED_TEMPLATES = [
    "note-template.md",
    "viblo-template.md",
    "facebook-template.md",
    "project-template.md",
    "weekly-review-template.md",
]


@dataclass
class Check:
    status: str
    name: str
    message: str


def ok(name: str, message: str) -> Check:
    return Check("OK", name, message)


def warn(name: str, message: str) -> Check:
    return Check("WARN", name, message)


def error(name: str, message: str) -> Check:
    return Check("ERROR", name, message)


def run_doctor(repo_root: Path, *, timeout: int = 30) -> int:
    checks: list[Check] = []
    config: AiosConfig | None = None

    checks.append(check_python_version())

    config_check, config = check_config()
    checks.append(config_check)

    if config:
        checks.append(check_local_root(config, repo_root))
        checks.append(check_templates(repo_root))
        checks.append(check_rclone_installed())
        checks.append(check_remote_name(config))
        checks.append(check_remote_reachable(config, timeout=timeout))
        checks.append(check_backup_dir(config))
    else:
        checks.extend(
            [
                warn("local_root", "Skipped because config is missing or invalid."),
                warn("templates", "Skipped because config is missing or invalid."),
                warn("rclone", "Skipped because config is missing or invalid."),
                warn("Google Drive remote", "Skipped because config is missing or invalid."),
                warn("backup directory", "Skipped because config is missing or invalid."),
            ]
        )

    checks.append(check_git_status(repo_root))
    print_report(checks)
    return 1 if any(item.status == "ERROR" for item in checks) else 0


def check_python_version() -> Check:
    version = f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"
    if sys.version_info >= (3, 11):
        return ok("Python", f"Python {version} is supported.")
    return error("Python", f"Python {version} is too old. Use Python 3.11 or newer.")


def check_config() -> tuple[Check, AiosConfig | None]:
    path = config_path()
    if not path.exists():
        return error("config", f"Config file not found: {path}. Run python -m aios init first."), None
    if not path.is_file():
        return error("config", f"Config path exists but is not a file: {path}"), None
    try:
        config = parse_config_file(path)
    except ConfigError as exc:
        return error("config", str(exc)), None
    return ok("config", f"Config file is valid: {path}"), config


def check_local_root(config: AiosConfig, repo_root: Path) -> Check:
    local_root = config.local_root.expanduser()
    if not local_root.exists():
        return error("local_root", f"Local root does not exist: {local_root}. Run python -m aios init first.")
    if not local_root.is_dir():
        return error("local_root", f"Local root is not a directory: {local_root}")

    resolved_local = local_root.resolve()
    if resolved_local == Path("/"):
        return error("local_root", "Refusing dangerous local_root: /")
    if resolved_local == Path.home().resolve():
        return error("local_root", f"Refusing dangerous local_root because it is your home directory: {local_root}")
    if resolved_local == repo_root.resolve():
        return error("local_root", f"Refusing dangerous local_root because it is the repository root: {local_root}")
    if not any(local_root.iterdir()):
        return warn("local_root", f"Local root exists but is empty: {local_root}")
    return ok("local_root", f"Local root looks safe: {local_root}")


def check_templates(repo_root: Path) -> Check:
    template_dir = repo_root / "templates"
    missing = [name for name in EXPECTED_TEMPLATES if not (template_dir / name).is_file()]
    if missing:
        return error("templates", f"Missing templates in {template_dir}: {', '.join(missing)}")
    return ok("templates", f"Required templates exist in {template_dir}")


def check_rclone_installed() -> Check:
    path = shutil.which("rclone")
    if not path:
        return error("rclone", "rclone is not installed or not available in PATH.")
    return ok("rclone", f"rclone is installed: {path}")


def check_remote_name(config: AiosConfig) -> Check:
    if not config.remote_name.strip():
        return error("rclone remote", "remote_name is empty in config.")
    if not config.remote_path.strip():
        return error("rclone remote", "remote_path is empty in config.")
    return ok("rclone remote", f"Configured remote: {remote_spec(config)}")


def check_remote_reachable(config: AiosConfig, *, timeout: int) -> Check:
    if not shutil.which("rclone"):
        return warn("Google Drive remote", "Skipped because rclone is not installed.")
    if not config.remote_name.strip() or not config.remote_path.strip():
        return warn("Google Drive remote", "Skipped because remote_name or remote_path is empty.")
    try:
        result = subprocess.run(
            ["rclone", "lsf", remote_spec(config), "--max-depth", "1"],
            capture_output=True,
            check=False,
            text=True,
            timeout=timeout,
        )
    except subprocess.TimeoutExpired:
        return warn(
            "Google Drive remote",
            f"Remote check timed out after {timeout} seconds: {remote_spec(config)}. "
            "The remote may still be valid. Try manually running: "
            f"rclone lsf {remote_spec(config)}",
        )
    if result.returncode != 0:
        details = (result.stderr or result.stdout or "").strip()
        if details:
            return error("Google Drive remote", f"Remote is not reachable: {remote_spec(config)}\n{details}")
        return error("Google Drive remote", f"Remote is not reachable: {remote_spec(config)}")
    return ok("Google Drive remote", f"Remote path is reachable: {remote_spec(config)}")


def check_backup_dir(config: AiosConfig) -> Check:
    backup_dir = config.local_root / "08_Backups"
    if backup_dir.exists() and backup_dir.is_dir():
        return ok("backup directory", f"Backup directory exists: {backup_dir}")
    if backup_dir.exists():
        return error("backup directory", f"Backup path exists but is not a directory: {backup_dir}")
    return warn("backup directory", f"Backup directory does not exist yet: {backup_dir}. Run python -m aios init.")


def check_git_status(repo_root: Path) -> Check:
    inside = subprocess.run(
        ["git", "-C", str(repo_root), "rev-parse", "--is-inside-work-tree"],
        capture_output=True,
        check=False,
        text=True,
    )
    if inside.returncode != 0 or inside.stdout.strip() != "true":
        return warn("git", f"Not inside a git repository: {repo_root}")

    status = subprocess.run(
        ["git", "-C", str(repo_root), "status", "--short"],
        capture_output=True,
        check=False,
        text=True,
    )
    if status.returncode != 0:
        return warn("git", "Git repository detected, but git status failed.")
    lines = [line for line in status.stdout.splitlines() if line.strip()]
    if not lines:
        return ok("git", "Git repository is clean.")
    return warn("git", f"Git repository has {len(lines)} changed file(s). Review with git status --short.")


def print_report(checks: list[Check]) -> None:
    print("AI Learning OS doctor")
    print("")
    for item in checks:
        print(f"[{item.status}] {item.name}: {item.message}")
    print("")
    errors = sum(1 for item in checks if item.status == "ERROR")
    warnings = sum(1 for item in checks if item.status == "WARN")
    if errors:
        print(f"Result: {errors} error(s), {warnings} warning(s). Fix ERROR items before syncing.")
    elif warnings:
        print(f"Result: OK with {warnings} warning(s). Review WARN items before syncing.")
    else:
        print("Result: all checks passed.")
