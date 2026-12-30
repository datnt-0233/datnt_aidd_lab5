# Estimate

Estimate cho 15 màn hình của backlog LAB-5, khách hàng hư cấu. Số liệu lấy từ [data/backlog.json](./data/backlog.json), trùng với trường SWP và Giờ ước lượng trên [Project](https://github.com/users/datnt-0233/projects/1).

## 1. Báo cáo của skill

- Đường dẫn: [swp-report/report.html](./swp-report/report.html). GitHub chỉ hiện mã nguồn HTML, tải tệp về rồi mở bằng trình duyệt.
- Skill `tkm:estimate-swp`, mức xử lý `high`. Một mô hình chấm cả 122 mục; mô hình thứ hai chấm lại 7 mục có độ tin cậy thấp, 1 mục trùng và 6 mục lệch một bậc.
- SWP là điểm khối lượng: phạm vi công việc (Scope) nhân hệ số độ khó (Complexity), tra theo bảng cố định.

## 2. Issue mẫu

Skill tự chọn 5 mẫu: nhỏ nhất, ở giữa, lớn nhất, lệch xa mức giữa và mục hai mô hình chấm khác nhau. Người nộp chốt điểm trước, ước giờ sau.

| Issue | Skill chấm (Scope × Complexity → SWP) | Bạn chốt | Lý do |
|---|---|---|---|
| E10-01c ([#5](https://github.com/datnt-0233/datnt_aidd_lab5/issues/5)) Tra xuôi theo mã cá thể bò | 1 × 1 → 1 | 1 SWP, 3 giờ | Giữ. Dùng lại API tra xuôi, chỉ thêm một kiểu tra |
| E08-07b ([#117](https://github.com/datnt-0233/datnt_aidd_lab5/issues/117)) Màn kiểm tuyến: dải ca và bảng kết quả | 3 × 1 → 4 | 4 SWP, 4 giờ | Giữ. API đã tính sẵn, màn chỉ hiển thị |
| E11-08 ([#151](https://github.com/datnt-0233/datnt_aidd_lab5/issues/151)) Diễn tập chuyển phiên bản và đường lùi | 5 × 3 → 10 | 10 SWP, 16 giờ | Giữ. Nhiều bước nối nhau: sao lưu, đổi schema, nạp dữ liệu, lùi, làm lại |
| E02-01 ([#24](https://github.com/datnt-0233/datnt_aidd_lab5/issues/24)) Đăng nhập bằng tài khoản công ty và giữ phiên | 5 × 3 → 10 | **8 SWP**, 8 giờ | Hạ. OIDC có thư viện sẵn |
| E04-08 ([#62](https://github.com/datnt-0233/datnt_aidd_lab5/issues/62)) Làm rõ: hàng không in số lô nhà cung cấp, hàng thiếu truy xuất, lô từng sai khu | 1 × 0 → 1 | **3 SWP**, 4 giờ | Nâng. Phải trình bày phương án, không chỉ gửi câu hỏi |

Complexity là bậc độ khó, không phải số nhân. Hệ số nhân của từng bậc: 0 → 1; 1 → 1,25; 2 → 1,5; 3 → 2.

- Theo mẫu E04-08, sáu issue làm rõ cùng phân loại cũng lên 3 SWP. Tổng đổi từ 509 thành 521.
- E02-06 ([#31](https://github.com/datnt-0233/datnt_aidd_lab5/issues/31)), E03-06 ([#42](https://github.com/datnt-0233/datnt_aidd_lab5/issues/42)) và E09-09 ([#138](https://github.com/datnt-0233/datnt_aidd_lab5/issues/138)) cũng là việc làm rõ nhưng vẫn 1 SWP, vì skill xếp chúng vào phân loại khác. Đây là chỗ chưa đều, ảnh hưởng tối đa 6 SWP.

## 3. Cách quy ra giờ

**Giờ = SWP × 1,33, làm tròn tới 0,5 giờ.** Hệ số là trung vị của giờ ÷ SWP trên 5 mẫu: 1,0 · 1,0 · 1,33 · 1,6 · 3,0.

- Giờ là công của một người làm **có AI hỗ trợ** (PREMISE GĐ-17). Gồm code, test của issue và sửa sau review.
- Không gồm quản lý dự án, BrSE, thiết kế, UAT, đào tạo và dự phòng.
- Không mục nào quá 16 giờ; lớn nhất là 13,5 giờ.
- **Độ tin cậy thấp.** Năm mẫu chênh nhau 3 lần. Việc nhỏ tốn nhiều giờ hơn mỗi điểm, nên các mục 1 SWP có thể bị tính thiếu: E10-01c được ước 3 giờ, công thức cho 1,5 giờ. Hệ số cần tính lại bằng giờ thật sau sprint đầu.

## 4. Tổng theo epic

Chỉ cộng mục nhỏ nhất. Issue cha không mang điểm để khỏi cộng đôi.

| Epic | Số issue | Tổng SWP | Tổng giờ | Ghi chú |
|---|---|---|---|---|
| E01 ([#10](https://github.com/datnt-0233/datnt_aidd_lab5/issues/10)) Nền dữ liệu, giao dịch, tệp đính kèm, khung màn hình | 11 | 66 | 87 | – |
| E02 ([#23](https://github.com/datnt-0233/datnt_aidd_lab5/issues/23)) Đăng nhập, vai trò, người thứ hai duyệt | 7 | 34 | 45,5 | Có 1 issue làm rõ |
| E03 ([#32](https://github.com/datnt-0233/datnt_aidd_lab5/issues/32)) Ngưỡng nhiệt, hợp đồng khách–SKU, khu kho | 8 | 28 | 37 | Có 1 issue làm rõ |
| E04 ([#43](https://github.com/datnt-0233/datnt_aidd_lab5/issues/43)) Kiểm nhập và tồn kho | 16 | 59 | 79,5 | Có 1 issue làm rõ |
| E05 ([#63](https://github.com/datnt-0233/datnt_aidd_lab5/issues/63)) Đơn hàng và phân bổ | 12 | 42 | 56 | Có 1 issue làm rõ |
| E06 ([#77](https://github.com/datnt-0233/datnt_aidd_lab5/issues/77)) Xác nhận giao và đảo giao | 8 | 28 | 37,5 | Có 1 issue làm rõ |
| E07 ([#88](https://github.com/datnt-0233/datnt_aidd_lab5/issues/88)) Lập tuyến, công bố, phiên bản | 8 | 40 | 53 | Gồm chặng về kho, tính vào giờ lái |
| E08 ([#98](https://github.com/datnt-0233/datnt_aidd_lab5/issues/98)) Giới hạn giờ lái xe tải từ 2024 | 22 | 80 | 106 | Tách riêng từng giới hạn giờ lái; có 3 issue làm rõ |
| E09 ([#125](https://github.com/datnt-0233/datnt_aidd_lab5/issues/125)) Nhiệt độ và HACCP | 12 | 48 | 63,5 | Có 2 issue làm rõ |
| E10 ([#1](https://github.com/datnt-0233/datnt_aidd_lab5/issues/1)) Truy xuất nguồn gốc | 7 | 25 | 33 | – |
| E11 ([#140](https://github.com/datnt-0233/datnt_aidd_lab5/issues/140)) Kiểm thử hệ thống và phát hành | 11 | 71 | 93,5 | Kiểm thử toàn hệ thống và phát hành |
| **Tổng** | **122** | **521** | **691,5** | Khoảng 86,4 MD |

## 5. So với LAB-1

Một MD tính 8 giờ. LAB-1 lấy các dòng WBS gần nhất với từng epic; E11 lấy cả khối vì LAB-1 không tách theo màn hình.

| Phần | LAB-1 | LAB-5 | Chênh | Vì sao |
|---|---|---|---|---|
| E01 Nền dữ liệu, giao dịch, tệp đính kèm, khung màn hình | 47 MD | 10,9 MD | −36,1 MD | Nền dùng lại một phần từ LAB-2 (GĐ-15) |
| E02 Đăng nhập, vai trò, người thứ hai duyệt | 90 MD | 5,7 MD | −84,3 MD | LAB-1 có màn quản lý người dùng và vai trò, LAB-5 không có |
| E03 Ngưỡng nhiệt, hợp đồng khách–SKU, khu kho | 56 MD | 4,6 MD | −51,4 MD | LAB-1 tính cả sức chứa từng vị trí và gán thiết bị đo vào khu, LAB-5 không có |
| E04 Kiểm nhập và tồn kho | 98 MD | 9,9 MD | −88,1 MD | LAB-1 tính thêm giao diện máy cầm tay |
| E05 Đơn hàng và phân bổ | 92 MD | 7 MD | −85 MD | Cùng phạm vi phân bổ; lệch chủ yếu do cách ước giờ |
| E06 Xác nhận giao và đảo giao | 23 MD | 4,7 MD | −18,3 MD | LAB-1 tính cả xem chứng từ giao (ảnh, chữ ký), LAB-5 không có |
| E07 Lập tuyến, công bố, phiên bản | 57 MD | 6,6 MD | −50,4 MD | LAB-5 thêm chặng về kho; lệch do cách ước giờ |
| E08 Giới hạn giờ lái xe tải từ 2024 | 57 MD | 13,2 MD | −43,8 MD | LAB-5 rộng hơn: thêm số dư đầu kỳ, gom ca, bình quân 2 ngày. Giờ vẫn thấp hơn nên cần theo dõi kỹ |
| E09 Nhiệt độ và HACCP | 102 MD | 7,9 MD | −94,1 MD | LAB-5 chỉ nạp tệp và ghi tay, chưa có phần vệ sinh |
| E10 Truy xuất nguồn gốc | 42 MD | 4,1 MD | −37,9 MD | Cùng phạm vi tra xuôi, tra ngược; lệch chủ yếu do cách ước giờ |
| E11 Kiểm thử hệ thống và phát hành | 209 MD | 11,7 MD | −197,3 MD | LAB-1 gồm toàn bộ kiểm thử hệ thống và hạ tầng của 58 màn hình |
| **Tổng** | **873 MD** | **86,4 MD** | **−786,6 MD** | LAB-5 bằng khoảng một phần mười LAB-1 |

**Phần lệch giải thích được.** Tính thô trên E01 đến E10, là phần chức năng:

| Bước | Còn lại |
|---|---|
| LAB-1 ban đầu | 664 MD |
| Bỏ dự phòng 20% và hệ số kinh nghiệm 1,1 | 503 MD |
| Bỏ công QA riêng, khoảng 40% công phát triển | 359 MD |
| Trừ 15% nhờ AI, theo đúng mức LAB-1 đã dùng | 305 MD |
| LAB-5, E01 đến E10 | 75 MD |

**Phần chưa giải thích được.** Sau khi trừ hết, LAB-1 vẫn gấp khoảng 4 lần LAB-5. Phạm vi hẹp hơn và code LAB-2 dùng lại chỉ lý giải một phần, chưa đo được bao nhiêu. Phần còn lại đến từ giờ ước của 5 mẫu: chúng giả định AI giúp nhanh hơn nhiều so với mức 15% của LAB-1, và chưa có số đo nào chứng minh.

**Cách dùng.** SWP dùng để so độ lớn giữa các issue và xếp sprint. Tổng giờ này **chưa dùng để báo giá** hay hứa ngày với khách. Hệ số không được chỉnh cho khớp LAB-1.
