# AI report

AI là Claude Code, dùng bộ skill Takumi. AI làm bản nháp, chạy script và tự soát; người nộp quyết ở ba chốt A, B, C. Đây là bài tập trên khách hàng hư cấu, không phải kinh nghiệm dự án thật.

## 1. Skill và prompt cho từng việc

| Việc | Skill/công cụ | Prompt hoặc cách dùng | Kết quả |
|---|---|---|---|
| Lập kế hoạch | `tkm:create-plan` | "LAB-5 — Break task, GitHub Project và báo cáo tiến độ… hãy lên plan làm bằng takumi" | 6 bước, 3 chốt người duyệt |
| Chia task | `tkm:takumi` theo plan | Soát từng đơn vị U-01 đến U-22 của LAB-4, ghi chỗ hở, chia epic → issue → sub-issue, mỗi giới hạn giờ lái một mục | 11 epic, 141 issue và sub-issue |
| Đưa lên Project | [github-project-sync](./skills/github-project-sync/SKILL.md), skill tự viết | `sync` để tạo issue, nối cha–con, điền trường; `verify` để đọc lại | 152/152 mục khớp |
| Chấm SWP | `tkm:estimate-swp` | `/tkm:estimate-swp <link Project> --level high --no-push-kpi` | 122 mục, 521 SWP |
| Quy giờ | Script theo công thức đã chốt | Trung vị giờ ÷ SWP của 5 issue mẫu, làm tròn 0,5 giờ | Hệ số 1,33, tổng 691,5 giờ |
| Báo cáo tiến độ | Script tính từ nhật ký sprint | AI soạn kịch bản, người nộp duyệt, số trong báo cáo tính từ `data/sprint-1-log.json` | [progress-report.md](./progress-report.md) |

**Agent ghi SWP lên Project thế nào.** Skill chấm điểm chỉ đọc, không ghi. Sau khi người nộp chốt mẫu, Agent ghi điểm cuối vào `data/backlog.json`, rồi `github-project-sync` ghi vào hai trường SWP và Giờ ước lượng. Script đọc lại Project và so từng mục. Issue cha để trống trường điểm, chỉ ghi tổng trong nội dung.

## 2. Review output AI

### Người nộp quyết ở đâu

| Chốt | AI trình gì | Người nộp quyết |
|---|---|---|
| A. Danh sách issue | Tóm tắt 11 epic, 122 mục nhỏ nhất, 13 thay đổi so với LAB-4 | Duyệt cả, giữ 122 mục dù plan dự kiến 60–75 |
| B. Điểm và giờ | 5 issue mẫu, hỏi từng cái | Giữ 3 mẫu; hạ E02-01 từ 10 xuống 8; nâng E04-08 từ 1 lên 3 và nâng cả nhóm cùng loại; ước giờ cho cả 5 |
| B. Hệ số giờ | Cảnh báo 5 mẫu chênh 3 lần và tổng thấp hơn LAB-1 khoảng 10 lần; AI nghiêng về ước lại | Giữ giờ, hiểu là làm có AI hỗ trợ, ghi rõ lý do lệch |
| C. Sprint giả lập | Kịch bản 21 issue và 4 rủi ro | Duyệt cả hai. Sau đó AI sửa theo bản soát: tách mốc, thêm rủi ro thứ năm, bổ sung hành động |

Người nộp trả lời bằng cách chọn phương án AI đưa ra. Người nộp **không** đọc lại từng issue trong 122 mục; phần đó chỉ có script kiểm và AI tự soát.

### Vấn đề và cách xử lý

| Vấn đề | Ai phát hiện | Xử lý |
|---|---|---|
| AI định ghi ba điều thành giả định, trong khi RFP đã nêu rõ | AI, khi đối chiếu với RFP | Đổi thành sửa thiết kế: PREMISE T-10, T-11, T-12 |
| Spec LAB-4 không tính chặng về kho, nên giờ tài xế bị thấp | AI, khi soát spec | PREMISE T-04, thêm issue E07-05 |
| Script dừng ở mục 139 trên 152 vì Project tự thêm sub-issue | Script tự dừng | Thêm theo từng tầng, đọc lại giữa các tầng |
| Bộ chấm của skill không đọc được tệp, trả về 0 mục | Bộ chấm tự báo | Giao cho agent khác, cùng mô hình và quy tắc |
| Ba lý do trong bảng so với LAB-1 viết sai | AI, khi đối chiếu user story LAB-1 | Sửa theo LAB-1 |
| Tài khoản GitHub đang bật không phải chủ repo | Chốt an toàn trong script | Dừng, chưa ghi gì; chạy lại đúng tài khoản |
| Báo cáo tiến độ ghi phần nền đã xong, trong khi còn năm phần chưa làm | Agent soát độc lập | Ghi rõ phần chưa làm, định nghĩa lại mốc M1 |
| Mốc 29/01 gồm cả bộ kiểm phải chờ phần lập tuyến của tháng 2 | Agent soát độc lập | Tách M2 và M3, thêm phụ thuộc vào rủi ro |
| Burndown ngày 13/01 chỉ giải thích 2 trên 16 SWP lệch | Agent soát độc lập | Liệt kê đủ từng issue |
| Issue luật giờ lái không ghi phụ thuộc vào câu hỏi gửi khách | Agent soát độc lập | Nối E08-01 với E08-12 trên Project |

## 3. Điểm đặc biệt, chỗ hiệu quả, chỗ chưa tốt

**Điểm đặc biệt**

- Mọi số nằm trong một nguồn là `data/backlog.json`. Hai script kiểm bắt được lệch giữa Project, báo cáo HTML, estimate và báo cáo tiến độ.
- Script kiểm đã được thử bằng cách cố ý làm hỏng dữ liệu, để chắc nó báo lỗi thật.

**Chỗ hiệu quả**

- Soát 22 đơn vị thiết kế và chỉ ra 24 chỗ hở, mỗi chỗ có cách xử lý.
- Tạo và nối 152 issue, đọc lại từng trường mà không phải làm tay.
- Tách từng giới hạn giờ lái, nên báo cáo chỉ được đúng câu trả lời nào của khách đang chặn việc nào.

**Chỗ chưa tốt**

- **Giờ chưa đáng tin.** Hệ số dựa trên 5 mẫu chênh nhau 3 lần. Sau khi trừ các khác biệt tính được, LAB-1 vẫn gấp khoảng 4 lần LAB-5.
- **Điểm chưa đều.** Ba issue làm rõ (E02-06, E03-06, E09-09) vẫn 1 SWP trong khi nhóm tương tự đã lên 3.
- **Chấm hai lần chưa trúng chỗ khó.** Quy tắc của skill chỉ chọn 7 issue làm rõ để chấm lại, không có issue giờ lái nào.
- **AI viết báo cáo lạc quan quá.** Bản đầu nói quá phần đã xong; một agent không tham gia viết mới chỉ ra.
- **AI tự soát AI.** Phần lớn lỗi do AI tự thấy, nên lỗi AI không nghĩ tới có thể còn sót.
- **Sprint là kịch bản dựng sẵn.** Nó cho thấy cách báo cáo, không chứng minh được tốc độ của đội.
