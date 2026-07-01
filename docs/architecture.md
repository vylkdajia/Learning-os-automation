# Architecture

AI Learning OS is a small Python CLI that writes Markdown files into a local `data/` folder.

Google Drive is the central storage, but the recommended first mode is local work first, then sync with rclone.

## Main Parts

- `aios/`: Python CLI implementation.
- `templates/`: Markdown templates copied into `data/06_Templates`.
- `data/`: private notes, drafts, reviews, projects, trackers, and backups.
- `scripts/`: shell helper and rclone setup notes.

## Storage

The CLI uses `~/.config/aios/config.toml` by default.

Set `AIOS_CONFIG_DIR` or `AIOS_LOCAL_ROOT` when testing or using a custom location.
