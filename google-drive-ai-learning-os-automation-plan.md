# Google Drive Automation Plan for AI Learning & Publishing OS

**Owner:** Anh Vinh  
**Target environment:** CachyOS Linux + Hyprland + fish shell + Kitty terminal  
**Main storage:** Google Drive  
**Main assistant:** Codex / AI coding agent  
**Goal:** Build a lightweight automation system for learning notes, GitHub projects, Viblo drafts, Facebook draft posts, and weekly reviews.

---

## 1. Vision

Build a personal automation system where Google Drive is the central knowledge storage.

The system should help the user:

1. Capture learning notes quickly.
2. Store everything in Google Drive.
3. Generate Viblo article drafts from notes.
4. Generate Facebook post drafts from long articles.
5. Manage GitHub project notes and README drafts.
6. Generate weekly learning reviews.
7. Keep code projects on GitHub while syncing knowledge/output files to Google Drive.
8. Avoid automatic public posting at the beginning; always create drafts for human review.

Core principle:

> Automate repetitive work, keep human judgment for learning quality and publishing.

---

## 2. Recommended Tool Stack

### 2.1 Required tools

| Purpose | Tool |
|---|---|
| Google Drive sync on Linux | rclone |
| Local command automation | Python |
| Shell commands | fish shell |
| Code/project automation | Codex CLI |
| Code/version control | Git + GitHub |
| Cloud workflow automation | n8n, optional |
| Google-native automation | Google Apps Script, optional |
| Notes format | Markdown |

### 2.2 Why this stack?

- Markdown is simple, portable, AI-friendly, and Git-friendly.
- rclone supports Google Drive and works well on Linux.
- Python is easy for scripts: create files, generate indexes, parse Markdown.
- Codex can generate and modify the codebase.
- GitHub stores source code and project history.
- Google Drive stores personal learning data and writing drafts.
- n8n or Google Apps Script can be added later for advanced automation.

---

## 3. Storage Architecture

Use Google Drive as the central storage.

Recommended Google Drive root folder:

```text
AI-Learning-OS/
├── 00_Inbox/
├── 01_Notes/
│   ├── Computer_Science/
│   ├── Programming/
│   ├── AI/
│   ├── Math/
│   ├── Physics/
│   └── Japanese/
├── 02_Projects/
│   ├── document-reader-web/
│   ├── magnetic-field-3d/
│   └── ai-learning-os/
├── 03_Blog_Drafts/
│   ├── Viblo/
│   ├── Facebook/
│   └── Long_Form/
├── 04_Publication_Tracker/
│   ├── content-calendar.md
│   ├── published-posts.md
│   └── ideas.md
├── 05_Weekly_Reviews/
├── 06_Templates/
│   ├── note-template.md
│   ├── viblo-template.md
│   ├── facebook-template.md
│   ├── project-template.md
│   └── weekly-review-template.md
├── 07_Assets/
│   ├── images/
│   ├── diagrams/
│   └── screenshots/
├── 08_Backups/
└── README.md
```

---

## 4. Local Workspace Architecture

Even though Google Drive is the main storage, use a local workspace as a working cache.

Recommended local folder:

```text
~/Workspace/ai-learning-os/
```

Recommended rclone mount/sync folder:

```text
~/Drive/AI-Learning-OS/
```

There are two possible modes:

### Mode A: Safer beginner mode — local work then sync to Drive

Workflow:

```text
Work locally in ~/Workspace/ai-learning-os/data/
↓
Run sync command
↓
Files are copied/synced to Google Drive
```

Pros:
- Safer.
- Faster.
- Better for unstable internet.
- Lower risk of file corruption.

Cons:
- Requires sync command.

### Mode B: Direct Drive mode — work directly inside mounted Google Drive

Workflow:

```text
Edit files directly in ~/Drive/AI-Learning-OS/
```

Pros:
- Everything is immediately in Google Drive.

Cons:
- Slower.
- More risk if network drops.
- Not ideal for many small files or code operations.

Recommended starting mode: **Mode A**.

---

## 5. CLI Commands to Build

The project should provide these commands:

```text
aios init
aios note "topic name"
aios project "project name"
aios viblo path/to/note.md
aios facebook path/to/article.md
aios review week
aios index
aios sync-up
aios sync-down
aios backup
aios status
```

### 5.1 Command behavior

