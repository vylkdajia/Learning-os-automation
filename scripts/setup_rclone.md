# rclone Setup for Google Drive

Install rclone on CachyOS or Arch:

```bash
sudo pacman -S rclone
```

Create a Google Drive remote named `gdrive`:

```bash
rclone config
```

Create the Drive folder:

```bash
rclone mkdir gdrive:AI-Learning-OS
```

Test with a safer copy first:

```bash
rclone copy ~/Workspace/ai-learning-os/data gdrive:AI-Learning-OS --progress
```

After the copy looks correct, use the CLI sync command:

```bash
python -m aios sync-up
```

Optional mount:

```bash
mkdir -p ~/Drive/AI-Learning-OS
rclone mount gdrive:AI-Learning-OS ~/Drive/AI-Learning-OS --vfs-cache-mode writes
```

Safety rules:

- Do not run sync-up and sync-down at the same time.
- Avoid editing the same file from multiple devices at once.
- Do not commit rclone config, OAuth tokens, or credentials.
