# Quyết định, chính sách và quy tắc đã chốt

Cập nhật: 2026-12-23. Nguồn: các chỉ dẫn trực tiếp của người dùng trong cuộc trao đổi dự án.

## Phạm vi hệ thống

- Thiết kế quy trình tạo video quảng cáo **tổng quát**, hỗ trợ các kịch bản và sản phẩm khác nhau. Tự động đến **bản nháp để người dùng duyệt**; không tự xuất bản.
- Ưu tiên công cụ hoặc quy trình khép kín đã có nếu đáp ứng được yêu cầu, trước khi tự xây toàn bộ từ đầu. Chưa chọn nền tảng cuối cùng.
- Video đưa người dùng duyệt phải có **chất phim điện ảnh**, theo hướng cảnh quay người thật hoặc AI mô phỏng quay thật; **không dùng phong cách hoạt hình và không dùng nhân vật CGI/3D**. Nguồn xác nhận: người dùng, 2026-12-22.
- **Mọi cảnh nguồn** đưa vào timeline, cũng như bản nháp, phải là **1080×1920 dọc**. Không dùng cảnh nguồn 720p rồi upscale để tính là đạt yêu cầu.
- Mỗi phương án triển khai quy trình video phải có sơ đồ luồng riêng và bảng gán từng node cho agent/subagent hoặc người phụ trách, tool/plugin/API, skill/SOP, đầu vào/đầu ra và cổng dừng.
- Bổ sung **OpenMontage và Hypit thành hai phương án triển khai riêng**, mỗi phương án có diagram, dự toán phí video 30 giây và đề xuất model/nhà cung cấp dịch vụ cần thiết. Đây là yêu cầu thiết kế, **chưa phải quyết định chọn hai nền tảng hay cho phép chạy API trả phí**. Nguồn xác nhận: người dùng, 2026-12-23.
- Có thể dùng dịch vụ cloud/API hoặc thuê GPU. **Bỏ phương án mua/lắp GPU** vào máy hiện tại.
- **Quy tắc bắt buộc khi làm việc và trao đổi:** với mọi vấn đề chưa rõ, thiếu thông tin hoặc chưa chắc chắn, phải hỏi người dùng trước khi tiếp tục phần phụ thuộc vào thông tin đó. Không tự suy luận thành sự thật, kết luận hay quyết định thay người dùng. Nguồn xác nhận: người dùng nhắc lại trực tiếp ngày 2026-12-22.

## Thư viện diễn viên

- Hệ thống có thể tạo nhiều diễn viên số do dự án sở hữu và mở rộng thư viện theo thời gian. **Mỗi diễn viên**, bất kể vai hay độ tuổi, phải giữ **cùng danh tính khuôn mặt và cùng giọng** trong mọi video tái sử dụng diễn viên đó.
- Bé gái trong video thử chỉ là một diễn viên trong thư viện, không phải ngoại lệ đại diện cho toàn hệ thống. Các giới hạn của nhà cung cấp về nhân vật trẻ em chỉ đánh giá riêng cho video thử có vai đó.
- Hiện chưa có ảnh diễn viên hoặc mẫu giọng. Người dùng ưu tiên người thật hoặc avatar có quyền sử dụng; sau đó chốt hướng **tự tạo diễn viên/diễn viên số của mình**. Có thể dùng diễn viên lồng tiếng trưởng thành cho vai bé gái của video mẫu.

## Hai nhánh đầu vào

- **Đã có kịch bản:** coi bước brief đã hoàn thành. Bắt đầu từ QA kịch bản với ảnh sản phẩm và brand guideline, rồi storyboard, dựng và tạo bản nháp dọc 1080×1920. Không có bước duyệt brief hoặc duyệt kênh trung gian. Chỉ hỏi lại nếu có mâu thuẫn hoặc thiếu thông tin bắt buộc. Nguồn xác nhận: người dùng, 2026-12-22.
- **Chỉ có ảnh sản phẩm và brand guideline:** hệ thống **đề xuất brief cho người dùng duyệt**, gồm đề xuất thời lượng và kênh phát hành; sau đó **tự viết kịch bản** dựa trên brief được duyệt rồi dựng bản nháp. Không tự coi suy luận từ ảnh là sự thật đã được xác nhận. Nguồn xác nhận cách duyệt brief và đề xuất thông số: người dùng, 2026-12-22.
- Quy tắc **giữ nguyên bé gái và lời thoại** chỉ áp dụng cho video mẫu Khói Lam hiện có, không mặc định cho các video khác.

## Hạ tầng và dữ liệu mẫu

- Máy điều phối Linux: Ubuntu 24.04.5 LTS; AMD Ryzen 9 9900X, 12 nhân/24 luồng; khoảng 30 GiB RAM; SSD 914 GiB, từng báo 850 GiB trống; GPU tích hợp AMD, không có card rời. Cấu hình là dữ liệu tại thời điểm người dùng cung cấp, không phải trạng thái đo trực tiếp hiện tại.
- Chưa chốt ngân sách. Cần so sánh các mức đầu tư và ước tính chi phí theo **một video**, nêu rõ các giả định.
- Khi báo phí một video, tách phí công cụ/API/GPU phát sinh theo video khỏi setup một lần và nhân công. Chưa có sản lượng/tháng, đơn giá setup hoặc đơn giá nhân sự; trình bày công thức/phân bổ, không tự gán số. Nguồn xác nhận: người dùng, 2026-12-22.
- Kịch bản mẫu: `products/khoi-lam-nhang-cung-dinh/script/kich-ban-quang-cao-tet-30s.md`; 30 giây, 19 cảnh, ba vai bà/mẹ/bé gái. Ảnh sản phẩm ở `products/khoi-lam-nhang-cung-dinh/assets/` (7 PNG). Kịch bản mẫu có các quy tắc sản xuất riêng; đọc file gốc khi làm video mẫu.

## Quy tắc phiên làm việc

- Luôn giao tiếp với người dùng bằng tiếng Việt. Nguồn: chỉ dẫn trực tiếp ngày 2026-12-22.
- Đầu mỗi phiên mới, đọc toàn bộ `/memory` của repo trước khi thực hiện yêu cầu.
- Khi người dùng nói `finish` để kết thúc phiên, cập nhật memory về quyết định, quy tắc, task và tiến độ rồi kết thúc phiên.
