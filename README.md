# AI Learning OS

Lightweight personal automation for learning notes, GitHub project notes, Viblo drafts, Facebook draft posts, weekly reviews, and Google Drive sync.

The first version is a simple Python CLI. It creates Markdown files only and never auto-publishes public content.

## Install

Use directly from the repository:

```bash
python -m aios --help
```

Optional editable install:

```bash
python -m pip install -e .
aios --help
```

## Configure

Initialize the system:

```bash
python -m aios init
```

This creates:

- `data/` as the local working folder.
- `~/.config/aios/config.toml` as the user config.
- Folder structure, templates, trackers, and data README.

Example config:

```toml
[paths]
local_root = "/home/USER/Workspace/ai-learning-os/data"
drive_root = "/home/USER/Drive/AI-Learning-OS"

[rclone]
remote_name = "gdrive"
remote_path = "AI-Learning-OS"
```

## Commands

```bash
python -m aios init
python -m aios note "git co ban"
python -m aios project "document reader web"
python -m aios viblo data/00_Inbox/YYYY-MM-DD-git-co-ban.md
python -m aios facebook data/03_Blog_Drafts/Viblo/YYYY-MM-DD-git-co-ban.md
python -m aios review week
python -m aios index
python -m aios backup
python -m aios status
```

Google Drive sync commands:

```bash
python -m aios copy-up
python -m aios sync-up
python -m aios sync-down
```

Use `copy-up` for the first test. Use `sync-up` or `sync-down` only when you are clear about which side should overwrite the other.

## First Demo

```bash
python -m aios init
python -m aios note "git co ban"
python -m aios project "document reader web"
python -m aios status
```

## Fish Helpers

Load or copy the functions from:

```text
scripts/install_fish_commands.fish
```

Available helpers:

- `newnote`
- `newproject`
- `syncai`
- `reviewweek`

## Google Drive Setup

Install and configure rclone:

```bash
sudo pacman -S rclone
rclone config
rclone mkdir gdrive:AI-Learning-OS
```

Test first:

```bash
rclone copy ./data gdrive:AI-Learning-OS --progress
```

Then:

```bash
python -m aios sync-up
```

See [docs/google-drive-setup.md](docs/google-drive-setup.md).

## Security

- Do not commit tokens, credentials, OAuth files, or rclone config.
- Keep `data/` private unless you intentionally publish selected files.
- AI Learning OS creates drafts only.
- Back up before risky sync operations.

## Repository Structure

```text
ai-learning-os/
├── aios/
├── templates/
├── scripts/
├── docs/
├── examples/
├── .github/workflows/
├── README.md
├── pyproject.toml
└── google-drive-ai-learning-os-automation-plan.md
```

## Next Improvements

- Add tests for each command.
- Add richer Markdown parsing.
- Add optional AI draft generation.
- Add search over notes.
- Add n8n or Google Apps Script workflows later.