#### `aios init`

Creates the project folders, templates, and config file.

#### `aios note "git basic"`

Creates a new note from template:

```text
00_Inbox/2026-07-01-git-basic.md
```

#### `aios project "document reader web"`

Creates:

```text
02_Projects/document-reader-web/
├── README.md
├── learning-log.md
├── tasks.md
├── prompts.md
└── article-ideas.md
```

#### `aios viblo path/to/note.md`

Creates a Viblo draft from a note:

```text
03_Blog_Drafts/Viblo/2026-07-01-git-basic.md
```

#### `aios facebook path/to/article.md`

Creates a short Facebook post draft:

```text
03_Blog_Drafts/Facebook/2026-07-01-git-basic.md
```

#### `aios review week`

Reads notes created this week and generates:

```text
05_Weekly_Reviews/2026-W27.md
```

#### `aios index`

Updates:

```text
README.md
04_Publication_Tracker/content-calendar.md
04_Publication_Tracker/published-posts.md
```

#### `aios sync-up`

Syncs local data to Google Drive using rclone.

#### `aios sync-down`

Downloads the latest Drive data to the local workspace.

#### `aios backup`

Creates a timestamped backup archive.

#### `aios status`

Shows:
- number of notes
- number of Viblo drafts
- number of Facebook drafts
- latest weekly review
- sync status
- unpublished drafts

---

## 6. Project Repository Structure

The implementation repo should be:

```text
ai-learning-os/
├── README.md
├── pyproject.toml
├── aios/
│   ├── __init__.py
│   ├── cli.py
│   ├── config.py
│   ├── templates.py
│   ├── notes.py
│   ├── projects.py
│   ├── publishing.py
│   ├── review.py
│   ├── indexer.py
│   ├── sync.py
│   └── utils.py
├── templates/
│   ├── note-template.md
│   ├── viblo-template.md
│   ├── facebook-template.md
│   ├── project-template.md
│   └── weekly-review-template.md
├── scripts/
│   ├── setup_rclone.md
│   ├── install_fish_commands.fish
│   └── demo.sh
├── docs/
│   ├── architecture.md
│   ├── workflow.md
│   ├── google-drive-setup.md
│   ├── codex-usage.md
│   └── automation-roadmap.md
└── examples/
    ├── sample-note.md
    ├── sample-viblo-draft.md
    └── sample-facebook-post.md
```

---

## 7. Config File

Create this config file:

```text
~/.config/aios/config.toml
```

Example:

```toml
[paths]
local_root = "/home/USER/Workspace/ai-learning-os/data"
drive_root = "/home/USER/Drive/AI-Learning-OS"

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
```

---

## 8. Fish Shell Commands

Create fish aliases/functions:

```fish
function aios
    python -m aios $argv
end

function newnote
    aios note $argv
end

function newproject
    aios project $argv
end

function syncai
    aios sync-up
end

function reviewweek
    aios review week
end
```

---

## 9. rclone Setup Requirements

The AI/Codex should generate a setup guide for:

```bash
sudo pacman -S rclone
rclone config
```

Create a Google Drive remote named:

```text
gdrive
```

Expected commands:

```bash
rclone mkdir gdrive:AI-Learning-OS
rclone copy ~/Workspace/ai-learning-os/data gdrive:AI-Learning-OS
rclone sync ~/Workspace/ai-learning-os/data gdrive:AI-Learning-OS --progress
rclone sync gdrive:AI-Learning-OS ~/Workspace/ai-learning-os/data --progress
```

Optional mount:

```bash
mkdir -p ~/Drive/AI-Learning-OS
rclone mount gdrive:AI-Learning-OS ~/Drive/AI-Learning-OS --vfs-cache-mode writes
```

Important safety rule:

> Do not run sync-up and sync-down at the same time. Avoid editing the same file from multiple devices simultaneously.

---

## 10. Automation Workflows

### 10.1 Daily workflow

```text
1. aios note "topic"
2. Write raw learning notes.
3. aios viblo note-file.md
4. Review/edit Viblo draft.
5. aios facebook viblo-draft.md
6. Review/edit Facebook draft.
7. aios sync-up
```

### 10.2 Weekly workflow

```text
1. aios review week
2. aios index
3. aios backup
4. aios sync-up
```

### 10.3 Project workflow

