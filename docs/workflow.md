# Workflow

## Daily

```bash
python -m aios note "topic"
python -m aios viblo data/00_Inbox/YYYY-MM-DD-topic.md
python -m aios facebook data/03_Blog_Drafts/Viblo/YYYY-MM-DD-topic.md
python -m aios sync-up
```

## Weekly

```bash
python -m aios review week
python -m aios index
python -m aios backup
python -m aios sync-up
```

## Project

```bash
python -m aios project "project name"
```

Write learning notes inside the generated project folder, then keep source code in GitHub.
