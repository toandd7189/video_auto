# Thiết kế quy trình tự động hóa video quảng cáo — ba phương án

**Phiên bản:** 1.0 · **Ngày đối chiếu nguồn và giá:** 22/12/2026 · **Trạng thái:** thiết kế để thẩm định, chưa triển khai

## 1. Mục tiêu, dữ liệu đã biết và giới hạn

Hệ thống nhận kịch bản bất kỳ, ảnh sản phẩm và thư viện diễn viên số; tạo **bản nháp để người phụ trách duyệt**, không tự xuất bản. Mọi **cảnh nguồn đưa vào timeline và file nháp** phải là **1080×1920, 9:16**. Cảnh 720p rồi upscale không đạt yêu cầu này. Nhân vật tái xuất hiện trong nhiều video phải giữ cùng danh tính khuôn mặt và giọng. Mỹ thuật hướng tới người giống thật và chất phim điện ảnh.

Máy điều phối hiện có: Ubuntu 24.04.5, AMD Ryzen 9 9900X (12 nhân/24 luồng), khoảng 32GB RAM, 850GB SSD còn trống, GPU tích hợp AMD. **Không tính phương án mua hoặc lắp GPU.** Máy này phù hợp điều phối, lưu tài sản, FFmpeg và kiểm tra; các tác vụ tạo hình nặng dùng SaaS/API hoặc GPU thuê.

Ví dụ kiểm tra thiết kế: [kịch bản 30 giây, 19 cảnh](../products/khoi-lam-nhang-cung-dinh/script/kich-ban-quang-cao-tet-30s.md) và [7 PNG sản phẩm](../products/khoi-lam-nhang-cung-dinh/assets/). Ba vai là bà, mẹ, bé gái 8–10 tuổi; **giữ nguyên bé và lời thoại**. Một diễn viên lồng tiếng trưởng thành có thể diễn giọng bé. Các ảnh sản phẩm hiện đều **1254×1254**. Chúng là tài sản để ghép vào cảnh 1080×1920, không phải cảnh nguồn 9:16. Không được yêu cầu model vẽ lại logo, chữ hoặc bao bì; nếu cần phóng hộp quá kích thước hữu dụng của PNG thì phải xin ảnh sản phẩm lớn hơn.

**Ranh giới kỹ thuật:** model tạo sinh dùng ảnh tham chiếu/LoRA có thể đổi chi tiết mặt hoặc giọng giữa các lần tạo. Chỉ cùng một mesh/rig 3D cố định và cùng bản thu/diễn viên giọng cố định mới khóa được *tài sản danh tính* theo cấu trúc. Chất lượng diễn xuất, ánh sáng và lip sync vẫn phải kiểm. Phương án 1–2 là ứng viên cần thử nghiệm danh tính; phương án 3 có đường khóa mặt rõ nhất.

### Những điều chưa được quyết định

- Số video mỗi tháng và mức ngân sách nhân sự; vì vậy chi phí dựng diễn viên, diễn viên lồng tiếng, họa sĩ, nhạc và kiểm duyệt được để thành biến riêng, không tự điền số.
- Danh tính, tạo hình, trang phục chuẩn của ba diễn viên số và giọng trưởng thành cần được duyệt trước khi trở thành tài sản dùng lại.
- Chính sách nhà cung cấp đối với nhân vật bé gái hư cấu, giống người thật phải được thử trên một cảnh hợp lệ trước khi ràng buộc cả quy trình vào nhà cung cấp đó.
- Chưa có bằng chứng công khai đủ để khẳng định LTX Studio có API điều khiển toàn bộ project hoặc xuất mọi clip 1080×1920 trên gói cụ thể. Phương án 1 có cổng kiểm chứng riêng.

## 2. Tiêu chí chấp nhận áp dụng cho cả ba

1. Từng clip nguồn/video render đưa vào timeline có width=1080, height=1920; khung hình đúng 9:16, FPS được thống nhất trước dự án (đề xuất **24 FPS** cho thử nghiệm, có thể đổi theo yêu cầu phát hành).
2. Lời thoại gốc và chữ trên bao bì không bị AI sửa. Với cảnh mẫu, cảnh 16 chỉ dài **1,1 giây** nhưng có cả câu chúc; phải thu thử và trình người duyệt thay đổi nhịp cảnh, không tự cắt chữ.
3. Mọi cảnh thấy mặt đối chiếu với bộ ảnh chuẩn của đúng diễn viên; cùng giọng vai qua video. Không dùng mặt hoặc mẫu giọng của người thật không có quyền sử dụng.
4. Ảnh hộp thật được ghép sau bước tạo cảnh; mặt hộp phải đọc được trong cảnh 5, 18, 19; hộp chỉ ở bàn phụ, không đặt lên bàn thờ.
5. Cảnh châm hương chỉ có người lớn cầm lửa; bé ở ngoài tầm lửa. Không thêm tuyên bố sản phẩm chưa được xác thực.
6. Bản nháp gồm MP4, manifest phiên bản tài sản, báo cáo chi phí, báo cáo QA và danh sách điểm cần người duyệt. Chỉ chuyển trạng thái sang “đã duyệt” sau thao tác của người phụ trách.

