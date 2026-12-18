---
name: tax-accounting-tt99-2025-chart
description: >-
  Kích hoạt khi: Doanh nghiệp chuẩn bị chuyển đổi hệ thống tài khoản kế toán và mẫu BCTC từ 01/01/2026 theo Thông tư 99/2025/TT-BTC (thay thế Thông tư 200/2014/TT-BTC). Hướng dẫn doanh nghiệp chuyển đổi hệ thống tài khoản, quy chế tài chính, sổ sách và mẫu biểu Báo cáo tài chính từ Thông tư 200/2014/TT-BTC sang Chế độ kế toán doanh nghiệp mới theo Thông tư 99/2025/TT-BTC (áp dụng từ 01/01/2026). Đầu ra: Bảng mapping chi tiết Hệ thống tài khoản từ TT 200/2014 sang TT 99/2025/TT-BTC.
---

# Chuyển đổi và hạch toán theo Chế độ kế toán Thông tư 99/2025/TT-BTC

> **Nhóm chuyên môn:** Thuế & Kế toán Doanh nghiệp 2026 | **Repository:** `vbc-official/tax-accounting-tt99-2025-chart`

## 1. Khi nào kích hoạt
- Doanh nghiệp chuẩn bị chuyển đổi hệ thống tài khoản kế toán và mẫu BCTC từ 01/01/2026 theo Thông tư 99/2025/TT-BTC (thay thế Thông tư 200/2014/TT-BTC).
- Cần rà soát các tài khoản mới, tài khoản sửa đổi tên/nội dung và quyền tự chủ thiết kế tài khoản, chứng từ theo Thông tư 99/2025.
- Chuyển số dư đầu kỳ (01/01/2026) từ hệ thống tài khoản cũ sang hệ thống tài khoản mới.

## 2. Căn cứ pháp lý & Chuẩn nghiệp vụ
- Thông tư 99/2025/TT-BTC của Bộ Tài chính ban hành Chế độ kế toán doanh nghiệp (thay thế Thông tư 200/2014/TT-BTC, có hiệu lực áp dụng từ năm tài chính bắt đầu từ hoặc sau ngày 01/01/2026).
- Luật Kế toán số 88/2015/QH13 và các chuẩn mực kế toán Việt Nam (VAS).
- Quy định về quyền tự chủ xây dựng Quy chế hạch toán kế toán nội bộ, hệ thống tài khoản chi tiết và mẫu chứng từ của doanh nghiệp.

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 3. Dữ liệu đầu vào cần thu thập
| Thông tin cần có | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Bảng cân đối tài khoản 31/12/2025** | Số dư cuối kỳ chi tiết đến cấp tiểu khoản của tất cả tài khoản theo TT 200/2014/TT-BTC. |
| **Phần mềm kế toán đang dùng** | Phiên bản phần mềm và khả năng hỗ trợ chuyển đổi danh mục tài khoản, mẫu BCTC theo TT 99/2025/TT-BTC. |
| **Đặc thù nghiệp vụ DN** | Các nghiệp vụ phát sinh thường xuyên: tài sản sinh học, bất động sản đầu tư, ngoại tệ, công cụ tài chính, thuế TNDN hoãn lại. |
| **Quy chế tài chính nội bộ** | Quy chế phân quyền, phê duyệt chứng từ và chính sách kế toán đang áp dụng. |

## 4. Quy trình thực hiện từng bước
### Bước 1: Đối chiếu bảng mapping Hệ thống tài khoản TT 200 vs TT 99/2025
  - Rà soát toàn bộ danh mục tài khoản bị bãi bỏ, đổi tên, gộp hoặc bổ sung mới theo Thông tư 99/2025/TT-BTC.
  - Lập bảng mapping 1-1 hoặc 1-N từ số dư cuối kỳ 31/12/2025 sang số dư đầu kỳ 01/01/2026.

### Bước 2: Cập nhật chính sách kế toán và Quy chế tài chính nội bộ
  - Soạn thảo/cập nhật Quy chế hạch toán kế toán (nêu rõ các tài khoản tự mở thêm, mẫu chứng từ tự thiết kế theo quyền tự chủ của TT 99/2025).
  - Xác định đơn vị tiền tệ kế toán và quy tắc xử lý chênh lệch tỷ giá theo quy định mới.

### Bước 3: Thực hiện chuyển đổi số dư đầu kỳ 01/01/2026
  - Khóa sổ hoàn toàn năm 2025 theo TT 200/2014/TT-BTC và xuất BCTC năm 2025.
  - Nhập số dư đầu kỳ 01/01/2026 vào hệ thống tài khoản mới TT 99/2025/TT-BTC, đảm bảo Tổng Tài sản = Tổng Nguồn vốn và khớp từng khoản mục chi tiết.

### Bước 4: Chuẩn hóa bút toán hạch toán các nghiệp vụ trọng tâm mới
  - Cập nhật các định khoản mới về ghi nhận doanh thu, giá vốn, tài sản, công cụ tài chính, dự phòng và thuế thu nhập doanh nghiệp theo hướng dẫn TT 99/2025.
  - Kiểm tra mẫu biểu BCTC mới (Báo cáo tình hình tài chính, Báo cáo kết quả hoạt động kinh doanh, Báo cáo lưu chuyển tiền tệ, Thuyết minh BCTC).

### Bước 5: Kiểm thử chạy thử (Dry-run) và đào tạo đội ngũ kế toán
  - Chạy thử kết chuyển cuối kỳ tháng 01/2026 trên phần mềm để kiểm tra công thức lên BCTC mới.
  - Ban hành cẩm nang hạch toán nội bộ áp dụng thống nhất từ 01/01/2026.

## 5. Công thức & Quy tắc kiểm soát
- Nguyên tắc chuyển tiếp: Số dư cuối kỳ 31/12/2025 (TT 200) phải được chuyển đổi chính xác sang số dư đầu kỳ 01/01/2026 (TT 99/2025) và thuyết minh rõ trên BCTC năm 2026 (cột số đầu năm).
- Tính cân đối kế toán bất biến: Tổng Tài sản = Nợ phải trả + Vốn chủ sở hữu trước và sau khi chuyển đổi.
- Doanh nghiệp được phép bổ sung/chi tiết hóa tài khoản và tự thiết kế chứng từ miễn đảm bảo nguyên tắc kế toán và trình bày BCTC trung thực.

## 6. Lỗi thường gặp & Checklist nghiệm thu
### Lỗi thực tế cần tránh
- [!] Vẫn sử dụng mẫu biểu và tên gọi BCTC cũ của TT 200/2014/TT-BTC cho kỳ kế toán năm 2026.
- [!] Chuyển đổi số dư đầu kỳ 01/01/2026 thiếu bảng giải trình mapping, dẫn đến cột 'Số đầu năm' trên BCTC 2026 không khớp với cột 'Số cuối năm' trên BCTC 2025 đã nộp.
- [!] Tự ý sửa đổi hoặc mở thêm tài khoản cấp 1 trái với quy định khung của TT 99/2025 mà không có quy chế kế toán nội bộ phê duyệt.

### Checklist đầu ra bắt buộc
- [ ] Bảng mapping chi tiết Hệ thống tài khoản từ TT 200/2014 sang TT 99/2025/TT-BTC.
- [ ] Biên bản chuyển số dư đầu kỳ 01/01/2026 cân đối 100%.
- [ ] Quy chế kế toán nội bộ cập nhật theo Thông tư 99/2025/TT-BTC.
- [ ] Bộ mẫu biểu Báo cáo tài chính năm 2026 chuẩn hóa trên phần mềm kế toán.
