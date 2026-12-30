# PREMISE — thay đổi so với LAB-4

Bản gốc là bộ spec LAB-4 nộp ngày 30/12/2026. Mọi điều không nhắc ở đây giữ nguyên, kể cả tám giả định GĐ-01 đến GĐ-08. Yuki là khách hàng hư cấu, chưa có câu trả lời nào từ khách.

Mã `E08-05` là mã issue trong [data/backlog.json](./data/backlog.json), cũng là phần đầu tiêu đề issue trên Project.

## 1. Spec thêm, bỏ, sửa so với LAB-4

| Mã | Spec (mã/file) | Thêm/Bỏ/Sửa | Trước → sau | Vì sao (nguồn cụ thể) | Issue bị ảnh hưởng |
|---|---|---|---|---|---|
| T-01 | `YUKI_DESIGN.md` mục 4, 8, 9, 10 | Thêm | Có yêu cầu nhưng không thuộc đơn vị U-xx nào → thành epic Kiểm thử hệ thống và phát hành | `traceability.md` chỉ chia U-01 đến U-22; sao lưu, thử tải, chuyển phiên bản không nằm trong đó | E11 ([#140](https://github.com/datnt-0233/datnt_aidd_lab5/issues/140)) và các issue con |
| T-02 | `YUKI_DESIGN.md` mục 7, U-02 | Thêm | Vai trò đặc quyền phải xác thực nhiều bước nhưng spec màn và API không nhắc → kiểm lúc tạo phiên | `YUKI_DESIGN.md` mục 7 nêu yêu cầu; `common-spec.md` mục 9 không có | E02-02 ([#25](https://github.com/datnt-0233/datnt_aidd_lab5/issues/25)) |
| T-03 | U-02, `traceability.md` mục 3 | Thêm | Không có cách cấp vai trò → script cấp và thu hồi, có nhật ký | Màn quản lý người dùng ngoài 15 màn hình, mà không ai có vai trò thì không đăng nhập được (M_23) | E11-07 ([#150](https://github.com/datnt-0233/datnt_aidd_lab5/issues/150)) |
| T-04 | `YK_ROUTE_NEW_SPEC.md` mục 6.5 | Sửa | Tổng giờ không gồm chặng về kho → tự thêm chặng về, muốn bỏ phải nhập lý do | Thiếu chặng về thì giờ ràng buộc của tài xế bị tính thấp, tuyến vượt giới hạn vẫn hiện đạt | E07-05 ([#93](https://github.com/datnt-0233/datnt_aidd_lab5/issues/93)), E08-07a ([#116](https://github.com/datnt-0233/datnt_aidd_lab5/issues/116)) |
| T-05 | `YUKI_DESIGN.md` mục 5 (EV5) và `TEMP_ALARM_HANDLE_TECH.md` | Sửa | Một nơi nói gửi email khi có báo động, một nơi nói không gửi → backlog này chỉ báo trong ứng dụng, email để giai đoạn sau | Hai file mâu thuẫn; `traceability.md` mục 3 xếp gửi email (F-046) vào phần chưa thiết kế | E02-05 ([#30](https://github.com/datnt-0233/datnt_aidd_lab5/issues/30)), E09-05 ([#132](https://github.com/datnt-0233/datnt_aidd_lab5/issues/132)) |
| T-06 | `RECEIPT_EVALUATE_TECH.md` mục xử lý lỗi | Thêm | Dọn tệp không gắn phiếu được ghi là "làm riêng" mà không ai nhận → tác vụ hằng ngày | Ảnh tải lên trước khi lưu phiếu nên có thể bị bỏ lại | E01-05 ([#19](https://github.com/datnt-0233/datnt_aidd_lab5/issues/19)) |
| T-07 | `DELIVERY_CONFIRM_TECH.md` phần giới hạn | Sửa | Giờ khách nhận sớm hơn giờ nhập kho vẫn lưu được → trả lỗi 422 | Chuyện không thể xảy ra, và làm sai thứ tự dùng cho luật ngày ngược | E06-01a ([#79](https://github.com/datnt-0233/datnt_aidd_lab5/issues/79)) |
| T-08 | `prototype-gap.md` mục 3 | Thêm | Lỗi nhỏ của prototype chỉ nêu tên → có tiêu chí nghiệm thu | LAB-4 ghi là đưa thẳng vào danh sách việc của LAB-5 | E01-08 ([#22](https://github.com/datnt-0233/datnt_aidd_lab5/issues/22)), E04-06 ([#56](https://github.com/datnt-0233/datnt_aidd_lab5/issues/56)), E06-03 ([#83](https://github.com/datnt-0233/datnt_aidd_lab5/issues/83)) |
| T-09 | `YUKI_DESIGN.md` mục 5 (EV4) | Bỏ | Giao diện nối ERP có trong thiết kế tổng thể → không nằm trong backlog này | Bảng nạp và màn theo dõi chưa thiết kế; chia task lúc này là đoán | Không có |
| T-10 | `YK_RECEIVING_NEW_SPEC.md` mục 6.5 | Sửa | Số lô nhà cung cấp để trống được → bắt buộc | RFP yêu cầu trường này ở FR-REC-02; LAB-4 tự ghi là lệch RFP | E04-02 ([#50](https://github.com/datnt-0233/datnt_aidd_lab5/issues/50)), E04-08 ([#62](https://github.com/datnt-0233/datnt_aidd_lab5/issues/62)) |
| T-11 | `YK_LOT_DETAIL_SPEC.md` mục 6.5 | Sửa | Chuyển khu không ghi thiết bị → bắt nhập mã thiết bị | RFP yêu cầu ở FR-INV-03; LAB-4 tự ghi là lệch RFP | E04-07b ([#59](https://github.com/datnt-0233/datnt_aidd_lab5/issues/59)), E04-07d ([#61](https://github.com/datnt-0233/datnt_aidd_lab5/issues/61)) |
| T-12 | `YK_RULE_SETTINGS_SPEC.md` mục 6.5, `YK_ORDER_NEW_SPEC.md` | Sửa | Điều kiện giao chọn tay cho cả đơn → lưu ở hợp đồng khách–SKU, từng dòng đơn lấy theo | RFP đặt theo hợp đồng (BR-POD-01) và theo dòng đơn (FR-OUT-01); LAB-4 tự ghi là lệch RFP | E03-03a ([#36](https://github.com/datnt-0233/datnt_aidd_lab5/issues/36)), E05-01 ([#64](https://github.com/datnt-0233/datnt_aidd_lab5/issues/64)) |
| T-13 | `YK_ORDER_ALLOCATION_SPEC.md` mục 6.5 | Sửa | Hủy đơn đang nằm trên tuyến đã công bố thì Sales tự báo Điều phối → trang chủ Điều phối hiện tuyến đó | Báo miệng thì dễ sót, xe chạy tới điểm không còn đơn | E05-04 ([#67](https://github.com/datnt-0233/datnt_aidd_lab5/issues/67)) |

## 2. Giả định bổ sung

Các giả định này chỉ lấp chỗ RFP và LAB-4 để ngỏ. Khách trả lời khác thì sửa ở đây trước, rồi sửa issue.

| Mã | Giả định | Chỗ spec/RFP để ngỏ | Ảnh hưởng tới issue/estimate |
|---|---|---|---|
| GĐ-09 | Dữ liệu thử dùng năm bắt đầu 01/04, tháng từ ngày 1, tuần từ thứ Hai, mốc khối 2 tuần 04/01/2027. **Không dùng cho hệ thống thật** | Q2: bốn ngày mốc tính giờ lái | E08-01 ([#99](https://github.com/datnt-0233/datnt_aidd_lab5/issues/99)), E08-06a ([#112](https://github.com/datnt-0233/datnt_aidd_lab5/issues/112)) đến c, E08-11 ([#121](https://github.com/datnt-0233/datnt_aidd_lab5/issues/121)). Đổi ngày chỉ là đổi cấu hình |
| GĐ-10 | Ca vắt cuối tháng tính theo ngày bắt đầu ca; 960 giờ tính gộp cả ngày nghỉ luật định | Q3 | E08-06b ([#113](https://github.com/datnt-0233/datnt_aidd_lab5/issues/113)), E08-06c ([#114](https://github.com/datnt-0233/datnt_aidd_lab5/issues/114)). Nếu phải tách ngày nghỉ thì thêm lịch nghỉ và sửa sổ giờ |
| GĐ-11 | Tệp thiết bị đo có tối thiểu ba cột: mã thiết bị, giờ đo kèm múi giờ, nhiệt độ | Q7: chưa có tệp mẫu | E09-01a ([#127](https://github.com/datnt-0233/datnt_aidd_lab5/issues/127)). Mỗi định dạng khác thêm một bản đồ cột |
| GĐ-12 | Số đo ngoài ngưỡng liền nhau của một khu là một case | Q5 | E09-02 ([#129](https://github.com/datnt-0233/datnt_aidd_lab5/issues/129)). Nếu mỗi số đo một case thì phải làm lại cả màn case |
| GĐ-13 | Nhập bù mà lần giao sau đó có hạn nhỏ hơn: cảnh báo và bắt lý do | Q4 | E06-01b ([#80](https://github.com/datnt-0233/datnt_aidd_lab5/issues/80)) |
| GĐ-14 | Khu còn lô vẫn ngừng dùng được | Q8 | E03-04a ([#39](https://github.com/datnt-0233/datnt_aidd_lab5/issues/39)) |
| GĐ-15 | Đội làm tiếp từ code và bộ test luật của LAB-2, không viết lại từ đầu | `ADR-001` nói dùng lại được, chưa ai đo | Toàn bộ estimate |
| GĐ-16 | Đăng nhập công ty và bản đồ thử với dịch vụ giả lập; khách cấp tài khoản thử sau | Chưa rõ nhà cung cấp cả hai | E02-01 ([#24](https://github.com/datnt-0233/datnt_aidd_lab5/issues/24)), E07-03 ([#91](https://github.com/datnt-0233/datnt_aidd_lab5/issues/91)). Giờ nối với dịch vụ thật chưa tính |
| GĐ-17 | Đội làm có AI hỗ trợ. Giờ tính bằng SWP × 1,33 | Chưa có số đo tốc độ thật của đội | Toàn bộ giờ ước lượng. Sai giả định này thì sửa một hệ số, SWP giữ nguyên |

## 3. Hướng đã chốt

| Vấn đề | Các phương án ở LAB-4 | Phương án chốt | Vì sao |
|---|---|---|---|
| Phạm vi | Gói cơ bản (khối A, kèm khối C); thêm phần tùy chọn (khối B) | Khối A, chỉ 15 màn hình đã thiết kế | Khối B là tùy chọn khách chưa chọn; khối C chưa có thiết kế |
| Lập tuyến | Điều phối tự xếp, hệ thống kiểm; tối ưu tự động | Tự xếp, hệ thống kiểm và chặn | Tối ưu tự động thuộc khối B. Kiểm giờ lái cần cho cả hai cách |
| Lấy số đo nhiệt | Nạp tệp CSV và ghi tay; nối thẳng thiết bị | CSV và ghi tay | Nối thẳng thuộc khối B, chưa biết loại thiết bị |
| Tài xế thiếu số dư giờ (GĐ-02) | Không cho công bố; cho công bố kèm cảnh báo | Không cho công bố | Không báo đạt khi chưa đủ dữ liệu |
| Quá cửa sổ giao lúc xác nhận (GĐ-05) | Cảnh báo và bắt lý do; chặn cứng | Cảnh báo và bắt lý do | Cửa sổ 1/3, 1/2 là thỏa thuận, không phải luật |
| Lô từng để sai dải nhiệt (GĐ-08) | Dùng lại ngay; chờ QA xem | Chờ QA xem | Hàng có thể đã hỏng dù nhãn còn hạn |
| Thêm, sửa khu kho | Lưu là dùng ngay; cần người thứ hai duyệt | Cần người thứ hai duyệt | Khu sai dải nhiệt làm sai cả phần tự cách ly |