Lệnh kiểm tra cuối mỗi cảnh: 

~~~bash
ffprobe -v error -select_streams v:0 \
  -show_entries stream=width,height,r_frame_rate \
  -of default=noprint_wrappers=1 shot_001.mp4
~~~

## 3. Kiến trúc dữ liệu và phân công agent/subagent chung

Đây là **các vai trò trong quy trình đề xuất**, không phải các agent đang được chạy trong dự án này.

| Giai đoạn | Agent/subagent | Đầu vào → đầu ra | Cổng dừng |
|---|---|---|---|
| Nhận việc | Producer/Orchestrator | Kịch bản, thư mục sản phẩm, yêu cầu phát hành → job_id, giới hạn chi phí, hàng đợi | Thiếu quyền dùng tài sản |
| Phân tích | Script & Timing | Văn bản → scene manifest: vai, thoại, đạo cụ, thời gian, loại cảnh | Thoại không vừa slot, cảnh mơ hồ |
| Kiểm tài sản | Brand/Product | PNG, logo, màu, phát biểu sản phẩm → registry và vùng cần ghép chính xác | Thiếu ảnh đủ nét/thiếu xác nhận claim |
| Diễn viên | Cast & Continuity | Character bible, reference/rig, wardrobe → character_id và version | Mặt/giọng chưa duyệt |
| Âm thanh | Voice & Sound | Bản thu trưởng thành, nhạc có quyền → WAV theo vai, timecode, nhạc | Giọng khác vai, quyền dùng không rõ |
| Hình ảnh | Shot Planner/Generator | Manifest + tài sản khóa → plate, clip 1080×1920 | Sai kích thước, sai người/đạo cụ |
| Dựng | Editor | Clip, WAV, sản phẩm thật → draft MP4 1080×1920 | Thiếu clip, sai đồng bộ |
| Kiểm duyệt máy | QA & Cost | Draft + manifest → qa.json, chi phí thực tế, lỗi theo cảnh | Lỗi nghiêm trọng hoặc vượt ngân sách |
| Kiểm duyệt người | Human approver | Draft + báo cáo → duyệt / yêu cầu sửa theo cảnh | Không tự xuất bản |

Đề xuất cấu trúc dữ liệu dùng chung:

~~~text
catalog/
  characters/<character_id>/<version>/  # ảnh chuẩn, mesh/rig nếu có, trang phục, quyền dùng
  voices/<voice_id>/                     # bản thu mẫu, điều khoản sử dụng, người biểu diễn
  products/<product_id>/                 # PNG gốc + checksum + mô tả chữ được phép
jobs/<job_id>/
  source-script.md
  manifest.json                          # kịch bản đã tách, model, seed, bản tài sản, chi phí
  audio/
  plates/
  shots/shot_001.mp4
  qa.json
  draft-1080x1920.mp4
~~~

Mỗi scene manifest cần ít nhất: scene_id, thời gian, lời thoại nguyên văn, speaker_id, character_ids, product_asset_ids, frame_type, camera, required_resolution, tool_route, reference_version, attempt, chi phí và trạng thái QA. Producer không cho job tạo video chạy nếu scene chưa qua kiểm tra thời gian hoặc thiếu tài sản danh tính bắt buộc. Retry dùng cùng manifest và khóa tài sản, có giới hạn lượt để tránh tăng chi phí vô hạn.

**Quy trình âm thanh trước:** thu/nhập bản thoại, đo độ dài, dựng animatic thô, rồi khóa các mốc lời. Với kịch bản bất kỳ, nếu một hành động hoặc câu thoại không vừa thời gian, agent tạo phiếu điều chỉnh nhịp để người phụ trách duyệt. Không tự viết lại thoại.

**Quy trình danh tính:** tạo ba cá thể số gốc, duyệt ảnh trước/nghiêng/ba phần tư, vóc dáng, tóc, phục trang và giọng theo role_id; lưu checksum, version và quyền sử dụng. Thay áo hoặc ánh sáng là biến thể của cùng character_id, không tạo lại mặt. Phương án 3 lưu cả mesh/rig; phương án 1–2 chỉ có tham chiếu ảnh nên phải dùng QA và có thể không đạt ngưỡng danh tính nghiêm ngặt.

