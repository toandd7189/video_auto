# Nhật ký phiên

## 2026-12-22 — Thiết lập memory

- Người dùng yêu cầu tạo `/memory` lưu quyết định, chính sách, quy tắc, task và tiến độ; đọc memory trước mọi việc ở phiên mới; cập nhật memory và kết thúc phiên khi người dùng nói `finish`.
- Đã tạo `AGENTS.md` và bộ nhớ gồm `README.md`, `decisions.md`, `status.md`, `sessions.md`.
- Phiên tiếp tục sang ngày 2026-12-23 và kết thúc khi người dùng nói `finish`; xem mục dưới.

## 2026-12-23 — Kết thúc phiên thiết kế năm phương án

- Người dùng yêu cầu bổ sung OpenMontage và Hypit thành hai phương án riêng, có diagram, dự toán cho video 30 giây và đề xuất model/nhà cung cấp. Đây là yêu cầu bổ sung thiết kế, chưa chốt nền tảng cuối.
- Đã cập nhật `designs/quy-trinh-video-tu-dong-3-phuong-an.md` lên v1.5 và xuất lại HTML; tạo `designs/diagrams/pa4.svg`, `pa5.svg` bằng `designs/generate_diagrams.py`. Mỗi phương án mới có hai nhánh nghiệp vụ, mapping từng node, cấu hình model/provider và phép tính chi phí; vẫn giữ tên file cũ để bảo toàn đường dẫn.
- Dự toán PA4 khoảng $20,08 và PA5 khoảng $18,88 cho một lượt theo 96 giây cảnh nguồn; kịch bản tạo lại 4/16 clip lần lượt khoảng $24,88 và $23,38. Setup và nhân công tách riêng; các khoản còn thiếu và giả định được ghi trong thiết kế.
- Đã kiểm tra SVG đọc được, HTML chứa đủ năm phương án, phép cộng chi phí và `git diff --check`. Chưa cài/chạy thử OpenMontage hoặc Hypit, chưa gọi API trả phí, chưa sản xuất video và chưa xác minh 1080×1920/chất điện ảnh/danh tính bằng pilot.
- Việc còn mở: nhận brand guideline và dữ kiện sản phẩm được xác nhận nếu làm video mẫu; chọn phương án/model sau pilot có đo chi phí, chất lượng, quyền sử dụng và độ ổn định diễn viên. Phiên đã kết thúc theo lệnh `finish`.
