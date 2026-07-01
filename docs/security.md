# Security

Rules:

- Never commit API keys, OAuth credentials, cookies, tokens, or rclone config.
- Keep private learning notes private by default.
- Generate drafts only; do not auto-publish to Viblo or Facebook.
- Create backups before risky sync operations.
- Prefer `rclone copy` for early testing.
- Use `rclone sync` only when you understand which side is the source.
- Run `python -m aios sync-up --dry-run` or `python -m aios sync-down --dry-run` before a real sync.
- Real `sync-up` requires typing `SYNC UP` unless `--yes` is passed.
- Real `sync-down` requires typing `SYNC DOWN` unless `--yes` is passed.
- Real sync creates a local backup before rclone starts. If backup fails, sync is aborted.
- `rclone sync` can delete files at the destination.
