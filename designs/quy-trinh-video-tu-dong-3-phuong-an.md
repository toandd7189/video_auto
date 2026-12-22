# Thiết kế quy trình tự động hóa video quảng cáo — ba phương án

**Phiên bản:** 1.2 · **Ngày đối chiếu nguồn và giá:** 22/12/2026 · **Trạng thái:** thiết kế để thẩm định, chưa triển khai

## 1. Mục tiêu, dữ liệu đã biết và giới hạn

Hệ thống có **hai nhánh đầu vào**: (A) kịch bản đã có + ảnh sản phẩm + brand guideline; hoặc (B) chỉ ảnh sản phẩm + brand guideline. Nhánh A coi brief đã hoàn thành, không đề xuất lại brief; hệ thống kiểm kịch bản rồi dựng. Nhánh B đề xuất brief để người phụ trách duyệt, sau đó tự viết kịch bản và dựng. Cả hai tạo **bản nháp để người phụ trách duyệt**, không tự xuất bản. Mọi **cảnh nguồn đưa vào timeline và file nháp** phải là **1080×1920, 9:16**. Cảnh 720p rồi upscale không đạt yêu cầu này. Mỗi diễn viên số đã tạo phải giữ cùng danh tính khuôn mặt và giọng trong mọi video tái sử dụng diễn viên đó. Mỹ thuật hướng tới người giống thật và chất phim điện ảnh.

Máy điều phối hiện có: Ubuntu 24.04.5, AMD Ryzen 9 9900X (12 nhân/24 luồng), khoảng 32GB RAM, 850GB SSD còn trống, GPU tích hợp AMD. **Không tính phương án mua hoặc lắp GPU.** Máy này phù hợp điều phối, lưu tài sản, FFmpeg và kiểm tra; các tác vụ tạo hình nặng dùng SaaS/API hoặc GPU thuê.

Ví dụ kiểm tra thiết kế: [kịch bản 30 giây, 19 cảnh](../products/khoi-lam-nhang-cung-dinh/script/kich-ban-quang-cao-tet-30s.md) và [7 PNG sản phẩm](../products/khoi-lam-nhang-cung-dinh/assets/). Video mẫu dùng ba vai bà, mẹ, bé gái 8–10 tuổi; **chỉ riêng video mẫu này phải giữ nguyên vai bé và lời thoại của kịch bản đã có**. Một diễn viên lồng tiếng trưởng thành có thể diễn giọng bé. Các ảnh sản phẩm hiện đều **1254×1254**. Chúng là tài sản để ghép vào cảnh 1080×1920, không phải cảnh nguồn 9:16. Không được yêu cầu model vẽ lại logo, chữ hoặc bao bì; nếu cần phóng hộp quá kích thước hữu dụng của PNG thì phải xin ảnh sản phẩm lớn hơn. **Chưa có brand guideline thực tế được cung cấp**, nên phần nhánh B dưới đây là thiết kế quy trình, chưa phải brief Khói Lam.

**Ranh giới kỹ thuật:** model tạo sinh dùng ảnh tham chiếu/LoRA có thể đổi chi tiết mặt hoặc giọng giữa các lần tạo. Chỉ cùng một mesh/rig 3D cố định và cùng bản thu/diễn viên giọng cố định mới khóa được *tài sản danh tính* theo cấu trúc. Chất lượng diễn xuất, ánh sáng và lip sync vẫn phải kiểm. Phương án 1–2 là ứng viên cần thử nghiệm danh tính; phương án 3 có đường khóa mặt rõ nhất.

### Những điều chưa được quyết định

- Số video mỗi tháng và mức ngân sách nhân sự; vì vậy chi phí dựng diễn viên, diễn viên lồng tiếng, họa sĩ, nhạc và kiểm duyệt được để thành biến riêng, không tự điền số.
- Danh tính, tạo hình, trang phục chuẩn và giọng của từng diễn viên số mới cần được duyệt trước khi trở thành tài sản dùng lại; thư viện có thể mở rộng qua nhiều video.
- Chính sách nhà cung cấp đối với nhân vật bé gái hư cấu, giống người thật phải được thử trên một cảnh hợp lệ trước khi ràng buộc cả quy trình vào nhà cung cấp đó.
- Chưa có bằng chứng công khai đủ để khẳng định LTX Studio có API điều khiển toàn bộ project hoặc xuất mọi clip 1080×1920 trên gói cụ thể. Phương án 1 có cổng kiểm chứng riêng.

## 2. Tiêu chí chấp nhận áp dụng cho cả ba

1. Từng clip nguồn/video render đưa vào timeline có width=1080, height=1920; khung hình đúng 9:16, FPS được thống nhất trước dự án (đề xuất **24 FPS** cho thử nghiệm, có thể đổi theo yêu cầu phát hành).
2. Lời thoại gốc và chữ trên bao bì không bị AI sửa. Với cảnh mẫu, cảnh 16 chỉ dài **1,1 giây** nhưng có cả câu chúc; phải thu thử và trình người duyệt thay đổi nhịp cảnh, không tự cắt chữ.
3. Mọi cảnh thấy mặt đối chiếu với bộ ảnh chuẩn của đúng diễn viên; cùng giọng vai qua video. Không dùng mặt hoặc mẫu giọng của người thật không có quyền sử dụng.
4. Ảnh hộp thật được ghép sau bước tạo cảnh; mặt hộp phải đọc được trong cảnh 5, 18, 19; hộp chỉ ở bàn phụ, không đặt lên bàn thờ.
5. Cảnh châm hương chỉ có người lớn cầm lửa; bé ở ngoài tầm lửa. Không thêm tuyên bố sản phẩm chưa được xác thực.
6. Bản nháp gồm MP4, manifest phiên bản tài sản, báo cáo chi phí, báo cáo QA và danh sách điểm cần người duyệt. Chỉ chuyển trạng thái sang “đã duyệt” sau thao tác của người phụ trách.
7. Ở nhánh B, chỉ chạy bước viết kịch bản sau khi brief được người phụ trách duyệt. Kịch bản tự viết phải bám brief được duyệt, có thời lượng/thoại khả thi và không thêm claim không có nguồn. Ở nhánh A, giữ nguyên kịch bản đã có; mâu thuẫn với guideline hoặc thiếu dữ kiện bắt buộc phải báo người phụ trách trước khi dựng.

Lệnh kiểm tra cuối mỗi cảnh: 

~~~bash
ffprobe -v error -select_streams v:0 \
  -show_entries stream=width,height,r_frame_rate \
  -of default=noprint_wrappers=1 shot_001.mp4
~~~

## 3. Kiến trúc dữ liệu và phân công agent/subagent chung

Đây là **các vai trò trong quy trình đề xuất**, không phải các agent đang được chạy trong dự án này. “Skill/SOP” bên dưới là prompt, schema và checklist dự kiến được quản lý phiên bản khi triển khai; **chưa có skill tự động nào được cài đặt** cho pipeline Linux. Các plugin/skill của phiên chat không mặc nhiên là thành phần chạy không giám sát trên máy chủ.

| Giai đoạn | Agent/subagent | Đầu vào → đầu ra | Cổng dừng |
|---|---|---|---|
| Nhận việc | Producer/Orchestrator | Kịch bản nếu có, thư mục sản phẩm, guideline → job_id, nhánh A/B, giới hạn chi phí | Thiếu tài sản hoặc quyền dùng |
| Trích xuất thương hiệu | Brand/Product agent | Ảnh, guideline → brand_spec có nguồn, product_facts, claim_allowlist và điều chưa biết | Dữ kiện/claim không có nguồn hoặc guideline mâu thuẫn |
| Đề xuất brief (chỉ B) | Brief agent | brand_spec, product_facts → brief_proposal với mục cần quyết định | Chưa có người duyệt brief |
| Viết kịch bản (chỉ B) | Scriptwriter agent | approved_brief → kịch bản mới, lời thoại, thời lượng, shot intent | Claim sai, thiếu thời lượng, vượt brief |
| Phân tích kịch bản (A/B) | Script & Timing agent | Kịch bản đã có hoặc mới viết → scene manifest: vai, thoại, đạo cụ, thời gian, loại cảnh | Thoại không vừa slot, cảnh mơ hồ |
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
  products/<product_id>/                 # PNG gốc + checksum + product_facts có nguồn
  brands/<brand_id>/<version>/           # guideline gốc, brand_spec, claim_allowlist
