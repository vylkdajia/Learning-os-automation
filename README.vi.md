# Hướng dẫn sử dụng AI Learning OS

AI Learning OS là một công cụ dòng lệnh nhẹ dùng để quản lý việc học, ghi chú, project notes, bản nháp Viblo, bản nháp Facebook, weekly review và đồng bộ dữ liệu lên Google Drive bằng rclone.

Mục tiêu của hệ thống là giúp mình học có tổ chức hơn, viết đều hơn và lưu lại quá trình học tập một cách an toàn.

## 1. Chạy công cụ

Trong thư mục project:

```bash
python -m aios --help
```

Nếu muốn cài dạng editable:

```bash
python -m pip install -e .
aios --help
```

## 2. Khởi tạo hệ thống

Chạy:

```bash
python -m aios init
```

Lệnh này tạo:

- thư mục dữ liệu local `data/`;
- file cấu hình `~/.config/aios/config.toml`;
- cấu trúc thư mục chuẩn của AI Learning OS;
- templates ghi chú và bài viết;
- tracker cho nội dung.

Cấu trúc dữ liệu chính:

```text
data/
├── 00_Inbox/
├── 01_Notes/
├── 02_Projects/
├── 03_Blog_Drafts/
├── 04_Publication_Tracker/
├── 05_Weekly_Reviews/
├── 06_Templates/
├── 07_Assets/
└── 08_Backups/
```

## 3. Tạo ghi chú học tập

Ví dụ:

```bash
python -m aios note "git co ban"
```

Hệ thống sẽ tạo file Markdown trong `data/00_Inbox/`, ví dụ:

```text
data/00_Inbox/2026-07-01-git-co-ban.md
```

Tiêu đề tiếng Việt sẽ được chuyển thành tên file an toàn hơn, ví dụ:

```bash
python -m aios note "hệ thống học tập bằng ai"
```

tạo file dạng:

```text
2026-07-01-he-thong-hoc-tap-bang-ai.md
```

## 4. Tạo project notes

Ví dụ:

```bash
python -m aios project "document reader web"
```

Hệ thống tạo thư mục:

```text
data/02_Projects/document-reader-web/
├── README.md
├── learning-log.md
├── tasks.md
├── prompts.md
└── article-ideas.md
```

Dùng thư mục này để ghi lại quá trình học, task, prompt đã dùng với AI và ý tưởng bài viết từ project.

## 5. Tạo bản nháp Viblo

Từ một note:

```bash
python -m aios viblo data/00_Inbox/2026-07-01-git-co-ban.md
```

Hệ thống tạo draft trong:

```text
data/03_Blog_Drafts/Viblo/
```

Lưu ý: đây chỉ là bản nháp. Công cụ không tự đăng bài lên Viblo.

## 6. Tạo bản nháp Facebook

Từ một bài dài hoặc draft Viblo:

```bash
python -m aios facebook data/03_Blog_Drafts/Viblo/2026-07-01-git-co-ban.md
```

Hệ thống tạo draft trong:

```text
data/03_Blog_Drafts/Facebook/
```

Lưu ý: công cụ không tự đăng bài lên Facebook.

## 7. Tạo weekly review

Cuối tuần có thể chạy:

```bash
python -m aios review week
```

Weekly review được tạo trong:

```text
data/05_Weekly_Reviews/
```

Mục đích là nhìn lại tuần này đã học gì, viết gì, gặp lỗi gì và tuần sau nên tập trung vào đâu.

## 8. Cập nhật index và tracker

Chạy:

```bash
python -m aios index
```

Lệnh này cập nhật:

- `data/README.md`;
- `data/04_Publication_Tracker/content-calendar.md`;
- `data/04_Publication_Tracker/published-posts.md`.

## 9. Kiểm tra trạng thái hệ thống

Chạy:

```bash
python -m aios status
```

Lệnh này hiển thị:

- số lượng notes;
- số lượng Viblo drafts;
- số lượng Facebook drafts;
- weekly review mới nhất;
- số draft chưa publish.

## 10. Kiểm tra sức khỏe hệ thống

Chạy:

```bash
python -m aios doctor
```