**Cách tính đủ chi phí:** video đầu tiên = tạo cast + tạo bối cảnh + quyền/thu giọng + nhạc + tạo/render cảnh + dựng/QA + phí nền tảng. Video sau chỉ được bỏ hoặc phân bổ phần tài sản thực sự tái sử dụng; kịch bản mới vẫn có thể phát sinh bối cảnh, hành động và lời thoại mới. Không lấy phí model vài USD làm “giá sản xuất một video”.

## 4. Bảng so sánh nhanh

| Tiêu chí | PA1 — LTX Studio/Flows | PA2 — n8n + API 1080 | PA3 — GPU thuê + Blender/ComfyUI |
|---|---|---|---|
| Bản chất | Bộ dựng SaaS có sẵn, thao tác qua UI | Tự động hóa API trên máy Ubuntu hiện có | Tự điều phối, tự chạy model và 3D trên GPU thuê |
| Độ tự động tới bản nháp | Trong UI; khởi tạo/xuất còn cần người, API Studio chưa xác minh | Tự động không giám sát sau khi khóa tài sản và cấu hình | Tự động không giám sát sau khi dựng tài sản 3D và workflow |
| 1080×1920 ở từng cảnh | **Phải xác minh bằng clip thử**; không suy từ khả năng API | API LTX‑2.5 hỗ trợ trực tiếp | Blender render trực tiếp; LTX‑2.5 self-host phải benchmark |
| Giữ mặt tuyệt đối theo tài sản | Không bảo đảm bằng Elements | Không bảo đảm bằng ảnh/LoRA; QA có thể loại lỗi | Cùng mesh/rig cho cảnh có mặt |
| Chi phí dễ dự báo | Thấp: credit Studio theo thao tác | Cao: API theo giây, ảnh theo MP | Theo giờ GPU + lưu trữ; thời gian render cần benchmark |
| Công kỹ thuật ban đầu | Thấp | Trung bình | Cao |
| Nút thắt chính | Không có API Studio công khai đã xác minh; kiểm clip 1080 | Mặt và hành động AI có thể trôi | Chi phí tạo ba nhân vật 3D giống thật, animation và vận hành GPU |
| Khi phù hợp | Thử storyboard và tiền kỳ nhanh | Tạo bản nháp nhiều video với chi phí API minh bạch | Danh tính khuôn mặt là điều kiện cứng |

