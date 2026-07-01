# Google Drive Setup

AI Learning OS expects an rclone remote named `gdrive` and a remote folder named `AI-Learning-OS`.

```bash
sudo pacman -S rclone
rclone config
rclone mkdir gdrive:AI-Learning-OS
```

Start with:

```bash
rclone copy ./data gdrive:AI-Learning-OS --progress
```

Then use:

```bash
python -m aios sync-up --dry-run
python -m aios sync-up
python -m aios sync-down --dry-run
python -m aios sync-down
```

Safe order:

1. Run `python -m aios copy-up` for the first upload test.
2. Run `python -m aios sync-up --dry-run` and review what rclone would change.
3. Run `python -m aios sync-up` only when the dry-run output is expected.
4. Run `python -m aios sync-down --dry-run` before downloading from Drive.
5. Run `python -m aios sync-down` only when the dry-run output is expected.

Real sync commands require typed confirmation and create a local backup first. Dry-runs do not create backups.

`rclone sync` can delete files at the destination. `sync-down` can overwrite or delete local files if Drive has different versions.
