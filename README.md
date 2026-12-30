# Yuki Cold Logistics — LAB-5 · Mã học viên: datnt-0233 · Đề: Product B

Backlog, estimate và báo cáo tiến độ cho hệ thống chuỗi kho lạnh thực phẩm. **Khách hàng hư cấu, sprint giả lập, chưa có code.** Trạng thái Done trên Project chỉ là dữ liệu bài tập.

## Tổng quan

- **Backlog chia từ:** bộ spec LAB-4, nộp ngày 30/12/2026.
- **PREMISE có thay đổi:** 13 dòng thêm, bỏ, sửa so với LAB-4 và 9 giả định mới. Xem [PREMISE.md](./PREMISE.md).
- **Quy mô:** 11 epic, 86 issue, 55 sub-issue. 122 mục nhỏ nhất mang điểm: 521 SWP, 691,5 giờ.
- **Sprint giả lập đã chạy:** Sprint 1, 04/01/2027 đến 15/01/2027, xong 85 trên 101 SWP.

## Link

- **Repo:** https://github.com/datnt-0233/datnt_aidd_lab5
- **Project:** https://github.com/users/datnt-0233/projects/1
- **Báo cáo HTML của skill:** [swp-report/report.html](./swp-report/report.html). GitHub chỉ hiện mã nguồn, tải tệp về rồi mở bằng trình duyệt.
- **Mở thử bằng cửa sổ ẩn danh:** đã mở thử ngày 30/12/2026. Repo, Project và báo cáo tiến độ mở được trong cửa sổ ẩn danh của Chrome, không cần đăng nhập (AI mở và chụp màn hình).

## Cấu trúc repo

| File/thư mục | Nội dung |
|---|---|
| [README.md](./README.md) | Tổng quan, link và bảng spec → epic |
| [PREMISE.md](./PREMISE.md) | Thay đổi so với LAB-4, giả định, hướng đã chốt |
| [task-breakdown.md](./task-breakdown.md) | Nguyên tắc chia, spec → issue, ràng buộc đặc thù, chỗ hở của spec |
| [estimate.md](./estimate.md) | Issue mẫu, cách quy giờ, tổng theo epic, so với LAB-1 |
| [progress-report.md](./progress-report.md) | Báo cáo Sprint 1: trạng thái, burndown, rủi ro |
| [AI-report.md](./AI-report.md) | Cách dùng AI, người review bước nào, chỗ tốt và chưa tốt |
| [data/](./data/) | `backlog.json` là nguồn của mọi issue; `sprint-1-log.json` là nhật ký sprint giả lập; `burndown.svg` vẽ từ nhật ký đó; hai script kiểm số liệu |
| [swp-report/](./swp-report/) | Báo cáo HTML của skill chấm SWP |
| [skills/](./skills/) | `github-project-sync`: đưa backlog lên Project rồi đọc lại để so |
| [.gitignore](./.gitignore) | Tệp không đưa lên repo |

## Spec → epic

Mã U-xx là đơn vị thiết kế của LAB-4. Chi tiết tới từng issue nằm ở [task-breakdown.md](./task-breakdown.md).

| Spec | Epic trên Project | Ghi chú |
|---|---|---|
| U-01 Nền dữ liệu, U-07 Tệp đính kèm, U-22 Khung màn hình | [#10](https://github.com/datnt-0233/datnt_aidd_lab5/issues/10) — Nền dữ liệu, giao dịch, tệp đính kèm, khung màn hình | Mọi luật kiểm ở server, trong cùng transaction. Rà tiếng Nhật thuộc E11 |
| U-02 Đăng nhập và vai trò, U-03 Người thứ hai duyệt; PREMISE T-02 | [#23](https://github.com/datnt-0233/datnt_aidd_lab5/issues/23) — Đăng nhập, vai trò, người thứ hai duyệt | Vai trò đặc quyền xác thực nhiều bước, không tự duyệt việc của mình |
| U-04 Phiên bản luật, U-05 Hợp đồng khách–SKU, U-06 Khu kho; PREMISE T-12 | [#32](https://github.com/datnt-0233/datnt_aidd_lab5/issues/32) — Ngưỡng nhiệt, hợp đồng khách–SKU, khu kho | Ba dải nhiệt; cửa sổ giao 1/3, 1/2 theo từng hợp đồng. Phần luật giờ lái của U-04 thuộc E08 |
| U-08 Kiểm nhập, U-09 Tồn kho; PREMISE T-10, T-11 | [#43](https://github.com/datnt-0233/datnt_aidd_lab5/issues/43) — Kiểm nhập và tồn kho | Hạn tiêu thụ chặn cứng; truy xuất gạo, bò |
| U-10 Đơn hàng, U-11 Phân bổ; PREMISE T-13 | [#63](https://github.com/datnt-0233/datnt_aidd_lab5/issues/63) — Đơn hàng và phân bổ | Cấm ngày ngược, hạn sớm xuất trước |
| U-12 Xác nhận giao, U-13 Đảo giao; PREMISE T-07 | [#77](https://github.com/datnt-0233/datnt_aidd_lab5/issues/77) — Xác nhận giao và đảo giao | Ngày ngược so với hàng khách đã nhận; dòng sai thì đảo, không xóa |
| U-14 Lập tuyến, U-17 Công bố; PREMISE T-04 | [#88](https://github.com/datnt-0233/datnt_aidd_lab5/issues/88) — Lập tuyến, công bố, phiên bản | Chặng về kho tính vào giờ làm của tài xế |
| U-15 Sổ giờ, U-16 Kiểm giờ lái, phần giờ lái của U-04 | [#98](https://github.com/datnt-0233/datnt_aidd_lab5/issues/98) — Giới hạn giờ lái xe tải từ 2024 | **Giới hạn giờ lái xe tải từ 04/2024.** Mỗi giới hạn một issue |
| U-18 Số đo và case, U-19 Duyệt báo động, U-20 Hồ sơ ngày; PREMISE T-05 | [#125](https://github.com/datnt-0233/datnt_aidd_lab5/issues/125) — Nhiệt độ và HACCP | Duyệt báo động trong 15 phút, tự cách ly lô |
| U-21 Truy xuất | [#1](https://github.com/datnt-0233/datnt_aidd_lab5/issues/1) — Truy xuất nguồn gốc | Tra xuôi và ngược, tối đa 60 giây |
| `YUKI_DESIGN.md` mục 4, 8, 9, 10; PREMISE T-01, T-03 | [#140](https://github.com/datnt-0233/datnt_aidd_lab5/issues/140) — Kiểm thử hệ thống và phát hành | Thử tải 80 người, phục hồi, chuyển phiên bản |
