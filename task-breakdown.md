# Task breakdown

Chia từ bộ spec LAB-4, đã tính các thay đổi trong [PREMISE.md](./PREMISE.md). Danh sách đầy đủ kèm tiêu chí nghiệm thu nằm trong [data/backlog.json](./data/backlog.json).

## 1. Nguyên tắc chia task

**Quy mô:** 11 epic, 86 issue, 55 sub-issue. Có 122 mục nhỏ nhất mang SWP và giờ.

- **Độ hạt.** Một mục nhỏ nhất do một người làm, cho ra một kết quả kiểm được, dự kiến không quá 16 giờ. Việc dưới khoảng 2 giờ gộp vào mục liền kề.
- **Khi nào tách sub-issue.** Khi issue chứa nhiều luật kiểm riêng được, hoặc phần server và phần màn hình do hai người làm. Không tách chỉ để cho đủ số.
- **Epic → issue → sub-issue.** Epic là một mảng nghiệp vụ. Issue là một kết quả người dùng hoặc đội nhìn thấy được. Sub-issue là một luật hoặc một lớp của issue đó. Chỉ mục nhỏ nhất mang SWP và giờ; issue cha chỉ hiện tổng để không cộng đôi.
- **Định nghĩa xong.** Đạt mọi tiêu chí nghiệm thu; có test cho luật; lỗi trả đúng mã; đã review; không còn câu hỏi nào chặn.
- **Test đi cùng luật.** Mỗi luật có test ngay trong issue của nó. Epic E11 chỉ chứa kiểm thử toàn hệ thống.
- **Việc làm rõ là issue riêng**, nhãn `lam-ro`, để câu hỏi treo có người theo và có hạn.

## 2. Spec → issue

| Spec | Epic | Issue/sub-issue | Phần spec chưa thành issue và vì sao |
|---|---|---|---|
| U-01 Nền dữ liệu, transaction, chống gửi trùng | E01 | E01-01 (gồm sub-issue), E01-02, E01-03, E01-04, E01-08 | – |
| U-02 Đăng nhập, 11 vai trò, trang chủ | E02, E11 | E02-01, E02-02, E02-03, E02-05, E02-06, E11-07 | Màn quản lý người dùng: ngoài 15 màn hình |
| U-03 Người thứ hai duyệt | E02, E04 | E02-04 (gồm sub-issue), E02-05, E04-04b | – |
| U-04 Phiên bản ngưỡng nhiệt, luật giờ lái | E03, E08 | E03-01, E03-02, E08-01, E08-12 | – |
| U-05 Hợp đồng khách–SKU | E03, E05 | E03-03 (gồm sub-issue), E05-05c, E05-08 | – |
| U-06 Khu kho, danh sách chọn | E03 | E03-04 (gồm sub-issue), E03-05, E03-06 | Màn quản lý SKU, nhà cung cấp: ngoài 15 màn hình |
| U-07 Tệp đính kèm | E01 | E01-05 | – |
| U-08 Kiểm nhập, hàng về | E04 | E04-01 (gồm sub-issue), E04-02, E04-03, E04-04 (gồm sub-issue), E04-05, E04-08 | Lịch nhận hàng, xin dải nhiệt tạm: chưa thiết kế |
| U-09 Tồn kho, vòng đời lô | E03, E04 | E03-06, E04-06, E04-07 (gồm sub-issue), E04-08 | Sức chứa, gợi ý chỗ cất, kiểm kê: chưa thiết kế |
| U-10 Nhập, xem, hủy đơn | E05 | E05-01, E05-02, E05-03, E05-04, E05-08 | Sửa đơn đã lưu: LAB-4 chọn hủy rồi nhập lại |
| U-11 Phân bổ năm bước | E05 | E05-05 (gồm sub-issue), E05-06, E05-07 | Lấy hàng, xếp xe, kiểm nhiệt trước khi xuất: chưa thiết kế |
| U-12 Xác nhận giao | E06 | E06-01 (gồm sub-issue), E06-02, E06-03, E06-05 | Chứng từ giao, app tài xế: ngoài 15 màn hình. Giao một phần: chưa hỗ trợ |
| U-13 Đảo lần giao | E06 | E06-04 (gồm sub-issue), E06-05 | Khiếu nại: ngoài 15 màn hình |
| U-14 Lập tuyến, bản đồ | E07 | E07-01, E07-02, E07-03, E07-04, E07-05 | Tối ưu tuyến tự động: khối B |
| U-15 Sổ giờ, số dư đầu kỳ | E08 | E08-02, E08-03 (gồm sub-issue), E08-06 (gồm sub-issue), E08-10, E08-12, E08-13, E08-14 | Nhập giờ thực tế: chưa có nguồn, xem E08-14 |
| U-16 Kiểm giờ lái, chèn nghỉ | E08 | E08-04, E08-05 (gồm sub-issue), E08-06 (gồm sub-issue), E08-07 (gồm sub-issue), E08-08, E08-09, E08-11, E08-13, E08-14 | Thỏa thuận 3.400/310 giờ, nghỉ chia nhỏ, hai tài xế, đi phà: chờ E08-12 |
| U-17 Công bố, phiên bản, hủy tuyến | E07, E08 | E07-06 (gồm sub-issue), E07-07, E08-09, E08-11 | Báo tuyến mới cho tài xế: cần app tài xế |
| U-18 Nạp số đo, case, cách ly | E09 | E09-01 (gồm sub-issue), E09-02, E09-03, E09-04, E09-08a, E09-09, E09-10 | Nối thẳng thiết bị đo: khối B |
| U-19 Duyệt 15 phút, điều tra, đóng case | E09 | E09-05, E09-06, E09-08b, E09-10 | – |
| U-20 Hồ sơ và chốt ngày | E09 | E09-07, E09-08a, E09-10 | Phần vệ sinh, khách ra vào, giám sát duyệt: chưa có màn nhập |
| U-21 Truy xuất xuôi, ngược | E10 | E10-01 (gồm sub-issue), E10-02, E10-03, E10-04, E10-05 | Case và thông báo thu hồi: ngoài 15 màn hình |
| U-22 Khung màn hình, tiếng Nhật | E01, E11 | E01-06, E01-07, E11-06 | – |
| `YUKI_DESIGN.md` mục 4, 8, 9, 10 (PREMISE T-01) | E11 | E11-01, E11-02, E11-03, E11-04, E11-05 (gồm sub-issue), E11-06, E11-07, E11-08, E11-09 | Hỗ trợ sau bàn giao: không thuộc phần xây dựng |
| Khối C, chuyển dữ liệu cũ | – | – | LAB-4 chưa thiết kế màn hay chương trình chuyển; chia lúc này là đoán |
| Báo cáo, nhật ký, lưu trữ, ERP, email | – | – | Ngoài 15 màn hình (PREMISE T-05, T-09) |

