# Memory dự án video_auto

Đây là `/memory` của dự án, tại `E:\work\video_auto\memory`. Đọc các tệp sau theo thứ tự ở đầu mỗi phiên:

1. [decisions.md](decisions.md) — quyết định, chính sách và quy tắc đã chốt.
2. [status.md](status.md) — tiến độ, task, câu hỏi mở và giới hạn của kết quả nghiên cứu.
3. [sessions.md](sessions.md) — nhật ký phiên và thay đổi gần đây.

## Cách duy trì

- Ghi ngày và nguồn của quyết định khi có thể. Ghi điều người dùng xác nhận, không biến đề xuất của trợ lý thành yêu cầu đã chốt.
- Khi người dùng nói `finish` để kết thúc phiên, cập nhật các tệp liên quan và ghi một mục mới vào `sessions.md`, rồi kết thúc phiên.
- Đầu phiên tiếp theo, đọc lại toàn bộ memory trước khi làm việc. Nếu yêu cầu mới của người dùng thay đổi quyết định cũ, cập nhật memory theo quyết định mới.
- Không lưu khóa API, mật khẩu hoặc dữ liệu bí mật trong memory.
