# Tiến độ, task và câu hỏi mở

Cập nhật: 2026-12-23.

## Cập nhật gần nhất — phiên kết thúc 2026-12-23

- Đã bổ sung PA4 OpenMontage tự cài trên Ubuntu và PA5 Hypit thành phương án thiết kế riêng trong `designs/quy-trinh-video-tu-dong-3-phuong-an.md`, tạo `pa4.svg`/`pa5.svg` và HTML. Mỗi phương án có mapping node, đề xuất model/provider, chi phí video 30 giây theo giả định 96 giây cảnh nguồn, và cổng pilot. Chưa cài/chạy thử OpenMontage hoặc Hypit, chưa gọi API trả phí.
- PA4 đề xuất OpenMontage repo + fal HappyWan 1080p; PA5 đề xuất Hypit Runtime + HypiHub Bach 1.0 Pro 1080p. Giá tham chiếu một lượt khoảng $20,08 và $18,88 tương ứng; kịch bản 4/16 cảnh cần tạo lại một lần khoảng $24,88 và $23,38. Các phép tính có giả định token/voice/music/lip sync/ASR và **chưa gồm** still mới, lưu trữ hoặc retry khác. Đây là kết quả nghiên cứu, chưa phải chi phí thực tế hoặc quyết định nền tảng.
- Người dùng xác nhận đầu ra duyệt phải là video điện ảnh theo hướng cảnh quay người thật hoặc AI mô phỏng quay thật; bỏ nhân vật CGI/3D. PA3 cũ dựa vào Blender rig đã được thay bằng tuyến GPU thuê chạy video AI hướng live-action.
- Phạm vi chi phí đã chốt: phí công cụ/API/GPU phát sinh theo video; setup một lần và nhân công báo riêng. Sản lượng/tháng và đơn giá nhân công chưa có, nên sẽ trình bày phần phân bổ và công thức riêng.

## Đã thực hiện

- Thiết kế `designs/quy-trinh-video-tu-dong-3-phuong-an.md` và `.html` đã cập nhật lên v1.5: giữ quy trình chuẩn và hai nhánh đầu vào; thêm cổng bắt buộc video điện ảnh kiểu quay thật, loại hoạt hình và nhân vật CGI/3D. PA3 Blender/rig đã được thay bằng ComfyUI + LTX‑2.5 trên GPU thuê. Đã tạo SVG riêng cho PA1–PA5; mỗi node có vai phụ trách, tool, SOP, đầu ra/cổng và bảng mapping chi tiết. Tên file hiện vẫn giữ `3-phuong-an` để không phá đường dẫn cũ, nội dung đã là năm phương án.
- Đã rà soát tài liệu nhà cung cấp mới: InVideo CLI/MCP có thể điều khiển timeline, chụp frame và xuất video; Creatify API nhận URL ảnh/logo, script override và webhook, với tham số tỉ lệ/thời lượng; LTX API có image-to-video 1080×1920 trực tiếp. Đây mới là khả năng công bố, chưa phải pilot hoặc quyết định cuối; độ phân giải từng clip, độ trung thực sản phẩm và ổn định nhân vật vẫn cần kiểm.
- Đã cập nhật FLUX.2 Pro theo giá megapixel đầu ra/ảnh tham chiếu. Đã bổ sung faster-whisper, SpeechBrain và Rekognition CompareFaces làm ứng viên QA; các bộ nhận diện chưa được hiệu chuẩn trên video dự án.
- Đã ước tính phí tool/API/GPU cho video 30 giây và tách setup/nhân công: PA1 LTX Studio $35/tháng lẻ hoặc $336 trả năm ($28/tháng hiệu dụng) chia theo volume; PA2 $13,22–$17,08 theo giả định 16×6 giây + 16 still + 500 ký tự TTS; PA3 $1,83–$9,48 ở kịch bản 1–8 GPU giờ L40S, A100 $2,83–$17,48. PA3 GPU-hours chưa benchmark; các tổng còn loại trừ LLM, nhạc, storage, reference inputs và retry ngoài giả định.
- Đã nghiên cứu công cụ khép kín. InVideo Agent Two/CLI, Creatify Ad Agent/API và LTX Studio là các ứng viên; **chưa chạy thử, chưa xếp hạng, chưa chọn**. Chưa chứng minh mọi cảnh nguồn đạt 1080×1920 hay danh tính khuôn mặt/giọng ổn định qua nhiều dự án. Cần kiểm tra chính sách nhà cung cấp cho vai bé gái của video mẫu.
- Đã tạo `/memory` và `AGENTS.md` để duy trì quy tắc đầu/cuối phiên.

## Việc tiếp theo khi được yêu cầu

1. Nhận brand guideline thực tế và kiểm tra nó cùng ảnh sản phẩm, nếu người dùng muốn tạo brief hoặc sản xuất video mẫu. Hiện chưa có file guideline được chỉ định.
2. So sánh công cụ khép kín bằng **pilot có tiêu chí chấp nhận**: nhập kịch bản mẫu + ảnh + guideline; tạo và tái sử dụng nhiều diễn viên; kiểm file nguồn 1080×1920; kiểm khuôn mặt/giọng qua hai video hoặc dự án; kiểm bao bì, tiếng Việt, quyền sử dụng và chi phí thực tế. Xác minh rõ quy định đối với nhân vật bé gái hư cấu trước khi chọn nền tảng cho video mẫu.

## Câu hỏi còn mở

- Vị trí/nội dung brand guideline cho Khói Lam; dữ kiện sản phẩm nào được xác nhận để đưa vào brief hoặc lời quảng cáo.
- Nền tảng/model nào đạt chất quay thật, danh tính mặt/giọng xuyên video và mọi cảnh nguồn 1080×1920; cần pilot trên cảnh người, sản phẩm và nhiều diễn viên.
- Phí LLM, ảnh tham chiếu đầu vào FLUX, nhạc, lưu trữ, retry, quota credit Studio/video và thời gian GPU thực tế; setup/nhân công cần đơn giá riêng.
- Hình thức lưu và quản lý quyền sử dụng diễn viên/giọng trong công cụ được chọn.
- Khả năng thực tế của PA4/PA5 trên Ubuntu: clip nguồn đúng 1080×1920, chất quay thật, lip sync và ổn định diễn viên; chi phí credit/API thực đo; cần pilot. Chưa chốt chọn PA4 hay PA5 hoặc model/provider cuối cùng.