Nếu Google Drive remote chậm, có thể tăng timeout:

```bash
python -m aios doctor --timeout 60
```

Doctor kiểm tra:

- Python version;
- config có tồn tại và hợp lệ không;
- `local_root` có an toàn không;
- templates có đủ không;
- rclone có được cài chưa;
- Google Drive remote có truy cập được không;
- backup directory có sẵn không;
- trạng thái Git repo.

Doctor chỉ đọc thông tin, không sync và không sửa file.

## 11. Backup

Tạo backup thủ công:

```bash
python -m aios backup
```

Backup được lưu trong:

```text
data/08_Backups/
```

Khi chạy sync thật, AI Learning OS cũng tự tạo backup trước.

## 12. Đồng bộ Google Drive an toàn

AI Learning OS dùng rclone để đồng bộ với Google Drive.

Cài rclone trên Arch/CachyOS:

```bash
sudo pacman -S rclone
```

Cấu hình remote:

```bash
rclone config
```

Remote mặc định nên đặt tên là:

```text
gdrive
```

Tạo thư mục trên Drive:

```bash
rclone mkdir gdrive:AI-Learning-OS
```

### Lần đầu: dùng copy-up

Chạy:

```bash
python -m aios copy-up
```

`copy-up` an toàn hơn cho lần đầu vì nó copy dữ liệu local lên Drive và cố gắng giữ cấu trúc thư mục rỗng nếu rclone/backend hỗ trợ.

### Trước khi sync thật: luôn dry-run

Upload preview:

```bash
python -m aios sync-up --dry-run
```

Download preview:

```bash
python -m aios sync-down --dry-run
```

Dry-run không sửa file và không tạo backup.

### Sync thật

Upload local lên Drive:

```bash
python -m aios sync-up
```

Bạn phải gõ đúng:

```text
SYNC UP
```

Download từ Drive về local:

```bash
python -m aios sync-down
```

Bạn phải gõ đúng:

```text
SYNC DOWN
```

Cảnh báo quan trọng: `rclone sync` có thể xóa file ở phía đích. Vì vậy luôn chạy `--dry-run` trước và đọc kỹ output.

## 13. Workflow gợi ý hằng ngày

```bash
python -m aios note "chu de hom nay"
```

Sau khi viết note:

```bash
python -m aios viblo data/00_Inbox/YYYY-MM-DD-chu-de-hom-nay.md
```

Nếu muốn tạo post ngắn:

```bash
python -m aios facebook data/03_Blog_Drafts/Viblo/YYYY-MM-DD-chu-de-hom-nay.md
```

Kiểm tra trạng thái:

```bash
python -m aios status
```

## 14. Workflow gợi ý hằng tuần

```bash
python -m aios review week
python -m aios index
python -m aios backup
python -m aios sync-up --dry-run
python -m aios sync-up
```

## 15. Fish shell helpers

File helper nằm ở:

```text
scripts/install_fish_commands.fish
```

Các lệnh tắt:

```fish
newnote "git co ban"
newproject "document reader web"
syncai
reviewweek
```

## 16. Nguyên tắc an toàn

- Không commit `data/` lên Git nếu trong đó có note riêng tư.
- Không commit token, credentials, OAuth file hoặc rclone config.
- Không tự động publish lên Viblo/Facebook.
- Luôn tạo draft trước, đọc lại và chỉnh sửa thủ công.
- Luôn chạy `sync-up --dry-run` hoặc `sync-down --dry-run` trước sync thật.
- Nếu không chắc, chạy `python -m aios backup` trước.

## 17. Lệnh thường dùng

```bash
python -m aios init
python -m aios note "topic"
python -m aios project "project name"
python -m aios viblo path/to/note.md
python -m aios facebook path/to/article.md
python -m aios review week
python -m aios index
python -m aios status
python -m aios doctor --timeout 60
python -m aios backup
python -m aios copy-up
python -m aios sync-up --dry-run
python -m aios sync-up
```

AI Learning OS nên được dùng như một hệ thống nhỏ để học đều hơn, viết đều hơn và lưu lại quá trình phát triển của bản thân.
