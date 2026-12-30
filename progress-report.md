# Báo cáo tiến độ — Sprint 1

> **Dữ liệu giả lập.** Yuki là khách hàng hư cấu. Đội, ngày, trạng thái và trả lời của khách đều dựng cho bài tập; không có code thật. Trên GitHub, ngày đóng issue là ngày làm bài, không phải ngày trong sprint.

**Tóm tắt.** Hoàn thành 85 trên 101 SWP (SWP là điểm đo khối lượng công việc). Đã xong cấu trúc dữ liệu, đăng nhập và kiểm quyền. Chưa làm các phần nền còn lại: chống gửi trùng, nhật ký thao tác, tệp đính kèm, kiểm dữ liệu nhập và xác thực nhiều bước. Phần giờ lái xe tải **đang bị chặn vì chưa có bốn ngày mốc từ Yuki**.

**Yuki cần trả lời trước 20/01/2027:**

1. Bốn ngày mốc để tính giờ lái: ngày bắt đầu khối 2 tuần, bắt đầu năm, bắt đầu tháng và bắt đầu tuần ([#122](https://github.com/datnt-0233/datnt_aidd_lab5/issues/122) E08-12).
2. Yuki có thỏa thuận lao động cho phép tới 3.400 giờ mỗi năm và 310 giờ mỗi tháng không ([#122](https://github.com/datnt-0233/datnt_aidd_lab5/issues/122) E08-12).
3. Ca làm vắt qua cuối tháng tính vào tháng nào, và giờ làm ngày nghỉ luật định có tính vào 960 giờ làm thêm không ([#123](https://github.com/datnt-0233/datnt_aidd_lab5/issues/123) E08-13).

Câu 1 và 2 đã gửi ngày 04/01, xin trả lời trước 08/01, đã nhắc hai lần. Câu 3 gửi ngày 11/01. Hạn 20/01 để đội còn 8 ngày làm việc tới mốc 29/01: nhập ngày mốc, làm ba giới hạn theo kỳ (12 giờ), kiểm và sửa. Trả lời trễ thì mốc này trễ theo. Hệ thống được thiết kế để không cho công bố tuyến khi thiếu các ngày mốc.

## 1. Iteration

- **Sprint 1**, 04/01/2027 đến 15/01/2027, 10 ngày làm việc. Báo cáo chốt cuối ngày 15/01.
- Đội giả định: BE-1, BE-2, FE-1, QA-1 làm toàn thời gian; BrSE-1 làm bán thời gian để trao đổi với khách.
- Cam kết 21 issue, 101 SWP, 133,5 giờ. Không ai nhận quá 80% thời gian.
- Mục tiêu: xong nền dữ liệu, đăng nhập và quyền; dựng phần đầu của kiểm giờ lái xe tải.

| Mốc | Ngày | Tình trạng |
|---|---|---|
| M1. Cấu trúc dữ liệu, đăng nhập và kiểm quyền | 15/01/2027 | Đạt. Không gồm các phần nền chưa làm nêu ở trên |
| M2. Từng giới hạn giờ lái chạy đúng khi kiểm riêng | 29/01/2027 | **Có nguy cơ trễ**, đang chờ Yuki |
| M3. Kiểm gộp mọi giới hạn, lập và công bố được tuyến | 26/02/2027 | **Có nguy cơ trễ**, phụ thuộc M2 và phần lập tuyến |

## 2. Trạng thái

Chỉ đếm việc đã cam kết trong Sprint 1. Issue cha không tính để khỏi cộng đôi.

| Trạng thái | Số issue | Tổng SWP | Ghi chú |
|---|---|---|---|
| Done | 16 | 85 | Cấu trúc dữ liệu, đăng nhập, quyền, duyệt hai người, khung màn hình, gộp tuyến thành ca và hai giới hạn giờ lái đầu tiên |
| In Review | 2 | 5 | [#110](https://github.com/datnt-0233/datnt_aidd_lab5/issues/110) E08-05e và [#30](https://github.com/datnt-0233/datnt_aidd_lab5/issues/30) E02-05, chờ QA-1 kiểm |
| In Progress | 1 | 3 | [#123](https://github.com/datnt-0233/datnt_aidd_lab5/issues/123) E08-13, đã hỏi Yuki, chờ trả lời |
| Blocked | 2 | 8 | [#122](https://github.com/datnt-0233/datnt_aidd_lab5/issues/122) E08-12 chờ Yuki; [#99](https://github.com/datnt-0233/datnt_aidd_lab5/issues/99) E08-01 không nghiệm thu được vì thiếu ngày mốc |
| Todo | 0 | 0 | Mọi issue cam kết đều đã bắt đầu |
| **Tổng cam kết** | **21** | **101** | Còn 16 SWP chưa xong |

Ngoài sprint còn 101 issue, 420 SWP, trạng thái Todo. Năm issue chưa xong sẽ chuyển sang Sprint 2. Project giữ nguyên trạng thái tại ngày chốt báo cáo.

## 3. Burndown

SWP còn lại cuối mỗi ngày. Chỉ trừ khi issue Done, không trừ phần đang làm. Số tính từ [data/sprint-1-log.json](./data/sprint-1-log.json).

```mermaid
xychart-beta
    title "SWP còn lại, Sprint 1 (giả lập)"
    x-axis ["04/01", "05/01", "06/01", "07/01", "08/01", "11/01", "12/01", "13/01", "14/01", "15/01"]
    y-axis "SWP" 0 --> 110
    line [101, 82, 77, 58, 47, 39, 21, 8, 3, 0]
    line [101, 82, 77, 58, 58, 50, 34, 24, 17, 16]
```

Đường kết thúc ở 0 là kế hoạch, đường kết thúc ở 16 là thực tế.

| Ngày | Kế hoạch | Thực tế | Lệch |
|---|---|---|---|
| 04/01 | 101 | 101 | 0 |
| 05/01 | 82 | 82 | 0 |
| 06/01 | 77 | 77 | 0 |
| 07/01 | 58 | 58 | 0 |
| 08/01 | 47 | 58 | 11 |
| 11/01 | 39 | 50 | 11 |
| 12/01 | 21 | 34 | 13 |
| 13/01 | 8 | 24 | 16 |
| 14/01 | 3 | 17 | 14 |
| 15/01 | 0 | 16 | 16 |

**Vì sao lệch:**

- **08/01, lệch 11.** [#26](https://github.com/datnt-0233/datnt_aidd_lab5/issues/26) E02-03 chưa xong như dự kiến (8 SWP) và Yuki chưa trả lời [#122](https://github.com/datnt-0233/datnt_aidd_lab5/issues/122) E08-12 (3 SWP).
- **11/01, lệch 11.** Kiểm thử trả lại [#26](https://github.com/datnt-0233/datnt_aidd_lab5/issues/26) E02-03: vai trò Kiểm toán vẫn dùng được một chức năng sửa dữ liệu. Lỗi sửa xong ngày 12/01, kèm kiểm mọi chức năng sửa dữ liệu với cả 11 vai trò. Việc này mất 15,5 giờ thay vì 10,5, làm [#28](https://github.com/datnt-0233/datnt_aidd_lab5/issues/28) E02-04a rồi [#33](https://github.com/datnt-0233/datnt_aidd_lab5/issues/33) E03-01 trễ mỗi việc một ngày.
- **13/01, lệch 16.** Gồm [#33](https://github.com/datnt-0233/datnt_aidd_lab5/issues/33) E03-01 (5), [#30](https://github.com/datnt-0233/datnt_aidd_lab5/issues/30) E02-05 (4), [#122](https://github.com/datnt-0233/datnt_aidd_lab5/issues/122) E08-12 (3) và ba giới hạn giờ lái [#106](https://github.com/datnt-0233/datnt_aidd_lab5/issues/106) E08-05a, [#107](https://github.com/datnt-0233/datnt_aidd_lab5/issues/107) E08-05b, [#110](https://github.com/datnt-0233/datnt_aidd_lab5/issues/110) E08-05e (4). Ba giới hạn trễ vì [#106](https://github.com/datnt-0233/datnt_aidd_lab5/issues/106) E08-05a mất 7 giờ thay vì 2,5: hai ca sát nhau rơi vào cùng một khoảng 24 giờ nên phải viết lại cách tính.
- **15/01, còn 16.** Trong đó 8 SWP bị chặn vì thiếu ngày mốc, 5 SWP chờ kiểm, 3 SWP chờ Yuki trả lời.

## 4. Rủi ro

| Rủi ro | Issue | Ảnh hưởng tới mốc nào | Hành động | Ai làm, khi nào |
|---|---|---|---|---|
| **Yuki chưa cho ngày mốc.** Chưa nghiệm thu được giới hạn 88 giờ/2 tuần, 284 giờ/tháng, 3.300 giờ/năm và làm thêm 960 giờ | [#122](https://github.com/datnt-0233/datnt_aidd_lab5/issues/122) E08-12, [#99](https://github.com/datnt-0233/datnt_aidd_lab5/issues/99) E08-01, [#112](https://github.com/datnt-0233/datnt_aidd_lab5/issues/112) E08-06a, [#113](https://github.com/datnt-0233/datnt_aidd_lab5/issues/113) E08-06b, [#114](https://github.com/datnt-0233/datnt_aidd_lab5/issues/114) E08-06c | M2 trễ nếu quá 20/01, kéo theo M3 | Họp với Yuki, mang bảng so các cách chọn ngày. Trong lúc chờ, làm tiếp bằng ngày thử và không nghiệm thu | BrSE-1, họp 19/01, chốt trước 20/01 |
| **Yuki trả lời khác cách đang tạm chọn** về ca vắt cuối tháng và 960 giờ. Đội đang chọn cách tính chặt hơn nên không chặn việc | [#123](https://github.com/datnt-0233/datnt_aidd_lab5/issues/123) E08-13, [#113](https://github.com/datnt-0233/datnt_aidd_lab5/issues/113) E08-06b, [#114](https://github.com/datnt-0233/datnt_aidd_lab5/issues/114) E08-06c | M2, phải sửa giới hạn theo tháng, năm và làm thêm | Hỏi trong cùng cuộc họp, kèm hai kết quả tính khác nhau | BrSE-1, họp 19/01 |
| **Việc tốn hơn ước lượng.** Hai việc đã vượt: kiểm quyền 15,5 so với 10,5 giờ, một giới hạn giờ lái 7 so với 2,5 giờ | [#108](https://github.com/datnt-0233/datnt_aidd_lab5/issues/108) E08-05c, [#109](https://github.com/datnt-0233/datnt_aidd_lab5/issues/109) E08-05d, [#112](https://github.com/datnt-0233/datnt_aidd_lab5/issues/112) E08-06a, [#113](https://github.com/datnt-0233/datnt_aidd_lab5/issues/113) E08-06b, [#114](https://github.com/datnt-0233/datnt_aidd_lab5/issues/114) E08-06c | M2 | Ước lại năm giới hạn còn lại; soạn ca kiểm ở sát mức giới hạn trước khi viết luật | BE-2 ước lại 18/01; QA-1 soạn ca kiểm trước 20/01 |
| **BE-2 giữ quá nhiều việc:** 267,5 trên 691,5 giờ của cả backlog. Sprint 1 đã nhận 47,5 trên 48 giờ cho phép nên không còn chỗ xử lý sự cố | [#108](https://github.com/datnt-0233/datnt_aidd_lab5/issues/108) E08-05c, [#109](https://github.com/datnt-0233/datnt_aidd_lab5/issues/109) E08-05d, [#102](https://github.com/datnt-0233/datnt_aidd_lab5/issues/102) E08-03a | M2, M3 | Chuyển ba issue này cho BE-1. Mới bớt 11,5 giờ, BE-2 còn 256; phải chia lại tiếp khi lập Sprint 3 | BE-2 bàn giao cho BE-1, 18/01 |
| **Sprint 3 trùng Tết,** mùng 1 là 06/02/2027. Kiểm gộp giờ lái phải chờ phần lập tuyến, mà phần này chờ [#16](https://github.com/datnt-0233/datnt_aidd_lab5/issues/16) E01-02 và [#17](https://github.com/datnt-0233/datnt_aidd_lab5/issues/17) E01-03 chưa làm | [#90](https://github.com/datnt-0233/datnt_aidd_lab5/issues/90) E07-02, [#92](https://github.com/datnt-0233/datnt_aidd_lab5/issues/92) E07-04, [#95](https://github.com/datnt-0233/datnt_aidd_lab5/issues/95) E07-06a, [#116](https://github.com/datnt-0233/datnt_aidd_lab5/issues/116) E08-07a, [#121](https://github.com/datnt-0233/datnt_aidd_lab5/issues/121) E08-11 | M3, có thể trễ dù Yuki trả lời đúng hạn | Chốt lịch nghỉ, giảm cam kết Sprint 3, làm hai việc đang chặn ngay đầu Sprint 2, báo Yuki ngày mới nếu M3 đổi | BrSE-1 chốt lịch trước 22/01; BE-2 bắt đầu E01-02 ngày 18/01 |