## 3. Hạng mục chịu ràng buộc đặc thù

Giới hạn giờ lái xe tải áp dụng từ 04/2024 nằm trong epic E08, tách khỏi phần lập tuyến E07. Mỗi giới hạn một mục vì cửa sổ thời gian và cách tính khác nhau; gộp chung thì sai một luật rất khó thấy.

| Ràng buộc | Issue | Vì sao tách riêng |
|---|---|---|
| **Giờ lái:** ràng buộc 24 giờ, quá 13 cảnh báo, quá 15 chặn | E08-05a | Cửa sổ chạy từ giờ bắt đầu ca, gồm phần ca sau lấn vào |
| **Giờ lái:** nghỉ giữa ca 9 và 11 giờ | E08-04, E08-05b | Dưới 9 giờ thì hai tuyến thành một ca, làm đổi mọi phép tính khác |
| **Giờ lái:** bình quân 2 ngày tối đa 9 giờ | E08-05c | Phải xét ba ngày liền; chặn theo từng ngày là chặn nhầm |
| **Giờ lái:** liên tục tối đa 4 giờ | E08-05d, E08-08 | Tính theo từng đoạn trong ca; bốc dỡ không phải nghỉ |
| **Giờ lái:** 88 giờ trong khối 2 tuần | E08-06a | Khối cố định theo ngày mốc khách phải cho |
| **Giờ lái:** 284 giờ/tháng, 3.300 giờ/năm | E08-06b | Cùng cộng giờ ràng buộc nên một hàm, chỉ khác ngày đầu kỳ |
| **Giờ lái:** làm thêm 960 giờ/năm | E08-06c | Theo luật lao động, đếm phần quá 8 giờ mỗi ca và 40 giờ mỗi tuần |
| **Giờ lái:** thiếu dữ liệu không được coi là đạt | E08-01, E08-03, E08-07a | Bật hệ thống giữa năm thì phải có số dư từng tài xế |
| **Giờ lái:** kiểm lại lúc công bố | E08-09 | Hai người công bố cùng lúc: từng tuyến đạt, cộng lại thì vi phạm |
| **Giờ lái:** chặng về kho phải tính vào giờ làm | E07-05 | Thuộc phần dựng tuyến, nhưng thiếu nó thì mọi giới hạn trên tính thấp |
| Hạn tiêu thụ: chặn cứng | E04-01a, E05-05a, E06-01a | An toàn thực phẩm, không ai vượt được và phải lưu bằng chứng |
| Cửa sổ giao 1/3, 1/2 | E03-03, E05-05c, E06-01c | Thỏa thuận từng hợp đồng, đổi được mà không đụng luật hạn tiêu thụ |
| Cấm ngày ngược theo khách và SKU | E05-05d, E06-01b | So với lịch sử khách đã nhận, không so với hôm nay |
| Ba dải nhiệt, duyệt báo động 15 phút | E04-01b, E05-05b, E09-02, E09-03, E09-05 | Sai nhiệt phải khóa lô trong cùng lần ghi |
| Truy xuất gạo | E04-01c, E10-01b | Luật gạo: xuất xứ và mã giao dịch |
| Truy xuất bò | E04-01d, E10-01c | Luật bò: mã cá thể đúng 10 chữ số |

## 4. Chỗ hở, mâu thuẫn của spec LAB-4