jobs/<job_id>/
  input.json                             # nhánh A/B, nguồn ảnh/guideline, yêu cầu đã chốt
  brief-proposal.json                    # chỉ nhánh B; chưa duyệt thì không chạy tiếp
  approved-brief.json                    # chỉ nhánh B; người duyệt và thời điểm duyệt
  source-script.md                       # nhánh A: nguyên bản; nhánh B: kịch bản tự viết
  manifest.json                          # kịch bản đã tách, model, seed, bản tài sản, chi phí
  audio/
  plates/
  shots/shot_001.mp4
  qa.json
  draft-1080x1920.mp4
~~~

`brand_spec` cần lưu quy tắc cứng/mềm, claim được phép, tài sản gốc, phiên bản guideline và dẫn chiếu trang/ảnh. `brief_proposal` phải tách rõ dữ kiện đã xác nhận, ý tưởng đề xuất và thông tin còn thiếu; người dùng được sửa trước khi duyệt. Với guideline PDF, [OpenAI File Inputs](https://developers.openai.com/api/docs/guides/file-inputs) có thể chuyển cả chữ và ảnh trang vào model; định dạng khác cần parser phù hợp và kiểm hình ảnh nhúng. Kết quả [Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs) đúng schema vẫn cần bộ kiểm business rule và người duyệt.

Mỗi scene manifest cần ít nhất: scene_id, thời gian, lời thoại nguyên văn, speaker_id, character_ids, voice_ids, product_asset_ids, frame_type, camera, required_resolution, tool_route, reference_version, attempt, chi phí và trạng thái QA. Producer không cho job tạo video chạy nếu scene chưa qua kiểm tra thời gian hoặc thiếu tài sản danh tính bắt buộc. Retry dùng cùng manifest và khóa tài sản, có giới hạn lượt để tránh tăng chi phí vô hạn.

**Quy trình âm thanh trước:** thu/nhập bản thoại, đo độ dài, dựng animatic thô, rồi khóa các mốc lời. Với nhánh A, nếu một hành động hoặc câu thoại không vừa thời gian, agent tạo phiếu điều chỉnh nhịp để người phụ trách duyệt, không tự viết lại thoại. Với nhánh B, Scriptwriter được sửa bản tự viết trong phạm vi brief đã duyệt trước khi tạo hình; mâu thuẫn không giải được phải hỏi người duyệt.

**Quy trình danh tính:** tạo từng cá thể số gốc, duyệt ảnh trước/nghiêng/ba phần tư, vóc dáng, tóc, phục trang và giọng; gán `character_id` và `voice_id`, lưu checksum, version và quyền sử dụng. Mọi vai tái sử dụng đều lấy lại cùng hai ID. Thay áo hoặc ánh sáng là biến thể của cùng `character_id`, không tạo lại mặt. Phương án 3 lưu cả mesh/rig; phương án 1–2 chỉ có tham chiếu ảnh nên phải dùng QA và có thể không đạt ngưỡng danh tính nghiêm ngặt.

**Cách tính đủ chi phí:** video đầu tiên = onboarding guideline + brief/viết kịch bản nếu thuộc nhánh B + tạo cast + tạo bối cảnh + quyền/thu giọng + nhạc + tạo/render cảnh + dựng/QA + phí nền tảng. Video sau chỉ được bỏ hoặc phân bổ phần tài sản thực sự tái sử dụng; kịch bản mới vẫn có thể phát sinh bối cảnh, hành động và lời thoại mới. Không lấy phí model vài USD làm “giá sản xuất một video”.

## 4. Bảng so sánh nhanh

| Tiêu chí | PA1 — LTX Studio/Flows | PA2 — n8n + API 1080 | PA3 — GPU thuê + Blender/ComfyUI |
|---|---|---|---|
| Bản chất | Bộ dựng SaaS có sẵn, thao tác qua UI | Tự động hóa API trên máy Ubuntu hiện có | Tự điều phối, tự chạy model và 3D trên GPU thuê |
| Brief và kịch bản | LLM/n8n bên ngoài Studio; nhập kịch bản vào Storyboard | n8n + LLM tạo brief, chờ duyệt, viết kịch bản | n8n + LLM như PA2; chuyển kịch bản thành kế hoạch render 3D |
| Độ tự động tới bản nháp | Trong UI; khởi tạo/xuất còn cần người, API Studio chưa xác minh | Tự động không giám sát sau khi khóa tài sản và cấu hình | Tự động không giám sát sau khi dựng tài sản 3D và workflow |
| 1080×1920 ở từng cảnh | **Phải xác minh bằng clip thử**; không suy từ khả năng API | API LTX‑2.5 hỗ trợ trực tiếp | Blender render trực tiếp; LTX‑2.5 self-host phải benchmark |
| Giữ mặt tuyệt đối theo tài sản | Không bảo đảm bằng Elements | Không bảo đảm bằng ảnh/LoRA; QA có thể loại lỗi | Cùng mesh/rig cho cảnh có mặt |
| Chi phí dễ dự báo | Thấp: credit Studio theo thao tác | Cao: API theo giây, ảnh theo MP | Theo giờ GPU + lưu trữ; thời gian render cần benchmark |
| Công kỹ thuật ban đầu | Thấp | Trung bình | Cao |
| Nút thắt chính | Không có API Studio công khai đã xác minh; kiểm clip 1080 | Mặt và hành động AI có thể trôi | Chi phí tạo ba nhân vật 3D giống thật, animation và vận hành GPU |
| Khi phù hợp | Thử storyboard và tiền kỳ nhanh | Tạo bản nháp nhiều video với chi phí API minh bạch | Danh tính khuôn mặt là điều kiện cứng |

Chưa có quy trình cộng đồng nào được **kiểm chứng trong dự án này** là đáp ứng đồng thời kịch bản linh hoạt, chất phim điện ảnh, danh tính mọi diễn viên xuyên video, mọi cảnh nguồn 1080×1920 và tự động đến bản nháp. Phương án 1 dùng bộ dựng SaaS; phương án 2 tái dùng [template n8n có sẵn](https://n8n.io/workflows/3121-ai-powered-short-form-video-generator-with-openai-flux-kling-and-elevenlabs/) và thay các node chưa phù hợp; phương án 3 tái dùng [ComfyUI](https://github.com/Comfy-Org/ComfyUI), [Blender](https://www.blender.org/) và workflow model đã công bố. [InVideo Agent Two](https://invideo.io/make/ai-ad-films/) là ứng viên SaaS mới cho bài thử PA1 vì công bố hỗ trợ brand book, sản phẩm, kịch bản và dựng nhiều cảnh; chưa được đưa vào kiến trúc chuẩn hoặc kiểm chứng các điều kiện cứng.

## 5. PA1 — LTX Studio + Flows: bộ dựng có sẵn, có cổng xác minh

### Công cụ, dịch vụ, tài khoản

- [LTX Studio](https://ltx.io/studio/pricing) gói Standard trở lên để dùng thương mại, Storyboard, Elements và Flows. Standard niêm yết **$35/tháng, 28.000 credits/tháng** tại ngày kiểm tra. Tài khoản Studio **khác** tài khoản [LTX API](https://help.ltx.io/hc/en-us/articles/32477894635410-What-is-the-LTX-API-and-how-do-I-get-started); mua Studio không kèm credit API.
- [Elements](https://help.ltx.io/hc/en-us/articles/33578393195922-Introduction-to-Elements) cho từng diễn viên dùng lại, bối cảnh, màu và đạo cụ. Tài liệu gợi ý 3–5 ảnh nhiều góc cho mỗi nhân vật; Elements nằm trong từng project, trừ Brand Kit Enterprise.
- [n8n self-host](https://github.com/n8n-io/n8n) + [Wait node](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.wait/) + [OpenAI Responses API](https://developers.openai.com/api/docs/guides/structured-outputs), hoặc LLM khác có JSON Schema, phụ trách trích xuất guideline, đề xuất/duyệt brief và viết kịch bản **trước khi nhập Studio**. Phần này là lớp bổ sung; Studio chưa được xác minh có API project để nhận toàn bộ kết quả tự động.
- FFmpeg/ffprobe trên Ubuntu để kiểm kích thước, ghép PNG sản phẩm, kiểm âm thanh và tạo báo cáo kỹ thuật. Có thể dùng editor trong Studio cho dựng nháp, nhưng vẫn cần kiểm file tải xuống. [faster-whisper](https://github.com/SYSTRAN/faster-whisper) là ứng viên đối chiếu lời tiếng Việt; [Amazon Rekognition CompareFaces](https://docs.aws.amazon.com/rekognition/latest/dg/faces-comparefaces.html) và [SpeechBrain](https://github.com/speechbrain/speechbrain) là ứng viên sàng lọc sai mặt/giọng, chưa được hiệu chuẩn trên diễn viên số của dự án.
- Ổ catalog trên máy Ubuntu để lưu ảnh chuẩn và giọng WAV, không phụ thuộc bản sao trong từng project Studio.

### Setup một lần

1. Mở tài khoản Studio có quyền dùng thương mại; kiểm điều khoản của nhà cung cấp cho các loại vai cần dùng bằng cảnh thử hợp lệ.
2. Tạo thư viện diễn viên mở rộng: mỗi cá thể số gốc có 3–5 ảnh nhiều góc, trang phục chuẩn, `character_id`, `voice_id` và mã version. Duyệt tài sản trước khi dùng trong video. Ba vai của Khói Lam là ba mục đầu tiên nếu chạy video mẫu.
3. Tạo project mẫu 9:16, thêm Character/Location/Style Elements và một Flow chuẩn: script → storyboard → still có Elements → image-to-video → timeline. **Elements không được tag trực tiếp vào text-to-video**; phải đi qua still rồi image-to-video. [Tài liệu Elements](https://help.ltx.io/hc/en-us/articles/33578393195922-Introduction-to-Elements).
4. Chạy một cảnh thử có mặt bé và một cảnh packshot; tải clip nguồn, chạy ffprobe xác nhận 1080×1920 và kiểm chính sách nội dung/giọng. Nếu không đạt, PA1 không vượt cổng triển khai.
5. Định nghĩa cách tải clip gốc và export project; ghi lượng credit thực tế từ tài khoản Studio. Chưa có cơ sở để quy đổi credits công khai thành giá cho 19 cảnh.
6. Cài n8n + LLM cho giai đoạn tiền kỳ; định nghĩa schema `brand_spec`, `brief_proposal`, `approved_brief`, `script`, bộ kiểm claim/timecode và form duyệt brief. Khóa chi tiêu video khi brief nhánh B chưa được duyệt. Nếu định dạng guideline khác PDF, chọn parser tương ứng rồi kiểm bằng người ở pilot.

### Chạy mỗi video

Sơ đồ sau thể hiện **tự động hóa tiền kỳ** và điểm giao sang Studio. `P` là bước tiền kỳ, `H` là cổng người duyệt, `V` là bước dựng; bảng ngay dưới chỉ rõ agent, công cụ/plugin và skill/SOP đề xuất cho **từng bước**.

~~~text
[P1 Producer · n8n nhận ảnh/guideline/kịch bản nếu có]
                         ↓
[P2 Brand agent · parser + LLM tạo brand_spec có nguồn]
                         ↓
             ┌─ Có kịch bản ─→ [P3 Script QA · kiểm kịch bản gốc] ─┐
             │                                                    │
             └─ Chỉ ảnh + guideline → [P4 Brief agent · đề xuất]  │
                                          ↓                       │
                                   [H1 Người dùng duyệt brief]    │
                                          ↓                       │
                                   [P5 Scriptwriter · viết mới] ──┘
                                                               ↓
                 [P6 Script QA · claim, nhịp thoại, dự toán] → [V1 Cast agent · Elements]
                                                               ↓
              [V2 Storyboard · LTX Studio] → [V3 Still/I2V · LTX Flows]
                                                               ↓
              [V4 Editor/Product · Studio + PNG gốc] → [V5 QA · ffprobe + kiểm mặt/giọng]
                                                               ↓
                                        [H2 Người dùng duyệt bản nháp]
~~~

| Bước | Agent/người chịu trách nhiệm | Công cụ hoặc plugin thực thi | Skill/SOP cần cấu hình; đầu ra/cổng |
|---|---|---|---|
| P1 | Producer agent | n8n Form/Webhook hoặc folder trigger | `intake-routing`: xác định nhánh A/B, job ID, quyền tài sản |
| P2 | Brand/Product agent | Parser theo định dạng; OpenAI File Inputs/Responses hoặc LLM tương đương | `brand-extraction`: brand_spec, product_facts, nguồn từng claim; thiếu dữ kiện thì đánh dấu chưa rõ |
| P3 | Script QA agent | Responses Structured Outputs + validator mã | `script-preservation`: giữ nguyên thoại nhánh A, báo mâu thuẫn; không viết lại brief |
| P4 | Brief agent | Responses Structured Outputs qua n8n | `brief-proposal`: mục tiêu/khán giả/thông điệp/CTA là đề xuất có nhãn, không tự chốt |
| H1 | Người dùng | n8n Wait on Form/Webhook có xác thực | Duyệt hoặc sửa brief; từ chối thì quay lại P4; không cấp lệnh tạo video khi chưa duyệt |
| P5 | Scriptwriter agent | Responses Structured Outputs qua n8n | `script-drafting`: viết kịch bản mới bám approved_brief, có cảnh/thoại/timecode |
| P6 | Script QA + Cost agent | Validator mã + LLM đối chiếu guideline | `script-validation`: claim, độ dài thoại, cast ID, số cảnh và trần chi phí; lỗi cứng dừng |
| V1 | Cast agent | LTX Elements + catalog trên Ubuntu | `cast-reuse`: nạp đúng `character_id`/`voice_id` và phiên bản, không tự tạo lại vai cũ |
| V2 | Storyboard agent | LTX Studio Storyboard Generator | `shot-planning`: phân cảnh và bố cục theo kịch bản đã kiểm; người vận hành nhập UI nếu không có API |
| V3 | Shot agent | LTX Flows, image-to-video | `shot-generation`: still có Element → video nguồn 1080×1920; kiểm từng clip tải ra |
| V4 | Product + Editor agent | PNG gốc, Studio Timeline hoặc FFmpeg | `exact-packshot`: ghép ảnh gốc, thoại WAV, nhạc và cắt theo timecode |
| V5 | QA agent | ffprobe; faster-whisper; Rekognition CompareFaces/SpeechBrain nếu pilot đạt; checklist người xem | `draft-qa`: kích thước từng nguồn, transcript, điểm sàng lọc mặt/giọng, logo, claim, chi phí → QA report; người duyệt quyết định lỗi danh tính |
| H2 | Người dùng | Giao diện duyệt/tệp nháp | Duyệt hoặc yêu cầu sửa theo cảnh; không tự xuất bản |

LTX công bố Storyboard nhận ý tưởng hoặc kịch bản và chia thành cảnh/shot, nhưng đó không thay cho brief đã duyệt ở nhánh B. [Storyboard Generator](https://ltx.io/studio/platform/ai-storyboard-generator). **Điểm chưa khép kín:** chưa xác minh API để n8n tự tạo/chỉnh project Studio hoặc lấy mọi clip nguồn; V1–V4 có thể cần người vận hành UI. Nếu mục tiêu là không thao tác UI sau brief, PA1 chỉ được chọn sau pilot chứng minh việc đó.

### Chi phí và điều kiện loại

**Tối thiểu tiền nền tảng:** $35 cho tháng có sản xuất, cộng credit vượt gói nếu cần, phí n8n/LLM tiền kỳ ở nhánh B, phí diễn viên/giọng/nhạc và công sửa. **Chưa thể báo tổng một video** từ bảng giá Studio vì credit phụ thuộc model, độ dài, số lượt và thao tác trong UI; phải đo bằng pilot 2 cảnh rồi ngoại suy có ghi sai số. Không dùng giá LTX API để giả làm giá Studio. PA1 bị loại nếu không xuất được từng clip 1080×1920, nhà cung cấp không chấp nhận vai cần thiết cho video cụ thể, hoặc quy trình thực tế cần chạy hoàn toàn không giám sát.

## 6. PA2 — n8n + LTX API + FLUX.2 + FFmpeg trên Ubuntu hiện có

### Công cụ, API, repo

| Thành phần | Nhiệm vụ | Nguồn |
|---|---|---|
| n8n self-host + PostgreSQL, Wait/Form/Webhook nodes | Orchestrator, phân nhánh A/B, chờ duyệt brief, queue, retry, phê duyệt bản nháp | [Repo n8n](https://github.com/n8n-io/n8n), [Wait node](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.wait/), [giấy phép Community](https://support.n8n.io/article/can-i-use-your-license-for-my-use-case) |
| Workflow mẫu n8n #3121 | Khung có sẵn cho ảnh → video → giọng → dựng; cần sửa để nhận kịch bản bất kỳ, 19 cảnh và 1080 | [Template cộng đồng](https://n8n.io/workflows/3121-ai-powered-short-form-video-generator-with-openai-flux-kling-and-elevenlabs/) |
| OpenAI Responses API, hoặc LLM khác có JSON Schema | Brand agent trích guideline; Brief agent đề xuất; Scriptwriter viết mới ở nhánh B; Script QA tạo scene manifest | [File Inputs](https://developers.openai.com/api/docs/guides/file-inputs), [Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs) |
| Parser/OCR theo loại guideline | Trích chữ, bảng, ảnh trang và nguồn trước khi gọi LLM; OCR phải kiểm lại | [PyMuPDF](https://github.com/pymupdf/PyMuPDF), [Tesseract](https://github.com/tesseract-ocr/tesseract) nếu PDF scan; định dạng khác chọn parser phù hợp |
| LTX API v2 | Tạo image-to-video/text-to-video 1080×1920 | [API I2V](https://docs.ltx.io/api-documentation/api-reference/async-video-generation/submit-image-to-video/), [Async jobs](https://docs.ltx.io/async-jobs/) |
| fal FLUX.2 Pro | Tạo still 1080×1920 từ bộ tham chiếu, không vẽ lại bao bì | [FLUX.2](https://fal.ai/flux-2) |
| FFmpeg/ffprobe | Ghép, âm lượng, packshot, kiểm độ phân giải | [FFmpeg](https://ffmpeg.org/) |
| Shotstack, tùy chọn | Render timeline qua API nếu không muốn tự quản lý FFmpeg | [Giá và giới hạn 1080p](https://shotstack.io/pricing/) |
| Bản thu diễn viên trưởng thành | Giọng bà, bé, VO theo quyết định casting; lưu WAV và quyền dùng | Không có giá cố định trước khi tuyển diễn viên |
| ElevenLabs, tùy chọn | TTS cho vai trưởng thành hoặc nhạc đã xác minh quyền; không nạp mẫu giọng trẻ em để huấn luyện | [Giá API](https://elevenlabs.io/pricing/api), [chính sách người dưới 18](https://elevenlabs.io/use-policy) |
| faster-whisper + SpeechBrain; Rekognition CompareFaces tùy chọn | Đối chiếu transcript tiếng Việt, sàng lọc sai giọng và sai mặt từ keyframe; con người duyệt kết quả cuối | [faster-whisper](https://github.com/SYSTRAN/faster-whisper), [SpeechBrain](https://github.com/speechbrain/speechbrain), [CompareFaces](https://docs.aws.amazon.com/rekognition/latest/dg/faces-comparefaces.html) |

n8n Community miễn phí khi chỉ người trong tổ chức tạo/sửa workflow. Nếu mở khả năng chỉnh workflow cho khách hàng bên ngoài, giấy phép thay đổi; xem [điều kiện n8n](https://support.n8n.io/article/can-i-use-your-license-for-my-use-case).

### Setup một lần trên Ubuntu

1. Cài Docker Engine/Compose, n8n và PostgreSQL theo hướng dẫn n8n; gắn volume bền vững cho job/catalog, giới hạn quyền truy cập và lưu API key trong n8n Credentials. Cài FFmpeg/ffprobe trên host hoặc worker container. Tạo key cho LLM parser đã chọn; model và chi phí token là tham số cấu hình, chưa được người dùng chốt.
2. Import [workflow #3121](https://n8n.io/workflows/3121-ai-powered-short-form-video-generator-with-openai-flux-kling-and-elevenlabs/) làm khung. Thay trigger Sheet bằng nhận ảnh/guideline/kịch bản tùy nhánh từ thư mục hoặc form; thêm Brand extraction → Branch A/B → Brief proposal → Wait approval → Scriptwriter → Validation → Cost cap → Audio-first → Character references → Shot queue → QA → Draft approval. Bỏ node tự đăng mạng xã hội.
3. Tạo tài khoản/API key ở [LTX Console](https://console.ltx.io/) và fal. Tạo thử một still FLUX.2 1080×1920, upload ảnh nguồn sang LTX, gọi POST /v2/image-to-video với model và resolution 1080x1920. Dùng Idempotency-Key; lưu job ID, poll GET theo hướng dẫn, tải video trước khi URL ký hết hạn. [Đời sống job LTX](https://docs.ltx.io/async-jobs/).
4. Chốt model, FPS, số lượt tối đa, hạn mức USD/job, danh sách cấm sửa (thoại/logo/claim), cấu trúc JSON và mẫu báo cáo QA. Test một cảnh có nhân vật và một cảnh sản phẩm; đo tỉ lệ sai danh tính.
5. Tạo character reference bank mở rộng: mỗi cá thể số có version, 3–5 ảnh nhiều góc; tạo still đúng vai bằng nhiều tham chiếu/LoRA nếu cần. Video mẫu cần ba diễn viên đầu tiên. **LoRA không đồng nghĩa khóa mặt**. Nếu điều kiện danh tính tuyệt đối không đạt trong pilot, PA2 phải chuyển cảnh có người sang render rig 3D của PA3 hoặc bị loại.
6. Tạo schema và phép kiểm độc lập cho `brand_spec`, `brief_proposal`, `approved_brief`, `script` và `scene_manifest`; lưu phiên bản prompt/SOP, nguồn dữ kiện, người duyệt, thời điểm duyệt và giới hạn USD/job. Mỗi nhánh không được gọi API video trước cổng kiểm của chính nó.

### Luồng n8n mỗi video

Sơ đồ đánh số để đối chiếu trách nhiệm trong bảng; `H1` chỉ xuất hiện ở nhánh **chưa có kịch bản**.

~~~text
[N1 Producer · n8n trigger: ảnh + guideline + kịch bản nếu có]
                             ↓
[N2 Brand agent · parser/OCR + LLM → brand_spec/product_facts có nguồn]
                             ↓
           ┌─ Có kịch bản ─→ [N3 Script QA · giữ nguyên bản gốc] ─────┐
           │                                                        │
           └─ Chỉ ảnh + guideline → [N4 Brief agent · đề xuất]       │
                                            ↓                       │
                                     [H1 Người dùng duyệt brief]     │
                                            ↓                       │
                                     [N5 Scriptwriter · viết mới] ───┘
                                                                  ↓
 [N6 QA/Cost · claim + timing + ngân sách] → [N7 Cast/Voice · ID đã duyệt]
                                                                  ↓
 [N8 Shot planner · manifest] → [N9 Image agent · FLUX.2 still 1080×1920]
                                                                  ↓
 [N10 Video agent · LTX API 1080×1920] → [N11 QA/retry · ffprobe + identity]
                                                                  ↓
 [N12 Editor/Product · FFmpeg + PNG gốc] → [H2 Người dùng duyệt bản nháp]
~~~

| Bước | Agent/người chịu trách nhiệm | Công cụ hoặc plugin thực thi | Skill/SOP cần cấu hình; đầu ra/cổng |
|---|---|---|---|
| N1 | Producer agent | n8n Form/Webhook/folder trigger, PostgreSQL | `intake-routing`: job ID, nhánh A/B, asset checksum, quyền dùng |
| N2 | Brand/Product agent | Parser/OCR theo định dạng + Responses API vision/text | `brand-extraction`: brand_spec, product_facts, claim_allowlist, dẫn chiếu nguồn, điều chưa biết |
| N3 | Script QA agent | Responses Structured Outputs + validator mã | `script-preservation`: đánh dấu mâu thuẫn guideline, giữ nguyên thoại gốc; lỗi cứng chờ người xử lý |
| N4 | Brief agent | Responses Structured Outputs trong n8n | `brief-proposal`: đề xuất mục tiêu, khán giả, ý tưởng, CTA, thời lượng; mọi giả định có nhãn |
| H1 | Người dùng | n8n Wait on Form/Webhook có xác thực | Sửa/duyệt brief, lưu approved_brief; từ chối quay lại N4; chưa duyệt thì không chi video |
| N5 | Scriptwriter agent | Responses Structured Outputs trong n8n | `script-drafting`: kịch bản mới, phân cảnh, thoại, timecode, nhân vật; bám brief |
| N6 | Script QA + Cost agent | JSON Schema + quy tắc mã + LLM kiểm chéo | `script-validation`: không claim thiếu nguồn, thoại vừa thời lượng, nguồn ảnh đủ, ước tính chi phí; dừng khi vượt trần |
| N7 | Cast/Voice agent | Catalog `character_id`/`voice_id`, WAV/nguồn TTS đã duyệt | `cast-reuse`: đúng mặt/giọng từng diễn viên; audio-first đo độ dài lời thoại |
| N8 | Shot Planner agent | Responses API + n8n Code node | `shot-routing`: scene manifest, phân cảnh có người/sản phẩm/cảnh phụ và chiến lược retry |
| N9 | Image agent | fal FLUX.2 Pro API | `reference-still`: still 1080×1920 từ tham chiếu danh tính, không vẽ lại chữ bao bì |
| N10 | Video agent | LTX v2 async image-to-video API, HTTP Request node | `video-generation`: clip nguồn 1080×1920, lưu job ID và chi phí |
| N11 | QA/Cost agent | ffprobe + faster-whisper; SpeechBrain/Rekognition CompareFaces nếu đã hiệu chuẩn; n8n retry | `shot-qa`: loại clip sai kích thước/transcript; điểm mặt/giọng là tín hiệu sàng lọc, cần người duyệt khi không chắc; retry trong trần chi phí |
| N12 | Editor/Product agent | FFmpeg, PNG sản phẩm gốc, nhạc/WAV | `exact-packshot`: ghép đúng hình sản phẩm và âm thanh; xuất MP4 + qa.json + cost.json |
| H2 | Người dùng | Trang/link duyệt nháp hoặc form n8n | Duyệt hoặc yêu cầu sửa theo cảnh; không tự xuất bản |

[Wait node](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.wait/) có thể tạm dừng đến khi nộp form hoặc gọi webhook; nhánh B dùng điều kiện này để chặn toàn bộ API video đến lúc brief được duyệt. Không tự động sửa thoại nhánh A. Ở nhánh B, agent được sửa kịch bản **trước khi dựng** trong phạm vi brief đã duyệt để giải quyết lỗi nhịp hoặc claim; nếu không giải quyết được thì dừng và hỏi người phụ trách.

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
| FLUX.2 Pro still có ảnh tham chiếu | Chưa chốt: phụ thuộc số/MP ảnh đầu vào | Chưa chốt: phụ thuộc số/MP ảnh đầu vào và số still làm lại |
| Shotstack render 30 giây, nếu dùng thay FFmpeg | $0,10 | $0,10 cho một bản dựng cuối |

[Giá LTX](https://docs.ltx.io/pricing/), [thời lượng tối thiểu 6 giây](https://docs.ltx.io/models/ltx-2-5/), [giá FLUX.2 Pro endpoint](https://fal.ai/models/fal-ai/flux-2-pro/api), [giá Shotstack](https://shotstack.io/pricing/). FLUX.2 Pro hiện niêm yết **$0,03 cho megapixel đầu tiên của ảnh đầu ra, cộng $0,015 cho mỗi megapixel đầu vào/đầu ra thêm, làm tròn theo megapixel**; vì số và kích thước ảnh tham chiếu chưa chốt, phép tính cũ `$0,03/MP × 16` không còn đủ cơ sở. Bảng giữ nguyên kịch bản mẫu **nhánh A**, nên không cộng phí đề xuất brief và viết kịch bản. Ở nhánh B, cộng phí LLM theo token/ảnh trang thực tế, công duyệt brief và số cảnh sau khi kịch bản được viết; không thể dùng mặc định 96 giây video nguồn. Chi phí giọng diễn viên, tạo bộ mặt, nhạc, lưu trữ, nhân sự, retry lỗi nhiều hơn hai lượt và phí subscription/API tối thiểu nếu có **chưa bao gồm**. Nếu dùng Eleven Music, giá API là $0,15/phút và quyền thương mại cần gói phù hợp; không cộng mặc định vì chưa chọn nhạc. [ElevenAPI](https://elevenlabs.io/pricing/api).

**Kết quả phù hợp:** tự động ra bản nháp 1080 theo API và kiểm soát tiền rõ. **Rủi ro cốt lõi:** nguồn ảnh/LoRA và video AI không bảo đảm cùng mesh khuôn mặt. Quy trình QA có thể ngăn bản sai, nhưng cũng có thể khiến job dừng mà không tạo được bản đạt chuẩn.

## 7. PA3 — n8n + Runpod GPU thuê + Blender/MPFB + ComfyUI/LTX‑2.5

### Công cụ, API, repo

| Thành phần | Nhiệm vụ | Nguồn |
|---|---|---|
| n8n trên Ubuntu hiện có + PostgreSQL/Wait node | Điều phối hai nhánh đầu vào, duyệt brief, QA, thông báo và cổng duyệt bản nháp | [n8n](https://github.com/n8n-io/n8n), [Wait node](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.wait/) |
| LLM có Structured Outputs + parser/OCR | Trích guideline, đề xuất brief, viết kịch bản nhánh B, lập manifest render; kiểm bằng mã riêng | [OpenAI File Inputs](https://developers.openai.com/api/docs/guides/file-inputs), [Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs), [PyMuPDF](https://github.com/pymupdf/PyMuPDF) |
| Runpod Pod + API/CLI | Cấp GPU theo job, dừng sau khi render | [Quản lý Pod](https://docs.runpod.io/pods/manage-pods) |
| Blender headless | Tạo/render cảnh 3D 1080×1920; cùng rig cho vai lặp | [Repo Blender](https://github.com/blender/blender), [render CLI](https://docs.blender.org/manual/en/latest/advanced/command_line/render.html) |
| MPFB/MakeHuman assets | Mesh nền và rig người số; cần nghệ sĩ hoàn thiện da/tóc/áo dài/diễn xuất | [MPFB](https://extensions.blender.org/add-ons/mpfb/), [giấy phép tài sản CC0](https://static.makehumancommunity.org/about/license.html) |
| ComfyUI | Workflow node, API cho still/video cảnh không cần khóa mesh mặt | [Repo ComfyUI](https://github.com/Comfy-Org/ComfyUI), [API server](https://docs.comfy.org/development/comfyui-server/comms_routes) |
| LTX‑2.5 open weights | Tạo cảnh phụ 1080×1920 trên GPU đủ VRAM; benchmark trước | [Yêu cầu hệ thống](https://docs.ltx.io/open-source-model/getting-started/system-requirements/), [ComfyUI guide](https://docs.ltx.io/open-source-model/integration-tools/comfy-ui/) |
| FFmpeg/ffprobe | Ghép 3D, hình phụ, giọng và PNG sản phẩm; kiểm file | [FFmpeg](https://ffmpeg.org/) |
| Montreal Forced Aligner + mô-đun ánh xạ viseme | Căn lời thoại tiếng Việt vào âm thanh rồi điều khiển rig miệng; hiệu chỉnh diễn xuất bằng nghệ sĩ | [Model tiếng Việt](https://mfa-models.readthedocs.io/en/latest/acoustic/Vietnamese/Vietnamese%20MFA%20acoustic%20model%20v3_0_0.html) |
| faster-whisper + SpeechBrain; Rekognition CompareFaces tùy chọn | Đối chiếu transcript, sàng lọc sai giọng và sai mặt | [faster-whisper](https://github.com/SYSTRAN/faster-whisper), [SpeechBrain](https://github.com/speechbrain/speechbrain), [CompareFaces](https://docs.aws.amazon.com/rekognition/latest/dg/faces-comparefaces.html) |

Không dùng workflow Wan 2.2 TI2V‑5B đã khảo sát vì bản này công bố **720p**, trái yêu cầu mọi cảnh nguồn 1080×1920. [Wan 2.2](https://github.com/Wan-Video/Wan2.2).

### Setup một lần

1. **Tài sản diễn viên:** nghệ sĩ tạo từng cá thể số gốc từ MPFB/Blender hoặc sculpt mới, hoàn thiện mesh, skin shader, tóc, rig mặt, viseme, trang phục và bộ biểu cảm. Duyệt render nhiều góc ở 1080×1920. Lưu file .blend, texture, rig version, `character_id` và `voice_id`. Video mẫu cần ba cá thể và trang phục áo dài. MPFB là điểm khởi đầu, **không tự tạo chất lượng điện ảnh**.
2. **Bối cảnh dùng lại:** xây phòng khách Huế, bàn thờ, khay trà, mai, dụng cụ thắp hương. Tách đạo cụ và ánh sáng theo scene template để dùng lại nhưng không khóa kịch bản vào bối cảnh Tết.
3. **Giọng:** tuyển một hoặc nhiều diễn viên trưởng thành có quyền dùng dài hạn theo vai. Giữ WAV sạch và hợp đồng quyền; với vai bé của mẫu có thể dùng diễn viên trưởng thành. Dùng Montreal Forced Aligner với model tiếng Việt để căn transcript vào WAV, rồi ánh xạ âm vị sang viseme của rig; nghệ sĩ phải chỉnh lip sync và diễn xuất ở bản đầu. Nếu dùng ElevenLabs Professional Voice Clone, chính **chủ giọng** phải tạo/xác minh trên tài khoản của họ rồi chia sẻ quyền dùng, không lấy WAV của diễn viên để tự tạo PVC trên tài khoản dự án. [Model tiếng Việt](https://mfa-models.readthedocs.io/en/latest/acoustic/Vietnamese/Vietnamese%20MFA%20acoustic%20model%20v3_0_0.html), [quy tắc PVC](https://elevenlabs.io/docs/help-center/product/voices/voice-cloning/can-i-create-a-professional-voice-clone-of-someone-elses-voice), [chính sách người dưới 18](https://elevenlabs.io/use-policy).
4. **Hạ tầng GPU thuê:** tạo tài khoản, API key, SSH key và volume Runpod; container cố định phiên bản Blender, ComfyUI, Python/CUDA và model. Dùng một GPU **L40S 48GB** để thử workflow hỗn hợp hoặc **A100 80GB** khi cần biên VRAM lớn; giá niêm yết lần lượt **$1,09/giờ** và **$2,09/giờ** trên Secure Cloud, tùy khu vực/còn hàng. [L40S](https://www.runpod.io/gpu-models/l40s), [A100 PCIe](https://www.runpod.io/gpu-models/a100-pcie). LTX‑2.5 yêu cầu tối thiểu 32GB VRAM, khuyến nghị A100/H100 và 64GB RAM host. [Yêu cầu LTX](https://docs.ltx.io/open-source-model/getting-started/system-requirements/).
5. **Render benchmark:** một cảnh cận mặt có thoại, một cảnh ba người, một cảnh macro khói và một packshot; ghi GPU giờ, peak VRAM, thời gian tải model, dung lượng tệp, chất lượng. Không ngoại suy giá cả video từ benchmark Wan 720p.
6. **Orchestration:** n8n nhận ảnh/guideline/kịch bản tùy nhánh, chạy parser/LLM, tạm dừng chờ duyệt brief ở nhánh B, rồi kiểm kịch bản và tài sản. Chỉ sau cổng nội dung, n8n mới tạo/resume Pod, đẩy manifest và tài sản đã duyệt lên volume, gọi ComfyUI /prompt hoặc Blender background CLI, tải kết quả về Ubuntu, chạy ffprobe, sau đó dừng Pod. Trên Runpod, Pod dừng vẫn có thể tính phí volume; không để Pod chạy chờ duyệt. [Quản lý Pod](https://docs.runpod.io/pods/manage-pods).
7. **Schema/SOP:** phiên bản hóa `brand_spec`, `brief_proposal`, `approved_brief`, `script`, `render_manifest`, prompt và checklist QA; tạo validator để claim/thời lượng/quyền tài sản sai thì dừng trước khi thuê GPU.

Lệnh render minh họa trên Pod, với kích thước và FPS đã lưu trong file .blend:

~~~bash
blender -b scene.blend -E CYCLES -o /workspace/render/frame_##### -F PNG -a
~~~

Blender hỗ trợ render headless bằng -b/-a; ComfyUI nhận workflow tại POST /prompt và trả kết quả qua /history/{prompt_id}. Pod được dừng bằng API hoặc CLI sau khi tải đủ file. [Blender CLI](https://docs.blender.org/manual/en/latest/advanced/command_line/render.html), [ComfyUI API](https://docs.comfy.org/development/comfyui-server/comms_routes), [Runpod Pod API](https://docs.runpod.io/pods/manage-pods).

### Chạy mỗi video

Sơ đồ đặt cổng duyệt **trước** bước thuê GPU. Cảnh có mặt diễn viên tái sử dụng đi theo mesh/rig cố định; cảnh phụ chỉ dùng model tạo sinh khi không làm thay danh tính.

~~~text
[G1 Producer · n8n nhận ảnh/guideline/kịch bản nếu có]
                           ↓
[G2 Brand agent · parser/OCR + LLM → brand_spec/product_facts có nguồn]
                           ↓
          ┌─ Có kịch bản ─→ [G3 Script QA · giữ bản gốc] ────────┐
          │                                                    │
          └─ Chỉ ảnh + guideline → [G4 Brief agent · đề xuất]   │
                                           ↓                   │
                                    [H1 Người dùng duyệt brief] │
                                           ↓                   │
                                    [G5 Scriptwriter · viết mới]┘
                                                              ↓
                [G6 QA/Cost · claim + timing + tài sản + ngân sách]
                                                              ↓
            [G7 Cast/Audio · character_id/voice_id + animatic]
                                                              ↓
               [G8 Render planner · manifest + GPU estimate]
                                                              ↓
             [G9 Runpod agent · cấp GPU sau cổng kiểm]
                                                              ↓
             ┌─ Có mặt diễn viên → [G10 Motion · Blender/rig] ─┐
             └─ Cảnh phụ → [G11 Atmosphere · ComfyUI/LTX] ──────┘
                                                              ↓
             [G12 Product/Editor · PNG gốc + FFmpeg]
                                                              ↓
             [G13 QA/Cost · ffprobe + face/voice + dừng Pod]
                                                              ↓
                              [H2 Người dùng duyệt bản nháp]
~~~

| Bước | Agent/người chịu trách nhiệm | Công cụ hoặc plugin thực thi | Skill/SOP cần cấu hình; đầu ra/cổng |
|---|---|---|---|
| G1 | Producer agent | n8n Form/Webhook/folder trigger + PostgreSQL | `intake-routing`: job ID, nhánh A/B, nguồn ảnh, quyền tài sản |
| G2 | Brand/Product agent | Parser/OCR theo định dạng + Responses API | `brand-extraction`: brand_spec, product_facts, claim_allowlist, dẫn chiếu và điều chưa biết |
| G3 | Script QA agent | Structured Outputs + validator mã | `script-preservation`: kiểm kịch bản gốc với guideline, giữ nguyên thoại; lỗi cứng hỏi người dùng |
| G4 | Brief agent | Responses Structured Outputs | `brief-proposal`: nêu rõ dữ kiện, đề xuất và phần chưa xác định |
| H1 | Người dùng | n8n Wait on Form/Webhook có xác thực | Sửa/duyệt approved_brief; từ chối quay lại G4; chưa duyệt thì không viết kịch bản hoặc thuê GPU |
| G5 | Scriptwriter agent | Responses Structured Outputs | `script-drafting`: kịch bản mới có cảnh/thoại/timecode/cast, bám brief |
| G6 | Script QA + Cost agent | Validator mã, LLM kiểm chéo, catalog | `script-validation`: claim có nguồn, thoại vừa slot, quyền tài sản, trần chi phí; dừng nếu lỗi |
| G7 | Cast/Audio agent | Character/voice catalog, WAV + Montreal Forced Aligner tiếng Việt + viseme mapping | `cast-reuse`: lấy đúng mesh/rig/giọng mỗi diễn viên; căn thoại và dựng animatic, kiểm tay cảnh cận |
| G8 | Render Planner agent | n8n Code node + Blender scene templates | `render-planning`: gán rig, bối cảnh, animation asset, cảnh phụ, GPU giờ ước tính; tài sản mới tạo task cho nghệ sĩ |
| G9 | Infrastructure agent | Runpod API/CLI + volume | `gpu-lifecycle`: chỉ bật Pod sau G6–G8; ghi thời gian/chi phí và job ID |
| G10 | Motion agent | Blender headless, MPFB/rig đã duyệt | `character-render`: cùng mesh/rig cho cảnh thấy mặt, render 1080×1920, lip sync |
| G11 | Atmosphere agent | ComfyUI API + LTX‑2.5 open weights | `atmosphere-render`: khói/nền/đạo cụ không đổi danh tính; chỉ nhận clip nguồn 1080×1920 |
| G12 | Product + Editor agent | PNG sản phẩm gốc + FFmpeg | `exact-packshot`: ghép sản phẩm, nhạc, thoại, color grade và MP4 nháp |
| G13 | QA/Cost agent | ffprobe, checksum, faster-whisper; SpeechBrain/Rekognition nếu đã hiệu chuẩn; Runpod API | `draft-qa`: báo lỗi/cost, retry trong hạn mức; so khớp mesh/rig theo ID, tải kết quả rồi dừng Pod |
| H2 | Người dùng | Form/link duyệt nháp | Duyệt hoặc yêu cầu sửa theo cảnh; không tự xuất bản |

Ở nhánh A, G3 không viết lại brief hoặc thoại. Ở nhánh B, G5 có thể sửa bản tự viết trước render để đạt nhịp đã duyệt. Nếu kịch bản yêu cầu hành động, bối cảnh hoặc diễn viên chưa có tài sản tương ứng, G8 tạo nhiệm vụ sản xuất tài sản; **không giả định** Blender có sẵn chuyển động điện ảnh cho mọi kịch bản.

### Chi phí và giới hạn

**Chi phí vận hành/video:** GPU giờ thực tế × $1,09 (L40S) hoặc × $2,09 (A100 PCIe), cộng volume/storage, truyền dữ liệu nếu có, nhạc/giọng và nhân sự. Nhánh B cộng thêm LLM trích guideline/brief/kịch bản và công duyệt brief; nhánh A chỉ có chi phí kiểm kịch bản. Chưa có benchmark trên kịch bản này nên **không có cơ sở báo số giờ GPU**. Phí GPU được đo riêng theo giai đoạn dựng diễn viên, render 3D, tạo cảnh phụ và sửa cảnh.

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

Sản lượng dự kiến mỗi tháng; chọn tính cả nhân sự hay chỉ phí dịch vụ; báo giá/nguồn lực tạo diễn viên số và bối cảnh; phí và phạm vi quyền của diễn viên lồng tiếng; định dạng/độ dài guideline để đo token/giờ kiểm; bản ảnh sản phẩm lớn hơn nếu packshot gần; tiêu chuẩn lỗi chấp nhận ở bản nháp; chính sách giữ dữ liệu trên nhà cung cấp. Với nhánh B còn cần brief đã duyệt và kịch bản mới để xác định số cảnh. Không có những số này, mọi “tổng chi phí sản xuất một video” sẽ là giả định thiếu căn cứ.

## 9. Rà soát lựa chọn công cụ cho từng công đoạn

**Trạng thái đánh giá:** các bảng dưới đây là lựa chọn kỹ thuật có căn cứ từ tài liệu nhà cung cấp/repo, **chưa phải kết quả so sánh chất lượng trên video của dự án**. “Ưu tiên thử” nghĩa là có lý do để chạy pilot trước; “chưa chốt” nghĩa là một điều kiện cứng còn thiếu bằng chứng. Không gọi công cụ nào là “phù hợp nhất” tuyệt đối khi chưa kiểm file cảnh nguồn, danh tính xuyên video, tiếng Việt và chi phí thực tế.

### PA1 — SaaS: so sánh LTX Studio với InVideo và Creatify

| Công đoạn | Ưu tiên thử / công cụ đang thiết kế | Lý do và giới hạn quyết định |
|---|---|---|
| Nhận ảnh, guideline, brand memory | **InVideo Agent Two** ưu tiên pilot; LTX Studio + n8n/LLM là bản thiết kế hiện tại | InVideo công bố nhận brand book, sản phẩm và kịch bản trong project memory; LTX Elements mạnh về tài sản hình nhưng trích guideline/brief duyệt cần lớp ngoài. [InVideo ad films](https://invideo.io/make/ai-ad-films/), [LTX Elements](https://help.ltx.io/hc/en-us/articles/33578393195922-Introduction-to-Elements) |
| Đề xuất brief, duyệt, viết kịch bản | **n8n Wait + Responses** nếu cần cổng duyệt có log và dữ liệu cấu trúc; InVideo co-writer là ứng viên UI | InVideo công bố hỗ trợ viết script từ proposition, nhưng chưa xác minh cơ chế xuất `approved_brief`/API để chạy không giám sát sau duyệt. [InVideo ad films](https://invideo.io/make/ai-ad-films/), [n8n Wait](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.wait/) |
| Tạo/lưu diễn viên và giọng | **InVideo casting/context** ưu tiên pilot; **LTX Elements** đối chứng | InVideo công bố character sheet được duyệt và giọng gắn với nhân vật; LTX Elements có thể dùng lại ảnh nhưng phạm vi project, Brand Kit Enterprise mới dùng chung ở mức tổ chức. Cả hai cần thử nhiều video và kiểm điều khoản vai cụ thể. [InVideo filmmaking](https://invideo.io/make/ai-filmmaking/), [LTX Elements](https://help.ltx.io/hc/en-us/articles/33578393195922-Introduction-to-Elements) |
| Storyboard, cảnh phim, dựng nháp | **Chưa chốt SaaS** giữa InVideo và LTX | Cả hai công bố làm phim nhiều cảnh; chưa có bằng chứng công khai đủ để khẳng định **mọi clip nguồn** xuất 1080×1920. InVideo gói có model 1080p không đồng nghĩa mọi cảnh nguồn đúng 1080. [InVideo pricing](https://invideo.io/pricing/), [LTX Storyboard](https://ltx.io/studio/platform/ai-storyboard-generator) |
| Packshot đúng nguyên bản, QA | **PNG gốc + FFmpeg/ffprobe ngoài SaaS** | Cam kết “sản phẩm nhất quán” của vendor chưa thay thế được kiểm logo/chữ/bố cục chính xác. Cần tải file nguồn để kiểm; nếu SaaS không cho tải, không đạt tiêu chí dự án. [ffprobe](https://ffmpeg.org/ffprobe.html) |

**Kết luận PA1:** nên thử InVideo trước vì phạm vi công bố gần quy trình khép kín hơn LTX; giữ LTX làm đối chứng cho chất phim và điều khiển cảnh. [Creatify Ad Agent](https://help.creatify.ai/en/articles/17323796-ad-agent) nhận ảnh, viết concept/script và tạo quảng cáo, nhưng chưa thấy bằng chứng tốt hơn hai công cụ trên cho câu chuyện điện ảnh nhiều diễn viên với cảnh nguồn 1080×1920. Chưa thay kiến trúc PA1 trong tài liệu trước khi pilot. Chính sách vai của từng nhà cung cấp phải kiểm theo video cụ thể; không lấy một vai của mẫu làm quy tắc cho toàn thư viện.

### PA2 — API trên máy Ubuntu hiện có

| Công đoạn | Công cụ ưu tiên | Đối chứng/giới hạn |
|---|---|---|
| Điều phối, cổng duyệt, retry | **n8n + PostgreSQL + Wait node** | Có form/webhook tạm dừng workflow để duyệt brief; template cộng đồng chỉ là khung, không đáp ứng sẵn các tiêu chí của dự án. [n8n Wait](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.wait/), [template #3121](https://n8n.io/workflows/3121-ai-powered-short-form-video-generator-with-openai-flux-kling-and-elevenlabs/) |
| Trích guideline và ảnh sản phẩm | **PyMuPDF/Tesseract theo định dạng + Responses File Inputs/vision** | PDF được API đưa cả chữ và ảnh trang vào model; file không phải PDF có thể mất ảnh nhúng, nên parser/convert cần chọn khi biết định dạng guideline. OCR tiếng Việt dùng dữ liệu `vie`; kết quả vẫn phải đối chiếu ảnh gốc. [File Inputs](https://developers.openai.com/api/docs/guides/file-inputs), [Tesseract data](https://github.com/tesseract-ocr/tessdoc/blob/main/Data-Files.md) |
| Brief và kịch bản có cấu trúc | **Responses Structured Outputs + validator mã** | Chọn làm baseline vì có JSON Schema cho `brief_proposal`/`script` và đầu vào file/ảnh trong cùng hệ API. Chưa chọn model hay khẳng định chất viết tiếng Việt tốt nhất trước khi có guideline và bài chấm mẫu. [Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs) |
| Ảnh tham chiếu diễn viên/cảnh | **FLUX.2 Pro multi-reference** để thử | API hỗ trợ nhiều ảnh tham chiếu và kích thước tùy chọn, thuận cho tạo still. Chưa chứng minh cùng khuôn mặt qua nhiều góc/video; ảnh/LoRA không là khóa danh tính cứng. [FLUX.2 Pro](https://fal.ai/models/fal-ai/flux-2-pro/edit) |
| Clip nguồn dọc 1080×1920 | **LTX‑2.5 API image-to-video** | Tài liệu giá ghi trực tiếp độ phân giải `1080x1920`; phải thử tải clip để xác nhận. Không dùng Runway image-to-video `auto_1080p` làm thay thế cho yêu cầu nguồn vì tài liệu API nói nó render 720p rồi upscale. [LTX pricing](https://docs.ltx.io/pricing/), [Runway changelog](https://docs.dev.runwayml.com/api-details/api_changelog/) |
| Giọng tái sử dụng | **WAV diễn viên đã ký quyền** cho mẫu; TTS/PVC là tùy chọn sau xác minh | Giữ `voice_id` và bản thu mẫu. ElevenLabs PVC của diễn viên khác phải do chính chủ giọng tạo/xác minh và chia sẻ quyền, dự án không tự clone trên tài khoản mình. [ElevenLabs PVC](https://elevenlabs.io/docs/help-center/product/voices/voice-cloning/can-i-create-a-professional-voice-clone-of-someone-elses-voice) |
| Dựng, sản phẩm, QA | **FFmpeg/ffprobe** + faster-whisper; SpeechBrain/Rekognition chỉ là bộ lọc ứng viên | FFmpeg ghép PNG thật và kiểm kích thước; ASR kiểm thoại; điểm mặt/giọng có sai số nên cần hiệu chuẩn và người duyệt. [ffprobe](https://ffmpeg.org/ffprobe.html), [faster-whisper](https://github.com/SYSTRAN/faster-whisper), [CompareFaces](https://docs.aws.amazon.com/rekognition/latest/dg/faces-comparefaces.html), [SpeechBrain](https://github.com/speechbrain/speechbrain) |

**Kết luận PA2:** đây là stack API rõ nhất để tự động đến bản nháp với độ phân giải nguồn kiểm được, nhưng **chưa đạt chứng cứ giữ mặt cứng** cho mọi diễn viên. Nếu pilot danh tính không đạt ngưỡng người dùng đặt, phải thay tuyến cảnh có người bằng tài sản rig của PA3 hoặc bỏ PA2; QA không thể biến ảnh tham chiếu thành bảo đảm tuyệt đối.

### PA3 — GPU thuê và diễn viên 3D cố định

| Công đoạn | Công cụ ưu tiên | Đối chứng/giới hạn |
|---|---|---|
| Brief, kịch bản, duyệt | **Cùng n8n + Responses + validator của PA2** | Không thuê GPU khi còn chờ duyệt brief hoặc còn lỗi claim/thời lượng; công đoạn này chạy trên máy điều phối. |
| Tạo và khóa danh tính diễn viên | **Blender + mesh/rig gốc do nghệ sĩ hoàn thiện**; MPFB chỉ làm điểm khởi đầu | Cùng file mesh/rig/texture cho mọi video là cách khóa tài sản mặt có thể kiểm phiên bản. Character Creator 5 chỉ hỗ trợ Windows, không khớp máy Linux đã cho. MetaHuman/Unreal trên Linux cần thẩm định plugin, phần cứng và quyền trước khi cân nhắc thay. [Blender CLI](https://docs.blender.org/manual/en/latest/advanced/command_line/render.html), [Character Creator 5](https://faq.reallusion.com/en/Product/Character-Creator/Character_Creator_5), [MetaHuman plugins](https://dev.epicgames.com/documentation/metahuman/plugins-overview) |
| Thoại, lip sync tiếng Việt | **WAV cố định + Montreal Forced Aligner tiếng Việt + ánh xạ viseme của rig** | MFA có model tiếng Việt cho forced alignment, nhưng không tự tạo diễn xuất mặt điện ảnh; cần nghệ sĩ hiệu chỉnh cảnh cận. [MFA tiếng Việt](https://mfa-models.readthedocs.io/en/latest/acoustic/Vietnamese/Vietnamese%20MFA%20acoustic%20model%20v3_0_0.html) |
| Cảnh có mặt, cảnh phụ | **Blender headless** cho diễn viên; **ComfyUI + LTX‑2.5** cho cảnh phụ | Blender render được qua CLI trên Linux; ComfyUI là tích hợp LTX được nhà cung cấp khuyến nghị, nhưng LTX‑2.5 cần NVIDIA VRAM tối thiểu 32GB và RAM host tối thiểu 32GB, khuyến nghị 64GB. [Blender CLI](https://docs.blender.org/manual/en/latest/advanced/command_line/render.html), [LTX ComfyUI](https://docs.ltx.io/open-source-model/integration-tools/comfy-ui/), [yêu cầu LTX](https://docs.ltx.io/open-source-model/getting-started/system-requirements/) |
| Cấp/dừng GPU và dữ liệu | **Runpod Pod API/CLI + volume** | Phù hợp vì có thao tác tạo, dừng Pod bằng CLI; cần đo thời gian tải model/render và phí storage. Chưa đủ benchmark để nói Runpod rẻ nhất so với nơi thuê GPU khác. [Runpod Pods](https://docs.runpod.io/pods/manage-pods), [billing](https://docs.runpod.io/accounts-billing/billing) |
| Ghép và QA | **FFmpeg/ffprobe + checksum mesh/rig/voice + faster-whisper** | Kiểm file tài sản đúng ID quyết định hơn điểm nhận diện mặt trong PA3; kiểm bằng mắt/tai vẫn cần cho diễn xuất, lip sync và chất phim. |

**Kết luận PA3:** Blender + rig cố định là lựa chọn vận hành phù hợp nhất đã tìm được cho **máy điều phối Linux + GPU thuê** và yêu cầu danh tính tài sản, nhưng không tự tạo con người giống thật. Chất phim và tốc độ phụ thuộc nghệ sĩ, animation asset và benchmark GPU; Runpod là lựa chọn khả thi, chưa được chứng minh là nơi thuê rẻ nhất.

### Cổng chốt công cụ sau nghiên cứu

1. **SaaS:** tạo ít nhất hai video dùng lại cùng diễn viên; yêu cầu tải từng clip nguồn; kiểm `ffprobe` 1080×1920, mặt/giọng, chữ bao bì và quyền dùng vai. Nếu không tải/kiểm nguồn được, loại cho yêu cầu hiện tại.
2. **API:** chạy cùng bốn cảnh mẫu trên LTX API và FLUX.2, ghi số ảnh tham chiếu, chi phí từng call, số lần retry và tỷ lệ cảnh giữ đúng từng `character_id`/`voice_id`. Thử bộ QA mặt/giọng trên bộ ảnh/giọng chuẩn trước khi đặt ngưỡng tự động.
3. **GPU thuê:** benchmark một cảnh cận mặt có thoại, một cảnh nhiều người, một cảnh phụ và packshot; ghi giờ GPU, VRAM, RAM, chi phí volume và công nghệ sĩ. Chỉ sau đó mới có giá/video có căn cứ.
