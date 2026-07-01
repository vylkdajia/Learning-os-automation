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
python -m aios sync-up
python -m aios sync-down
```

`sync-down` can overwrite local files if Drive has different versions. Create a backup first when unsure.
