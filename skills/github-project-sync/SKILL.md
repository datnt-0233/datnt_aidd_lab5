---
name: github-project-sync
description: Đưa backlog từ data/backlog.json lên GitHub Issues và Project, ghi SWP, giờ, trạng thái, Iteration, rồi đọc lại để so.
---

# github-project-sync

`data/backlog.json` là nguồn duy nhất. Sửa ở đó rồi chạy lại, không sửa tay trên Project.

## Cần có

- `gh` đăng nhập đúng chủ repo, có quyền `project`. Sai tài khoản thì script dừng.
- Repo đã tạo sẵn. Script không tạo repo.

## Cách dùng

```bash
python3 skills/github-project-sync/scripts/sync.py sync --repo <chủ>/<repo> --project "<tên Project>" --epic E10
```

Mặc định chỉ in việc sẽ làm. Người dùng xem và đồng ý rồi mới thêm `--apply`. Chạy một epic trước, xem trên GitHub, rồi bỏ `--epic` để chạy hết.

```bash
python3 skills/github-project-sync/scripts/sync.py verify --repo <chủ>/<repo> --project "<tên Project>"
```

## Quy tắc

- Mỗi issue mang dấu `<!-- key:E08-05 -->`. Chạy lại thì tìm theo dấu này nên không tạo trùng.
- Project tự thêm sub-issue khi có issue cha. Script thêm từng tầng và đọc lại giữa các tầng để không trùng.
- Lỗi đầu tiên là dừng. Chạy lại sẽ làm tiếp phần còn thiếu.
- SWP và giờ chỉ ghi khi người đã duyệt và đã điền vào `backlog.json`. Ô trống thì script không đụng tới.
- `verify` so số lượng, issue cha, nhãn, nội dung và mọi trường. Chưa khớp thì chưa báo xong.
