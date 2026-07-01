from __future__ import annotations

import shutil
import subprocess
import tarfile
from pathlib import Path

from .config import AiosConfig
from .utils import ensure_dir, now_stamp


def rclone_available() -> bool:
    return shutil.which("rclone") is not None


def run_rclone(args: list[str]) -> int:
    if not rclone_available():
        raise RuntimeError("rclone is not installed or not available in PATH.")
    result = subprocess.run(["rclone", *args], check=False)
    return result.returncode


def sync_up(config: AiosConfig) -> int:
    print("Sync up uses rclone sync. Make sure no other device is editing these files.")
    return run_rclone(["sync", str(config.local_root), f"{config.remote_name}:{config.remote_path}", "--progress"])


def sync_down(config: AiosConfig) -> int:
    print("Sync down uses rclone sync from Google Drive to local data. Local changes may be overwritten.")
    return run_rclone(["sync", f"{config.remote_name}:{config.remote_path}", str(config.local_root), "--progress"])


def test_copy(config: AiosConfig) -> int:
    return run_rclone(["copy", str(config.local_root), f"{config.remote_name}:{config.remote_path}", "--progress"])


def backup(config: AiosConfig) -> Path:
    backup_dir = config.local_root / "08_Backups"
    ensure_dir(backup_dir)
    archive = backup_dir / f"ai-learning-os-backup-{now_stamp()}.tar.gz"
    with tarfile.open(archive, "w:gz") as tar:
        for path in config.local_root.iterdir():
            if path.name == "08_Backups":
                continue
            tar.add(path, arcname=path.name)
    return archive
