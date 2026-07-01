from __future__ import annotations

import argparse
from pathlib import Path

from .config import ConfigError, config_path, load_config
from .doctor import run_doctor
from .indexer import update_index
from .init import initialize
from .notes import create_note
from .projects import create_project
from .publishing import create_facebook_draft, create_viblo_draft
from .review import create_weekly_review
from .status import system_status
from .sync import backup, sync_down, sync_up, test_copy


def positive_int(value: str) -> int:
    try:
        parsed = int(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("timeout must be a positive integer") from exc
    if parsed < 1:
        raise argparse.ArgumentTypeError("timeout must be at least 1 second")
    return parsed


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="aios", description="AI Learning OS command line tool")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("init", help="Create folders, templates, trackers, and config")

    note = sub.add_parser("note", help="Create a new note in 00_Inbox")
    note.add_argument("topic")

    project = sub.add_parser("project", help="Create a project note folder")
    project.add_argument("name")

    viblo = sub.add_parser("viblo", help="Create a Viblo draft from a note")
    viblo.add_argument("source")

    facebook = sub.add_parser("facebook", help="Create a Facebook draft from an article")
    facebook.add_argument("source")

    review = sub.add_parser("review", help="Create reviews")
    review.add_argument("period", choices=["week"])

    sub.add_parser("index", help="Update README and publication trackers")
    sync_up_parser = sub.add_parser("sync-up", help="Sync local data to Google Drive with rclone")
    sync_up_parser.add_argument("--yes", action="store_true", help="Skip typed confirmation for a real sync")
    sync_up_parser.add_argument("--dry-run", action="store_true", help="Preview rclone sync without changing files")

    sync_down_parser = sub.add_parser("sync-down", help="Sync Google Drive data to local data with rclone")
    sync_down_parser.add_argument("--yes", action="store_true", help="Skip typed confirmation for a real sync")
    sync_down_parser.add_argument("--dry-run", action="store_true", help="Preview rclone sync without changing files")
    sub.add_parser("copy-up", help="Safer first test: rclone copy local data to Google Drive")
    sub.add_parser("backup", help="Create a timestamped local backup archive")
    sub.add_parser("status", help="Show current system state")
    doctor = sub.add_parser("doctor", help="Run read-only health checks")
    doctor.add_argument("--timeout", type=positive_int, default=30, help="Seconds to wait for Google Drive remote check")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    repo_root = Path(__file__).resolve().parent.parent

    try:
        if args.command == "doctor":
            return run_doctor(repo_root, timeout=args.timeout)
        config = load_config()
        if args.command == "init":
            created = initialize(config, repo_root)
            print(f"Initialized AI Learning OS at {config.local_root}")
            print(f"Config: {config_path()}")
            for path in created:
                print(f"created: {path}")
        elif args.command == "note":
            print(create_note(config, args.topic))
        elif args.command == "project":
            for path in create_project(config, args.name):
                print(path)
        elif args.command == "viblo":
            print(create_viblo_draft(config, Path(args.source)))
        elif args.command == "facebook":
            print(create_facebook_draft(config, Path(args.source)))
        elif args.command == "review":
            print(create_weekly_review(config))
        elif args.command == "index":
            for path in update_index(config):
                print(path)
        elif args.command == "sync-up":
            return sync_up(config, repo_root=repo_root, yes=args.yes, dry_run=args.dry_run)
        elif args.command == "sync-down":
            return sync_down(config, repo_root=repo_root, yes=args.yes, dry_run=args.dry_run)
        elif args.command == "copy-up":
            return test_copy(config)
        elif args.command == "backup":
            print(backup(config))
        elif args.command == "status":
            print(system_status(config))
        return 0
    except ConfigError as exc:
        print(exc)
        return 1
    except FileNotFoundError as exc:
        missing = exc.filename or str(exc)
        print(f"Source file not found: {missing}")
        print('Run python -m aios note "topic" first or check the path.')
        return 1
    except Exception as exc:
        print(f"Error: {exc}")
        return 1