| Spec | Chỗ hở/mâu thuẫn | Xử lý |
|---|---|---|
| `YUKI_DESIGN.md` mục 4, 8, 10 | Sao lưu, giám sát, thử tải, chuyển phiên bản không thuộc đơn vị nào | đã sửa thiết kế: PREMISE T-01 |
| `YUKI_DESIGN.md` mục 7 và U-02 | Yêu cầu xác thực nhiều bước nhưng spec đăng nhập không có | đã sửa thiết kế: PREMISE T-02 |
| U-02, `traceability.md` mục 3 | Không có màn hay cách nào để cấp vai trò | đã sửa thiết kế: PREMISE T-03 |
| `YK_ROUTE_NEW_SPEC.md` mục 6.5 và `ADR-005` | Chặng về kho không tính, nên giờ ràng buộc của tài xế thấp hơn thực tế | đã sửa thiết kế: PREMISE T-04 |
| `YUKI_DESIGN.md` mục 5 và `TEMP_ALARM_HANDLE_TECH.md` | Mâu thuẫn: có gửi email khi báo động hay không | đã sửa thiết kế: PREMISE T-05 |
| `RECEIPT_EVALUATE_TECH.md` | Dọn ảnh không gắn phiếu ghi là làm riêng, không có nơi nhận | đã sửa thiết kế: PREMISE T-06 |
| `DELIVERY_CONFIRM_TECH.md` | Giờ khách nhận sớm hơn giờ nhập kho vẫn lưu được | đã sửa thiết kế: PREMISE T-07 |
| `YK_RECEIVING_NEW_SPEC.md` mục 6.5 | Số lô nhà cung cấp để trống được, trái yêu cầu gốc | đã sửa thiết kế: PREMISE T-10 |
| `YK_LOT_DETAIL_SPEC.md` mục 6.5 | Chuyển khu không ghi thiết bị, trái yêu cầu gốc | đã sửa thiết kế: PREMISE T-11 |
| `YK_RULE_SETTINGS_SPEC.md` mục 6.5 | Điều kiện giao không nằm ở hợp đồng, trái yêu cầu gốc | đã sửa thiết kế: PREMISE T-12 |
| `YK_ORDER_ALLOCATION_SPEC.md` mục 6.5 | Hủy đơn trên tuyến đã công bố thì tuyến không ai được báo | đã sửa thiết kế: PREMISE T-13 |
| `YUKI_DESIGN.md` Q2 | Thiếu bốn ngày mốc thì không tuyến nào công bố được khi chạy thật | tạo issue làm rõ: E08-12 |
| `YUKI_DESIGN.md` Q3, `ADR-005` | Ca vắt cuối tháng và ngày nghỉ luật định trong 960 giờ có hai cách hiểu | tạo issue làm rõ: E08-13 |
| `YUKI_DB.md` mục 4.24, `ADR-005` | Sổ giờ có loại việc khác (điểm danh, họp) và giờ thực tế, nhưng không màn nào nhập được | tạo issue làm rõ: E08-14 |
| `YUKI_DESIGN.md` Q4, `ADR-004` | Nhập bù lần giao cũ khi lần sau có hạn nhỏ hơn: chặn hay cảnh báo | giả định: PREMISE GĐ-13 |
| `YUKI_DESIGN.md` Q5, `ADR-007` | Các số đo xấu liền nhau tính là một hay nhiều case | giả định: PREMISE GĐ-12 |
| `YUKI_DESIGN.md` Q7 | Chưa có tệp CSV mẫu của thiết bị đo | giả định: PREMISE GĐ-11 |
| `YUKI_DESIGN.md` Q8 | Khu còn lô có được ngừng dùng không | giả định: PREMISE GĐ-14 |
| `YUKI_DESIGN.md` Q6 | Thiết bị hỏng, mất hẳn số đo thì ngày đó không chốt được | tạo issue làm rõ: E09-10 |
| `YUKI_DESIGN.md` Q12 | Hàng cách ly có phải chuyển sang khu riêng không | tạo issue làm rõ: E03-06 |
| `permission-matrix.md` mục 6 | Ba chỗ cần khách xác nhận nhưng không có trong danh sách Q1–Q12 | tạo issue làm rõ: E02-06 |
| `YK_HACCP_DAILY_SPEC.md` mục 6.5, QA-004 | Case phải xếp theo mức nghiêm trọng nhưng chưa có danh sách mức | để mở: tạm xếp theo hạn duyệt; câu hỏi nằm trong E09-10, có danh sách mới tạo issue sửa |
| `YK_HACCP_DAILY_SPEC.md` mục 6.5 | Chưa có bước giám sát duyệt cả hồ sơ ngày | để mở: cần màn nhập phần vệ sinh trước, màn đó ngoài 15 màn hình; hồ sơ luôn ghi chưa đủ |
| `traceability.md` mục 3 (F-029), `ADR-005` | Chưa trừ giờ do sự cố bất khả kháng | để mở: ghi nhận sự cố cần app tài xế; tạm tính đủ giờ nên chặt hơn quy định |