```text
1. aios project "project name"
2. Use Codex to create or improve the code project.
3. Write learning-log.md.
4. Generate article draft from project notes.
5. Sync project notes to Drive.
6. Push code to GitHub.
```

---

## 11. GitHub Actions Plan

Use GitHub Actions only for code/project repositories, not as the main personal storage.

Possible workflows:

1. Check Markdown quality.
2. Update README index.
3. Run tests for scripts.
4. Generate release backup.
5. Validate links.

Example workflow:

```yaml
name: Validate AIOS

on:
  push:
    branches: [main]
  workflow_dispatch:

jobs:
  validate:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Install Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - name: Run basic checks
        run: |
          python -m compileall aios
          python -m aios --help
```

Do not store Google tokens directly in the repo.

---

## 12. n8n Automation Plan

Use n8n later, not in the first version.

Possible n8n workflows:

### Workflow A: New Drive file → create AI draft

Trigger:
- New file in Google Drive folder `00_Inbox`.

Actions:
1. Read Markdown file.
2. Send content to AI.
3. Generate Viblo draft.
4. Save draft to `03_Blog_Drafts/Viblo`.
5. Notify user for review.

### Workflow B: Weekly review

Trigger:
- Every Sunday evening.

Actions:
1. Read notes created this week.
2. Summarize learning progress.
3. Create weekly review.
4. Save to Google Drive.
5. Send notification.

### Workflow C: Content calendar

Trigger:
- New Viblo draft.

Actions:
1. Extract title.
2. Create Facebook summary draft.
3. Add row to content calendar.
4. Mark status as `Draft`.

Important rule:

> n8n should create drafts and notifications only. Do not auto-publish to Facebook/Viblo in the first phase.

---

## 13. Google Apps Script Plan

Google Apps Script can be used later if the user wants automation fully inside Google Drive.

Possible scripts:

1. Create folder structure in Drive.
2. Create Docs/Sheets tracker.
3. Add new draft record to Google Sheets.
4. Generate weekly summary document.
5. Move files from Inbox to categorized folders.

Recommended Google Sheets tracker columns:

```text
ID | Date | Type | Title | Source File | Draft File | Platform | Status | Next Action | Published URL
```

Statuses:

```text
Idea
Raw Note
Draft
Reviewing
Ready
Published
Archived
```

---

## 14. Security Rules

The AI must follow these rules:

1. Never commit tokens, API keys, cookies, OAuth credentials, or rclone config to GitHub.
2. Keep `.env`, config secrets, and credential files in `.gitignore`.
3. Only generate drafts; do not auto-publish public content without user approval.
4. Create backups before destructive sync operations.
5. Ask for confirmation before deleting remote files.
6. Prefer `rclone copy` before `rclone sync` during early testing.
7. Keep personal notes private by default.
8. Public GitHub repos should not include private diary, account info, or sensitive learning data.

---

## 15. Development Phases

### Phase 1 — Local CLI + Google Drive sync

Deliverables:
- Python CLI.
- Markdown templates.
- rclone setup guide.
- fish functions.
- Google Drive folder structure.
- Manual sync commands.

Success criteria:
- User can create notes and drafts.
- User can sync to Google Drive.
- User can generate weekly review.

### Phase 2 — Better content automation

Deliverables:
- Draft generator from notes.
- Facebook summary generator template.
- Content calendar.
- README/index updater.
- Backup command.

Success criteria:
- User can turn one note into Viblo and Facebook drafts.
- User can track draft status.

### Phase 3 — GitHub project integration

Deliverables:
- Project generator.
- README generator.
- GitHub Actions validation.
- Project learning-log template.

Success criteria:
- User can create a project folder and publish code to GitHub while keeping learning notes on Drive.

### Phase 4 — n8n or Apps Script integration

Deliverables:
- Optional n8n workflows.
- Optional Apps Script Drive tracker.
- Weekly notification system.

Success criteria:
- New Drive notes can trigger draft-generation workflow.
- Weekly summaries can be generated automatically.

---

## 16. Master Prompt for Codex

Copy the following prompt and send it to Codex inside an empty folder named `ai-learning-os`.