Không có quy trình cộng đồng nào được xác minh là đáp ứng đồng thời **kịch bản bất kỳ + phim điện ảnh + bé giống thật + danh tính tuyệt đối + mọi cảnh 1080×1920 + tự động không giám sát**. Phương án 1 dùng bộ dựng khép kín nổi bật; phương án 2 tái dùng [template n8n có sẵn](https://n8n.io/workflows/3121-ai-powered-short-form-video-generator-with-openai-flux-kling-and-elevenlabs/) và thay các node chưa phù hợp; phương án 3 tái dùng [ComfyUI](https://github.com/Comfy-Org/ComfyUI), [Blender](https://www.blender.org/) và workflow model đã công bố thay vì tạo engine mới.

## 5. PA1 — LTX Studio + Flows: bộ dựng có sẵn, có cổng xác minh

### Công cụ, dịch vụ, tài khoản

- [LTX Studio](https://ltx.io/studio/pricing) gói Standard trở lên để dùng thương mại, Storyboard, Elements và Flows. Standard niêm yết **$35/tháng, 28.000 credits/tháng** tại ngày kiểm tra. Tài khoản Studio **khác** tài khoản [LTX API](https://help.ltx.io/hc/en-us/articles/32477894635410-What-is-the-LTX-API-and-how-do-I-get-started); mua Studio không kèm credit API.
- [Elements](https://help.ltx.io/hc/en-us/articles/33578393195922-Introduction-to-Elements) cho ba nhân vật, bối cảnh, màu và đạo cụ. Tài liệu gợi ý 3–5 ảnh nhiều góc cho mỗi nhân vật; Elements nằm trong từng project, trừ Brand Kit Enterprise.
- FFmpeg/ffprobe trên Ubuntu để kiểm kích thước, ghép PNG sản phẩm, kiểm âm thanh và tạo báo cáo kỹ thuật. Có thể dùng editor trong Studio cho dựng nháp, nhưng vẫn cần kiểm file tải xuống.
- Ổ catalog trên máy Ubuntu để lưu ảnh chuẩn và giọng WAV, không phụ thuộc bản sao trong từng project Studio.

### Setup một lần

1. Mở tài khoản Studio có quyền dùng thương mại, kiểm điều khoản nội dung cho nhân vật bé gái hư cấu giống người thật bằng một cảnh thử hợp lệ.
2. Tạo character bible cho bà, mẹ, bé: cá thể số gốc, ít nhất 3–5 ảnh nhiều góc, trang phục chuẩn, giọng vai và mã version. Duyệt tài sản trước khi tạo bất kỳ video nào.
3. Tạo project mẫu 9:16, thêm Character/Location/Style Elements và một Flow chuẩn: script → storyboard → still có Elements → image-to-video → timeline. **Elements không được tag trực tiếp vào text-to-video**; phải đi qua still rồi image-to-video. [Tài liệu Elements](https://help.ltx.io/hc/en-us/articles/33578393195922-Introduction-to-Elements).
4. Chạy một cảnh thử có mặt bé và một cảnh packshot; tải clip nguồn, chạy ffprobe xác nhận 1080×1920 và kiểm chính sách nội dung/giọng. Nếu không đạt, PA1 không vượt cổng triển khai.
5. Định nghĩa cách tải clip gốc và export project; ghi lượng credit thực tế từ tài khoản Studio. Chưa có cơ sở để quy đổi credits công khai thành giá cho 19 cảnh.

### Chạy mỗi video

1. Script agent đưa kịch bản vào Storyboard, phân vai, đánh dấu cảnh sản phẩm, kiểm thời lượng lời nói.
2. Cast agent nhập lại đúng bộ Elements/version nếu mở project mới; không để Studio tự tạo cá thể mới cho vai cũ.
3. Audio agent đưa WAV diễn viên đã duyệt vào timeline; có thể dùng giọng gắn với Element để phác thảo nhưng phải nghe đối chiếu.
4. Flow sinh still từng cảnh ở bố cục 9:16; duyệt still có mặt, tay và đạo cụ; chạy image-to-video với cấu hình 1080×1920 đã được thử thành công. Không nhận clip 720p.
5. Product agent ghép PNG thật trên bàn phụ/end card; cảnh có hộp không được lấy bao bì do AI tự vẽ làm bản cuối.
6. Editor cắt theo mốc âm thanh, xuất nháp; QA agent kiểm video tổng, từng clip nguồn và mặt/giọng; gửi link/tệp để người duyệt ghi nhận sửa theo cảnh.

### Chi phí và điều kiện loại

**Tối thiểu tiền nền tảng:** $35 cho tháng có sản xuất, cộng credit vượt gói nếu cần, phí diễn viên/giọng/nhạc, công sửa. **Chưa thể báo tổng một video** từ bảng giá Studio vì credit phụ thuộc model, độ dài, số lượt và thao tác trong UI; phải đo bằng pilot 2 cảnh rồi ngoại suy có ghi sai số. Không dùng giá LTX API để giả làm giá Studio. PA1 bị loại nếu không xuất được từng clip 1080×1920, nhà cung cấp không chấp nhận nhân vật bé, hoặc quy trình thực tế cần chạy hoàn toàn không giám sát.

## 6. PA2 — n8n + LTX API + FLUX.2 + FFmpeg trên Ubuntu hiện có

### Công cụ, API, repo

| Thành phần | Nhiệm vụ | Nguồn |
|---|---|---|
| n8n self-host + PostgreSQL | Orchestrator, queue, retry, phê duyệt bản nháp | [Repo n8n](https://github.com/n8n-io/n8n), [giấy phép Community](https://support.n8n.io/article/can-i-use-your-license-for-my-use-case) |
| Workflow mẫu n8n #3121 | Khung có sẵn cho ảnh → video → giọng → dựng; cần sửa để nhận kịch bản bất kỳ, 19 cảnh và 1080 | [Template cộng đồng](https://n8n.io/workflows/3121-ai-powered-short-form-video-generator-with-openai-flux-kling-and-elevenlabs/) |
| OpenAI Responses API, hoặc LLM khác có JSON Schema | Script agent chuyển kịch bản tự do thành scene manifest có cấu trúc; kiểm lại bằng mã và người duyệt | [Responses/Structured Outputs](https://platform.openai.com/docs/guides/structured-outputs) |
| LTX API v2 | Tạo image-to-video/text-to-video 1080×1920 | [API I2V](https://docs.ltx.io/api-documentation/api-reference/async-video-generation/submit-image-to-video/), [Async jobs](https://docs.ltx.io/async-jobs/) |
| fal FLUX.2 Pro | Tạo still 1080×1920 từ bộ tham chiếu, không vẽ lại bao bì | [FLUX.2](https://fal.ai/flux-2) |
| FFmpeg/ffprobe | Ghép, âm lượng, packshot, kiểm độ phân giải | [FFmpeg](https://ffmpeg.org/) |
| Shotstack, tùy chọn | Render timeline qua API nếu không muốn tự quản lý FFmpeg | [Giá và giới hạn 1080p](https://shotstack.io/pricing/) |
| Bản thu diễn viên trưởng thành | Giọng bà, bé, VO theo quyết định casting; lưu WAV và quyền dùng | Không có giá cố định trước khi tuyển diễn viên |
| ElevenLabs, tùy chọn | TTS cho vai trưởng thành hoặc nhạc đã xác minh quyền; không nạp mẫu giọng trẻ em để huấn luyện | [Giá API](https://elevenlabs.io/pricing/api), [chính sách người dưới 18](https://elevenlabs.io/use-policy) |

n8n Community miễn phí khi chỉ người trong tổ chức tạo/sửa workflow. Nếu mở khả năng chỉnh workflow cho khách hàng bên ngoài, giấy phép thay đổi; xem [điều kiện n8n](https://support.n8n.io/article/can-i-use-your-license-for-my-use-case).

### Setup một lần trên Ubuntu

1. Cài Docker Engine/Compose, n8n và PostgreSQL theo hướng dẫn n8n; gắn volume bền vững cho job/catalog, giới hạn quyền truy cập và lưu API key trong n8n Credentials. Cài FFmpeg/ffprobe trên host hoặc worker container. Tạo key cho LLM parser đã chọn; model và chi phí token là tham số cấu hình, chưa được người dùng chốt.
2. Import [workflow #3121](https://n8n.io/workflows/3121-ai-powered-short-form-video-generator-with-openai-flux-kling-and-elevenlabs/) làm khung. Thay trigger Sheet bằng nhận manifest/kịch bản từ thư mục hoặc form; thêm các node Validation → Cost cap → Audio-first → Character references → Shot queue → QA → Approval. Bỏ node tự đăng mạng xã hội.
3. Tạo tài khoản/API key ở [LTX Console](https://console.ltx.io/) và fal. Tạo thử một still FLUX.2 1080×1920, upload ảnh nguồn sang LTX, gọi POST /v2/image-to-video với model và resolution 1080x1920. Dùng Idempotency-Key; lưu job ID, poll GET theo hướng dẫn, tải video trước khi URL ký hết hạn. [Đời sống job LTX](https://docs.ltx.io/async-jobs/).
4. Chốt model, FPS, số lượt tối đa, hạn mức USD/job, danh sách cấm sửa (thoại/logo/claim), cấu trúc JSON và mẫu báo cáo QA. Test một cảnh có nhân vật và một cảnh sản phẩm; đo tỉ lệ sai danh tính.
5. Tạo character reference bank: ba cá thể số có version, 3–5 ảnh nhiều góc mỗi người; tạo still đúng vai bằng nhiều tham chiếu/LoRA nếu cần. **LoRA không đồng nghĩa khóa mặt**. Nếu điều kiện danh tính tuyệt đối không đạt trong pilot, PA2 phải chuyển cảnh có người sang render rig 3D của PA3 hoặc bị loại.

### Luồng n8n mỗi video

~~~text
Trigger → parse script → validate timing/assets/rights → human resolve blockers
→ voice WAV + audio-first timeline → classify shots
→ build/reference stills at 1080x1920 → approve identity plates
→ LTX v2 async 1080x1920 → download + ffprobe + face/hand/product QA
→ retry failed shots within cap → FFmpeg edit + exact product PNG overlay
→ draft MP4 + qa.json + cost.json → human review
~~~

Mỗi scene có key riêng để retry không tạo lại cảnh đã đạt. Nếu LTX trả content_filtered_error cho cảnh bé, dừng job và ghi lỗi nhà cung cấp; không âm thầm đổi nhân vật hoặc lời thoại. Không dùng text-to-video cho cảnh có nhân vật tái sử dụng nếu chưa có reference still được duyệt. Nếu prompt hoặc chuyển động tạo sai khuôn mặt, đánh lỗi và thử lại trong hạn mức; không gắn nhãn “giữ mặt tuyệt đối”.

Một lệnh gọi mẫu cho node HTTP Request của n8n (ảnh đầu vào đã được upload sang URI của LTX):

~~~json
{
  "method": "POST",
  "url": "https://api.ltx.io/v2/image-to-video",
  "headers": {
    "Authorization": "Bearer LTX_API_KEY_FROM_CREDENTIALS",
    "Idempotency-Key": "JOB_ID-SCENE_ID-ATTEMPT"
  },
  "body": {
    "image_uri": "ltx://UPLOADED_IMAGE_URI",
    "prompt": "Mô tả chuyển động và máy quay của cảnh, giữ nguyên vai đã duyệt",
    "model": "ltx-2-5-fast",
    "duration": 6,
    "resolution": "1080x1920",
    "fps": 24
  }
}
~~~

Node tiếp theo poll GET /v2/image-to-video/{job_id}, tải result.video_url ngay khi hoàn tất, dùng ffprobe xác nhận clip rồi mới ghi trạng thái đạt. Tài liệu LTX nêu URL tải có thời hạn và khuyến nghị dùng Idempotency-Key để tránh tính tiền hai lần khi retry. [API I2V](https://docs.ltx.io/api-documentation/api-reference/async-video-generation/submit-image-to-video/), [Async jobs](https://docs.ltx.io/async-jobs/).

### Chi phí tham chiếu cho video mẫu 30 giây

Phép tính **mô phỏng**: 16 cảnh chuyển động, mỗi cảnh gọi 6 giây (mức tối thiểu), tức **96 giây video nguồn**. Ba cảnh sản phẩm làm bằng ảnh thật trên canvas 1080×1920. Thực tế thay đổi theo shot classification và số lượt thử.

| Khoản API | Một lượt/cảnh | Hai lượt/cảnh |
|---|---:|---:|
| LTX‑2.5 Fast 1080×1920, $0,13/giây | $12,48 | $24,96 |
| LTX‑2.5 Pro 1080×1920, $0,17/giây | $16,32 | $32,64 |
| FLUX.2 Pro, 16 still × 2,0736 MP × $0,03/MP | khoảng $1,00 | khoảng $2,00 nếu cũng tạo lại toàn bộ still |
| Shotstack render 30 giây, nếu dùng thay FFmpeg | $0,10 | $0,10 cho một bản dựng cuối |

[Giá LTX](https://docs.ltx.io/pricing/), [thời lượng tối thiểu 6 giây](https://docs.ltx.io/models/ltx-2-5/), [giá FLUX.2](https://fal.ai/flux-2), [giá Shotstack](https://shotstack.io/pricing/). Chi phí giọng diễn viên, tạo bộ mặt, nhạc, lưu trữ, nhân sự, retry lỗi nhiều hơn hai lượt và phí subscription/API tối thiểu nếu có **chưa bao gồm**. Nếu dùng Eleven Music, giá API là $0,15/phút và quyền thương mại cần gói phù hợp; không cộng mặc định vì chưa chọn nhạc. [ElevenAPI](https://elevenlabs.io/pricing/api).

**Kết quả phù hợp:** tự động ra bản nháp 1080 theo API và kiểm soát tiền rõ. **Rủi ro cốt lõi:** nguồn ảnh/LoRA và video AI không bảo đảm cùng mesh khuôn mặt. Quy trình QA có thể ngăn bản sai, nhưng cũng có thể khiến job dừng mà không tạo được bản đạt chuẩn.

## 7. PA3 — n8n + Runpod GPU thuê + Blender/MPFB + ComfyUI/LTX‑2.5

### Công cụ, API, repo

| Thành phần | Nhiệm vụ | Nguồn |
|---|---|---|
| n8n trên Ubuntu hiện có | Điều phối, thông báo và cổng duyệt; dùng cùng LLM JSON Schema parser ở PA2 cho kịch bản tự do | [n8n](https://github.com/n8n-io/n8n), [Structured Outputs](https://platform.openai.com/docs/guides/structured-outputs) |
| Runpod Pod + API/CLI | Cấp GPU theo job, dừng sau khi render | [Quản lý Pod](https://docs.runpod.io/pods/manage-pods) |
| Blender headless | Tạo/render cảnh 3D 1080×1920; cùng rig cho vai lặp | [Repo Blender](https://github.com/blender/blender), [render CLI](https://docs.blender.org/manual/en/latest/advanced/command_line/render.html) |
| MPFB/MakeHuman assets | Mesh nền và rig người số; cần nghệ sĩ hoàn thiện da/tóc/áo dài/diễn xuất | [MPFB](https://extensions.blender.org/add-ons/mpfb/), [giấy phép tài sản CC0](https://static.makehumancommunity.org/about/license.html) |
| ComfyUI | Workflow node, API cho still/video cảnh không cần khóa mesh mặt | [Repo ComfyUI](https://github.com/Comfy-Org/ComfyUI), [API server](https://docs.comfy.org/development/comfyui-server/comms_routes) |
| LTX‑2.5 open weights | Tạo cảnh phụ 1080×1920 trên GPU đủ VRAM; benchmark trước | [Yêu cầu hệ thống](https://docs.ltx.io/open-source-model/getting-started/system-requirements/), [ComfyUI guide](https://docs.ltx.io/open-source-model/integration-tools/comfy-ui/) |
| FFmpeg/ffprobe | Ghép 3D, hình phụ, giọng và PNG sản phẩm; kiểm file | [FFmpeg](https://ffmpeg.org/) |

Không dùng workflow Wan 2.2 TI2V‑5B đã khảo sát vì bản này công bố **720p**, trái yêu cầu mọi cảnh nguồn 1080×1920. [Wan 2.2](https://github.com/Wan-Video/Wan2.2).

### Setup một lần

1. **Tài sản diễn viên:** nghệ sĩ tạo ba cá thể số gốc từ MPFB/Blender hoặc sculpt mới, hoàn thiện mesh, skin shader, tóc, rig mặt, viseme, áo dài và bộ biểu cảm. Duyệt render nhiều góc ở 1080×1920. Lưu file .blend, texture, rig version và character_id. MPFB là điểm khởi đầu, **không tự tạo chất lượng điện ảnh**.
2. **Bối cảnh dùng lại:** xây phòng khách Huế, bàn thờ, khay trà, mai, dụng cụ thắp hương. Tách đạo cụ và ánh sáng theo scene template để dùng lại nhưng không khóa kịch bản vào bối cảnh Tết.
3. **Giọng:** tuyển một hoặc nhiều diễn viên trưởng thành có quyền dùng dài hạn theo vai. Giữ WAV sạch và hợp đồng quyền; với bé dùng diễn viên trưởng thành được phép. Tạo hoặc nhập phoneme/viseme track; kiểm tay mặt/lip sync thủ công ở bản đầu. Không dùng giọng thật của người dưới 18 tuổi để train ElevenLabs. [Chính sách](https://elevenlabs.io/use-policy).
4. **Hạ tầng GPU thuê:** tạo tài khoản, API key, SSH key và volume Runpod; container cố định phiên bản Blender, ComfyUI, Python/CUDA và model. Dùng một GPU **L40S 48GB** để thử workflow hỗn hợp hoặc **A100 80GB** khi cần biên VRAM lớn; giá niêm yết lần lượt **$1,09/giờ** và **$2,09/giờ** trên Secure Cloud, tùy khu vực/còn hàng. [L40S](https://www.runpod.io/gpu-models/l40s), [A100 PCIe](https://www.runpod.io/gpu-models/a100-pcie). LTX‑2.5 yêu cầu tối thiểu 32GB VRAM, khuyến nghị A100/H100 và 64GB RAM host. [Yêu cầu LTX](https://docs.ltx.io/open-source-model/getting-started/system-requirements/).
5. **Render benchmark:** một cảnh cận mặt có thoại, một cảnh ba người, một cảnh macro khói và một packshot; ghi GPU giờ, peak VRAM, thời gian tải model, dung lượng tệp, chất lượng. Không ngoại suy giá cả video từ benchmark Wan 720p.
6. **Orchestration:** n8n tạo/resume Pod, đẩy manifest và tài sản đã duyệt lên volume, gọi ComfyUI /prompt hoặc Blender background CLI, tải kết quả về Ubuntu, chạy ffprobe, sau đó dừng Pod. Trên Runpod, Pod dừng vẫn có thể tính phí volume; không để Pod chạy chờ duyệt. [Quản lý Pod](https://docs.runpod.io/pods/manage-pods).

Lệnh render minh họa trên Pod, với kích thước và FPS đã lưu trong file .blend:

~~~bash
blender -b scene.blend -E CYCLES -o /workspace/render/frame_##### -F PNG -a
~~~

Blender hỗ trợ render headless bằng -b/-a; ComfyUI nhận workflow tại POST /prompt và trả kết quả qua /history/{prompt_id}. Pod được dừng bằng API hoặc CLI sau khi tải đủ file. [Blender CLI](https://docs.blender.org/manual/en/latest/advanced/command_line/render.html), [ComfyUI API](https://docs.comfy.org/development/comfyui-server/comms_routes), [Runpod Pod API](https://docs.runpod.io/pods/manage-pods).

### Chạy mỗi video

1. Script agent phân cảnh tự do và gắn nhân vật/đạo cụ đã có. Cảnh yêu cầu hành động mới không có animation asset sẽ tạo nhiệm vụ animation mới; bản nháp có thể dùng blocking thô nhưng phải đánh dấu.
2. Audio agent thu/nhập thoại đúng diễn viên, dựng animatic và khóa timecode sau khi xử lý mâu thuẫn thời lượng.
3. Motion agent lấy **cùng file rig** cho mọi cảnh thấy mặt; tạo camera, pose, biểu cảm và lip sync, render Blender ở 1080×1920. Mô hình tạo sinh không thay khuôn mặt ở những cảnh này.
4. Atmosphere agent dùng ComfyUI/LTX‑2.5 cho cảnh không cần danh tính cố định như khói, nền, ánh sáng, động tác đạo cụ; mọi output nhận vào phải là 1080×1920. Nếu workflow nội bộ của model có nhiều tầng latent, tiêu chí nhận là **clip nguồn cuối cùng trước timeline** đúng 1080×1920, không có clip 720p đưa vào editor.
5. Product agent ghép ảnh hộp gốc vào full-HD canvas; cảnh yêu cầu hộp lớn hơn mức ảnh 1254×1254 chịu được phải báo cần ảnh mới. Không AI vẽ lại chữ.
6. Editor ghép, color grade, âm thanh và end card. QA tự động kiểm metadata, transcript, checksum asset, camera/shot checklist; người duyệt đánh dấu lỗi diễn xuất, tính điện ảnh, nét mặt và văn hóa.

### Chi phí và giới hạn

**Chi phí vận hành/video:** GPU giờ thực tế × $1,09 (L40S) hoặc × $2,09 (A100 PCIe), cộng volume/storage, truyền dữ liệu nếu có, nhạc/giọng và nhân sự. Chưa có benchmark trên kịch bản này nên **không có cơ sở báo số giờ GPU**. Phí GPU được đo riêng theo giai đoạn dựng diễn viên, render 3D, tạo cảnh phụ và sửa cảnh.

**Chi phí đầu tư một lần:** tạo ba nhân vật giống thật, rig mặt/tóc/áo dài, nhà/bàn thờ và bộ animation; phải lấy báo giá hoặc đo giờ nội bộ. [Upwork](https://www.upwork.com/hire/blender3d-freelancers/) nêu ví dụ thị trường dự án rig/animation từ $2.500+ và pipeline đầy đủ từ $5.000+; đó **không phải báo giá** cho ba người cùng 19 cảnh. Tài sản 3D làm lần đầu sẽ được tái dùng nhiều video, phân bổ theo sản lượng thực tế.

**Giới hạn kịch bản bất kỳ:** hệ thống có thể nhận và lập kế hoạch cho mọi cấu trúc kịch bản, nhưng cảnh có hành động, bối cảnh hoặc nhân vật chưa có trong thư viện cần tạo tài sản mới. Không thể cam kết tự động đạt chất phim điện ảnh với mọi hành động mới. Bản nháp phải nêu rõ cảnh nào dùng animation thô và điểm nào cần nghệ sĩ sửa.

**Giấy phép:** mã và trọng số LTX‑2.5 có điều kiện thương mại riêng; tổ chức doanh thu hằng năm từ $10 triệu phải xin giấy phép trả phí cho việc dùng trọng số theo [license LTX‑2.x](https://github.com/Lightricks/LTX-2/blob/main/LICENSE-2_x). Cần kiểm điều khoản trước khi self-host cho quảng cáo.

## 8. Kế hoạch thử nghiệm và cách ra quyết định

Không triển khai cả 19 cảnh ngay. Dùng **cùng bốn cảnh thử** cho cả ba phương án: cảnh 2 (bé và bà), cảnh 9 (ba người), cảnh 16 (lời chúc của bé), cảnh 18 (hộp và gia đình). Cảnh 16 cần xử lý thời lượng lời trước khi đo chất lượng hình. Bài thử phải cho ra clip nguồn 1080×1920, báo giá thực tế từng lần gọi/render, thời gian đến bản nháp, số cảnh lỗi danh tính và lỗi chữ sản phẩm.

| Điều kiện | PA1 | PA2 | PA3 |
|---|---|---|---|
| Không đạt clip nguồn 1080×1920 | Loại | Loại cấu hình/model | Loại workflow/model |
| Nhà cung cấp từ chối cảnh bé hợp lệ | Loại | Đổi endpoint đã được duyệt hoặc loại | Chuyển cảnh bé sang Blender cố định |
| Khuôn mặt sai sau số lượt retry tối đa | Không đạt yêu cầu danh tính | Không đạt yêu cầu danh tính | Sửa rig/animation/ánh sáng, không đổi mesh |
| Cần chạy không giám sát | Không chọn nếu Studio đòi thao tác UI | Có thể chọn | Có thể chọn |
| Chi phí và giờ công quan trọng nhất | Đo credit Studio | Đo API theo cảnh | Đo GPU giờ và chi phí tài sản |

Nếu ưu tiên **kiểm tra ý tưởng nhanh**, PA1 là ứng viên có nhiều công cụ dựng sẵn nhưng phải vượt cổng 1080 và tự động hóa. Nếu cần **bản nháp tự động với giá API đo được**, PA2 là ứng viên phù hợp nhất về vận hành, với rủi ro danh tính. Nếu **cùng khuôn mặt là điều kiện cứng không chấp nhận sai**, PA3 có cấu trúc tài sản phù hợp nhất; chi phí mở đầu và công dựng cao hơn. Đây là tiêu chí lựa chọn, **chưa phải quyết định thay người dùng**.

### Thông tin cần có để chốt báo giá tổng/video

Sản lượng dự kiến mỗi tháng; chọn tính cả nhân sự hay chỉ phí dịch vụ; báo giá/nguồn lực tạo ba diễn viên số và bối cảnh; phí và phạm vi quyền của diễn viên lồng tiếng; bản ảnh sản phẩm lớn hơn nếu packshot gần; tiêu chuẩn lỗi chấp nhận ở bản nháp; chính sách giữ dữ liệu trên nhà cung cấp. Không có những số này, mọi “tổng chi phí sản xuất một video” sẽ là giả định thiếu căn cứ.
