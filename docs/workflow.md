# Workflow

## Daily

```bash
python -m aios note "topic"
python -m aios viblo data/00_Inbox/YYYY-MM-DD-topic.md
python -m aios facebook data/03_Blog_Drafts/Viblo/YYYY-MM-DD-topic.md
python -m aios sync-up --dry-run
python -m aios sync-up
```

## Weekly

```bash
python -m aios review week
python -m aios index
python -m aios backup
python -m aios sync-up --dry-run
python -m aios sync-up
```

## Project

```bash
python -m aios project "project name"
```

Write learning notes inside the generated project folder, then keep source code in GitHub.

## Safe Sync Checklist

- Use `python -m aios copy-up` for the first upload test.
- Use `python -m aios sync-up --dry-run` before real upload sync.
- Use `python -m aios sync-down --dry-run` before real download sync.
- Review dry-run output before real sync.
- Remember that `rclone sync` can delete files at the destination.
- Real sync creates a local backup first and asks for typed confirmation.