```text
You are my senior software engineer and automation architect.

I want to build a lightweight personal automation system called AI Learning OS.

Context:
- I am a beginner IT student.
- I use Linux: CachyOS, Hyprland, fish shell, Kitty terminal.
- I want Google Drive to be the central storage for my learning notes, project notes, Viblo drafts, Facebook post drafts, and weekly reviews.
- I want to use Codex/AI to help build and maintain this system.
- I want the first version to be a simple command-line tool, not a complex web app.
- Use Python for the CLI.
- Use Markdown for all notes and drafts.
- Use rclone to sync with Google Drive.
- Use GitHub only for code/project version control, not as the main private knowledge storage.
- Do not implement automatic public posting to Facebook or Viblo yet. Only create drafts for human review.

Build the initial version with the following features:

1. Create a clean repository structure.
2. Implement a Python CLI named `aios`.
3. Add commands:
   - `aios init`
   - `aios note "topic"`
   - `aios project "project name"`
   - `aios viblo path/to/note.md`
   - `aios facebook path/to/article.md`
   - `aios review week`
   - `aios index`
   - `aios sync-up`
   - `aios sync-down`
   - `aios backup`
   - `aios status`
4. Create Markdown templates:
   - note template
   - Viblo article template
   - Facebook post template
   - project template
   - weekly review template
5. Create a config file system using TOML:
   - local root path
   - Google Drive mounted path
   - rclone remote name
   - rclone remote path
   - default language
   - auto-sync setting
6. Add fish shell helper functions:
   - `newnote`
   - `newproject`
   - `syncai`
   - `reviewweek`
7. Add documentation:
   - README.md
   - docs/architecture.md
   - docs/google-drive-setup.md
   - docs/workflow.md
   - docs/codex-usage.md
   - docs/security.md
8. Add rclone setup instructions for Google Drive.
9. Add safe sync behavior:
   - use `rclone copy` for first test
   - use `rclone sync` only when user explicitly runs sync
   - warn before destructive operations
10. Add `.gitignore` to exclude:
   - credentials
   - tokens
   - rclone config
   - local backups
   - cache files
11. Add example files in an `examples/` folder.
12. Make the code beginner-friendly:
   - clear naming
   - comments where helpful
   - simple modules
   - no over-engineering
13. After implementation, show me:
   - final folder structure
   - how to install
   - how to configure
   - how to run first demo
   - what files were created
   - next recommended improvements

Important:
- Do not delete any user files.
- Do not store secrets in the repository.
- Do not auto-publish content.
- Create drafts only.
- Prefer robust, simple, maintainable code.
```

---

## 17. First Manual Setup Checklist

Before asking Codex to build the project, do this:

```bash
mkdir -p ~/Workspace
cd ~/Workspace
mkdir ai-learning-os
cd ai-learning-os
git init
```

Then start Codex and paste the master prompt.

After Codex creates the project:

```bash
python -m aios init
python -m aios note "git co ban"
python -m aios project "document reader web"
python -m aios status
```

Then configure rclone:

```bash
rclone config
```

Create Google Drive folder:

```bash
rclone mkdir gdrive:AI-Learning-OS
```

Test copy first:

```bash
rclone copy ./data gdrive:AI-Learning-OS --progress
```

Only after testing:

```bash
python -m aios sync-up
```

---

## 18. Definition of Done

The first version is complete when:

1. `aios init` creates the full folder structure.
2. `aios note "topic"` creates a note file.
3. `aios viblo note.md` creates a Viblo draft.
4. `aios facebook article.md` creates a Facebook draft.
5. `aios review week` creates a weekly review.
6. `aios sync-up` sends data to Google Drive.
7. `aios status` shows current system state.
8. README explains everything clearly.
9. No secrets are stored in GitHub.
10. User can operate the whole workflow with simple commands.

---

## 19. Future Upgrade Ideas

After the CLI version works, build:

1. Web dashboard.
2. Google Drive browser inside dashboard.
3. AI draft generator with OpenAI API.
4. Content calendar UI.
5. GitHub project tracker.
6. n8n workflow integration.
7. Google Apps Script tracker.
8. Automatic diagram/image cover generator.
9. Search engine over all notes.
10. Personal learning analytics dashboard.

---

## 20. Final Strategy

Start simple:

```text
Markdown + Python CLI + rclone + Google Drive
```

Then evolve:

```text
CLI automation → GitHub integration → n8n/App Script workflows → Web dashboard
```

Core rule:

> Let automation handle repetition. Let the human keep the vision, taste, and learning depth.
```
