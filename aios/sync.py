from __future__ import annotations

import shutil
import subprocess
import tarfile
from pathlib import Path

from .config import AiosConfig
from .utils import ensure_dir, now_stamp


def rclone_available() -> bool:
    return shutil.which("rclone") is not None


def remote_spec(config: AiosConfig) -> str:
    return f"{config.remote_name}:{config.remote_path}"


def run_rclone(args: list[str], *, capture: bool = False) -> subprocess.CompletedProcess[str] | int:
    if not rclone_available():
        raise RuntimeError("rclone is not installed or not available in PATH.")
    result = subprocess.run(["rclone", *args], check=False, capture_output=capture, text=True)
    if capture:
        return result
    return result.returncode


def sync_up(config: AiosConfig, *, repo_root: Path, yes: bool = False, dry_run: bool = False) -> int:
    preflight_sync(config, repo_root=repo_root, direction="up")
    destination = remote_spec(config)
    args = ["sync", str(config.local_root), destination]
    if dry_run:
        print("Dry run only. No files will be changed and no backup will be created.", flush=True)
        return run_rclone([*args, "--dry-run", "--progress"])

    if not yes and not confirm_real_sync("SYNC UP", "local data to Google Drive"):
        return 1
    archive = backup(config)
    print(f"Backup created: {archive}", flush=True)
    print("Running real sync-up. This can delete files at the Google Drive destination.", flush=True)
    return run_rclone([*args, "--progress"])


def sync_down(config: AiosConfig, *, repo_root: Path, yes: bool = False, dry_run: bool = False) -> int:
    preflight_sync(config, repo_root=repo_root, direction="down")
    source = remote_spec(config)
    args = ["sync", source, str(config.local_root)]
    if dry_run:
        print("Dry run only. No files will be changed and no backup will be created.", flush=True)
        return run_rclone([*args, "--dry-run", "--progress"])

    if not yes and not confirm_real_sync("SYNC DOWN", "Google Drive to local data"):
        return 1
    archive = backup(config)
    print(f"Backup created: {archive}", flush=True)
    print("Running real sync-down. This can delete or overwrite local files.", flush=True)
    return run_rclone([*args, "--progress"])


def test_copy(config: AiosConfig) -> int:
    preflight_rclone_config(config)
    if not config.local_root.exists() or not config.local_root.is_dir():
        raise RuntimeError(f"Local root must exist and be a directory before copy-up: {config.local_root}")
    return run_rclone(["copy", str(config.local_root), remote_spec(config), "--create-empty-src-dirs", "--progress"])


def backup(config: AiosConfig) -> Path:
    if not config.local_root.exists() or not config.local_root.is_dir():
        raise RuntimeError(f"Cannot create backup because local root is not a directory: {config.local_root}")
    backup_dir = config.local_root / "08_Backups"
    ensure_dir(backup_dir)
    archive = backup_dir / f"ai-learning-os-backup-{now_stamp()}.tar.gz"
    with tarfile.open(archive, "w:gz") as tar:
        for path in config.local_root.iterdir():
            if path.name == "08_Backups":
                continue
            tar.add(path, arcname=path.name)
    return archive


def preflight_rclone_config(config: AiosConfig) -> None:
    if not rclone_available():
        raise RuntimeError("rclone is not installed or not available in PATH. Install it first, then run rclone config.")
    if not config.remote_name.strip():
        raise RuntimeError("rclone remote_name is empty in the AIOS config.")
    if not config.remote_path.strip():
        raise RuntimeError("rclone remote_path is empty in the AIOS config.")


def preflight_sync(config: AiosConfig, *, repo_root: Path, direction: str) -> None:
    preflight_rclone_config(config)
    local_root = config.local_root.expanduser()
    resolved_local = local_root.resolve()
    resolved_home = Path.home().resolve()
    resolved_repo = repo_root.resolve()

    if not local_root.exists():
        raise RuntimeError(f"Local root does not exist: {local_root}\nRun python -m aios init first.")
    if not local_root.is_dir():
        raise RuntimeError(f"Local root is not a directory: {local_root}")
    if resolved_local == Path("/"):
        raise RuntimeError("Refusing to sync because local_root is '/'. Check your config.")
    if resolved_local == resolved_home:
        raise RuntimeError(f"Refusing to sync because local_root is your home directory: {local_root}")
    if resolved_local == resolved_repo:
        raise RuntimeError(f"Refusing to sync because local_root is the repository root: {local_root}")

    is_empty = not any(local_root.iterdir())
    if is_empty and direction == "up":
        raise RuntimeError(
            f"Refusing sync-up because local_root is empty: {local_root}\n"
            "Run python -m aios init or use copy-up after adding data."
        )
    if is_empty:
        print(f"Warning: local_root is empty: {local_root}")

    check_remote_reachable(config)


def check_remote_reachable(config: AiosConfig) -> None:
    result = run_rclone(["lsf", remote_spec(config), "--max-depth", "1"], capture=True)
    assert isinstance(result, subprocess.CompletedProcess)
    if result.returncode != 0:
        details = (result.stderr or result.stdout or "").strip()
        message = f"rclone remote is not reachable: {remote_spec(config)}"
        if details:
            message = f"{message}\n{details}"
        message = f"{message}\nCheck rclone config or run: rclone mkdir {remote_spec(config)}"
        raise RuntimeError(message)


def confirm_real_sync(expected: str, description: str) -> bool:
    print(f"Real sync requested: {description}.")
    print("rclone sync can delete files at the destination.")
    try:
        answer = input(f'Type exactly "{expected}" to continue: ')
    except EOFError:
        print("Confirmation failed: no input received. Sync aborted.")
        return False
    if answer != expected:
        print("Confirmation did not match. Sync aborted safely.")
        return False
    return True
