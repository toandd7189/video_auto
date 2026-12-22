# Tiến độ, task và câu hỏi mở

Cập nhật: 2026-12-22.

## Đã thực hiện

- Đã viết và cập nhật hai bản thiết kế ba phương án: `designs/quy-trinh-video-tu-dong-3-phuong-an.md` và `.html` (phiên bản 1.2). Mỗi phương án có hai nhánh đầu vào, phần trích guideline/đề xuất brief/duyệt brief/viết kịch bản, sơ đồ luồng và bảng gán từng bước cho agent, công cụ/plugin, skill/SOP đề xuất. Đã bổ sung mục rà soát chọn công cụ theo từng công đoạn: InVideo ưu tiên pilot SaaS so với LTX/Creatify; n8n + Responses + LTX API là baseline API; Blender/rig cố định + ComfyUI/LTX trên GPU thuê là baseline 3D. Đây là lựa chọn nghiên cứu, chưa có pilot hoặc quyết định cuối.
- Đã sửa bảng giá FLUX.2 Pro trong tài liệu: endpoint hiện tính theo megapixel đầu ra và đầu vào theo bậc, nên chưa báo tổng chi phí still khi số ảnh tham chiếu chưa chốt. Đã bổ sung ứng viên QA cụ thể (faster-whisper, SpeechBrain, Rekognition CompareFaces) và MFA tiếng Việt cho căn thoại/viseme ở PA3; các bộ sàng lọc chưa được hiệu chuẩn trên diễn viên số.
- Đã ước tính chi phí dịch vụ cho ví dụ 30 giây theo giả định 16 cảnh chuyển động × 6 giây = 96 giây video nguồn: LTX-2.5 Fast 1080×1920 là $12,48/lượt; Pro là $16,32/lượt theo giá API đã tra lúc viết tài liệu. Đây không phải giá trọn gói/video và sẽ thay đổi theo kịch bản, số cảnh và số lần tạo lại. Giá cần kiểm tra lại trước khi mua.
- Đã nghiên cứu công cụ khép kín. **InVideo Agent Two** là ứng viên gần yêu cầu nhất theo tài liệu nhà cung cấp: quảng cáo từ brand book, sản phẩm, kịch bản, storyboard, nhân vật và duyệt. LTX Studio và Creatify cũng là ứng viên. **Chưa chạy thử, chưa chọn**, và chưa chứng minh mọi cảnh nguồn đạt 1080×1920 hay danh tính khuôn mặt/giọng ổn định qua nhiều dự án. Cần kiểm tra chính sách nhà cung cấp cho vai bé gái của video mẫu.
- Đã tạo `/memory` và `AGENTS.md` để duy trì quy tắc đầu/cuối phiên.

## Việc tiếp theo khi được yêu cầu

1. Nhận brand guideline thực tế và kiểm tra nó cùng ảnh sản phẩm, nếu người dùng muốn tạo brief hoặc sản xuất video mẫu. Hiện chưa có file guideline được chỉ định.
2. So sánh công cụ khép kín bằng **pilot có tiêu chí chấp nhận**: nhập kịch bản mẫu + ảnh + guideline; tạo và tái sử dụng nhiều diễn viên; kiểm file nguồn 1080×1920; kiểm khuôn mặt/giọng qua hai video hoặc dự án; kiểm bao bì, tiếng Việt, quyền sử dụng và chi phí thực tế. Xác minh rõ quy định đối với nhân vật bé gái hư cấu trước khi chọn nền tảng cho video mẫu.
3. Nếu người dùng muốn đánh giá InVideo như phương án SaaS chính, chạy pilot/so sánh rồi mới quyết định có thay PA1 trong hai tài liệu. Hiện InVideo chỉ được ghi là ứng viên, chưa triển khai hoặc chọn.

## Câu hỏi còn mở

- Vị trí/nội dung brand guideline cho Khói Lam; dữ kiện sản phẩm nào được xác nhận để đưa vào brief hoặc lời quảng cáo.
- Nền tảng nào thực sự đạt đồng thời chất điện ảnh, danh tính mặt/giọng xuyên video và mọi cảnh nguồn 1080×1920; cần thử nghiệm, không suy từ quảng cáo hoặc độ phân giải file xuất cuối.
- Chi phí một video thực tế sau số cảnh, model, số lượt tạo lại và công thiết kế nhân vật; chưa có benchmark.
- Hình thức lưu và quản lý quyền sử dụng diễn viên/giọng trong công cụ được chọn.
