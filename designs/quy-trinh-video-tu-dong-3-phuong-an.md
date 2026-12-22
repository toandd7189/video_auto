# Thiết kế quy trình tự động hóa video quảng cáo — năm phương án

**Phiên bản:** 1.5 · **Ngày đối chiếu nguồn và giá:** 23/12/2026 · **Trạng thái:** quy trình chuẩn đã thiết kế; nền tảng và chất lượng đầu ra chưa được pilot

## 1. Mục tiêu, dữ liệu đã biết và giới hạn

Hệ thống có **hai nhánh đầu vào**: (A) kịch bản đã có + ảnh sản phẩm + brand guideline; hoặc (B) chỉ ảnh sản phẩm + brand guideline. Nhánh A coi brief đã hoàn thành, không có bước duyệt brief/kênh; hệ thống QA kịch bản rồi dựng dọc 1080×1920. Nhánh B đề xuất brief gồm thời lượng và kênh phát hành để người phụ trách duyệt, sau đó tự viết kịch bản và dựng. Cả hai tạo **video hoàn chỉnh để người phụ trách duyệt**, không tự xuất bản. Mọi **cảnh nguồn đưa vào timeline và file nháp** phải là **1080×1920, 9:16**. Cảnh 720p rồi upscale không đạt yêu cầu này. Đầu ra phải có chất phim điện ảnh, theo hướng footage người thật hoặc AI mô phỏng quay thật; không dùng phong cách hoạt hình và không dùng nhân vật CGI/3D. Tính liên tục khuôn mặt/giọng của diễn viên AI vẫn là tiêu chí QA cần pilot.

Máy điều phối hiện có: Ubuntu 24.04.5, AMD Ryzen 9 9900X (12 nhân/24 luồng), khoảng 32GB RAM, 850GB SSD còn trống, GPU tích hợp AMD. **Không tính phương án mua hoặc lắp GPU.** Máy này phù hợp điều phối, lưu tài sản, FFmpeg và kiểm tra; các tác vụ tạo hình nặng dùng SaaS/API hoặc GPU thuê.

Ví dụ kiểm tra thiết kế: [kịch bản 30 giây, 19 cảnh](../products/khoi-lam-nhang-cung-dinh/script/kich-ban-quang-cao-tet-30s.md) và [7 PNG sản phẩm](../products/khoi-lam-nhang-cung-dinh/assets/). Video mẫu dùng ba vai bà, mẹ, bé gái 8–10 tuổi; **chỉ riêng video mẫu này phải giữ nguyên vai bé và lời thoại của kịch bản đã có**. Một diễn viên lồng tiếng trưởng thành có thể diễn giọng bé. Các ảnh sản phẩm hiện đều **1254×1254**. Chúng là tài sản để ghép vào cảnh 1080×1920, không phải cảnh nguồn 9:16. Không được yêu cầu model vẽ lại logo, chữ hoặc bao bì; nếu cần phóng hộp quá kích thước hữu dụng của PNG thì phải xin ảnh sản phẩm lớn hơn. **Chưa có brand guideline thực tế được cung cấp**, nên phần nhánh B dưới đây là thiết kế quy trình, chưa phải brief Khói Lam.

**Ranh giới kỹ thuật:** model tạo sinh dùng ảnh tham chiếu/LoRA có thể đổi chi tiết mặt hoặc giọng giữa các lần tạo; chưa có phương án AI nào được chứng minh giữ danh tính tuyệt đối trong dự án này. Chất lượng diễn xuất, ánh sáng, chất quay thật và lip sync phải được duyệt bằng hình/âm thanh. Cả năm phương án phải qua cùng một cổng phong cách điện ảnh; phương án dùng GPU tự chạy cũng không được biến thành tuyến hoạt hình/nhân vật CGI.

### Những điều chưa được quyết định

- Số video mỗi tháng và mức ngân sách nhân sự; vì vậy chi phí dựng diễn viên, diễn viên lồng tiếng, họa sĩ, nhạc và kiểm duyệt được để thành biến riêng, không tự điền số.
- Danh tính, tạo hình, trang phục chuẩn và giọng của từng diễn viên số mới cần được duyệt trước khi trở thành tài sản dùng lại; thư viện có thể mở rộng qua nhiều video.
- Chính sách nhà cung cấp đối với nhân vật bé gái hư cấu, giống người thật phải được thử trên một cảnh hợp lệ trước khi ràng buộc cả quy trình vào nhà cung cấp đó.
- Chưa có bằng chứng công khai đủ để khẳng định LTX Studio có API điều khiển toàn bộ project hoặc xuất mọi clip 1080×1920 trên gói cụ thể. Phương án 1 có cổng kiểm chứng riêng.

## 2. Tiêu chí chấp nhận áp dụng cho cả năm phương án

1. Từng clip nguồn/video render đưa vào timeline có width=1080, height=1920; khung hình đúng 9:16, FPS được thống nhất trước dự án (đề xuất **24 FPS** cho thử nghiệm, có thể đổi theo yêu cầu phát hành).
2. Lời thoại gốc và chữ trên bao bì không bị AI sửa. Với cảnh mẫu, cảnh 16 chỉ dài **1,1 giây** nhưng có cả câu chúc; phải thu thử và trình người duyệt thay đổi nhịp cảnh, không tự cắt chữ.
3. Mọi cảnh thấy mặt đối chiếu với bộ ảnh chuẩn của đúng diễn viên; cùng giọng vai qua video. Không dùng mặt hoặc mẫu giọng của người thật không có quyền sử dụng.
4. Ảnh hộp thật được ghép sau bước tạo cảnh; mặt hộp phải đọc được trong cảnh 5, 18, 19; hộp chỉ ở bàn phụ, không đặt lên bàn thờ.
5. Cảnh châm hương chỉ có người lớn cầm lửa; bé ở ngoài tầm lửa. Không thêm tuyên bố sản phẩm chưa được xác thực.
6. Bản nháp gồm MP4, manifest phiên bản tài sản, báo cáo chi phí, báo cáo QA và danh sách điểm cần người duyệt. Chỉ chuyển trạng thái sang “đã duyệt” sau thao tác của người phụ trách.
7. Ở nhánh B, chỉ chạy bước viết kịch bản sau khi brief được người phụ trách duyệt. Kịch bản tự viết phải bám brief được duyệt, có thời lượng/thoại khả thi và không thêm claim không có nguồn. Ở nhánh A, giữ nguyên kịch bản đã có; mâu thuẫn với guideline hoặc thiếu dữ kiện bắt buộc phải báo người phụ trách trước khi dựng.
8. Mỗi phương án triển khai phải có sơ đồ luồng riêng. Mỗi node trong sơ đồ phải có đúng một hàng đối chiếu ghi agent/subagent hoặc người phụ trách, tool/plugin/API thực thi, skill/SOP, đầu vào/đầu ra và cổng dừng. Không để node trong sơ đồ thiếu người phụ trách hoặc cách thực thi.
9. Bản đưa duyệt phải trông như cảnh quay người thật hoặc AI mô phỏng quay thật, có ngôn ngữ máy quay/ánh sáng/màu điện ảnh; loại phong cách cartoon, minh họa và nhân vật CGI/3D. QA ghi lỗi theo cảnh và chặn bản dựng không đạt.

Lệnh kiểm tra cuối mỗi cảnh: 

~~~bash
ffprobe -v error -select_streams v:0 \
  -show_entries stream=width,height,r_frame_rate \
  -of default=noprint_wrappers=1 shot_001.mp4
~~~

## 3. Quy trình chuẩn khép kín từ tài sản đến video duyệt

Quy trình chuẩn là **một luồng nghiệp vụ chung** cho cả hai nhánh đầu vào. SaaS, API hoặc model video tự chạy có thể thay đổi, nhưng không được bỏ các cổng nội dung, phong cách quay thật, độ phân giải, quyền sử dụng và kiểm tra cuối. “Tự động khép kín” nghĩa là hệ thống đi từ nhận tài sản đến bản dựng, tự kiểm tra và lặp sửa theo góp ý; người dùng duyệt brief ở nhánh B và duyệt video cuối ở cả hai nhánh. Hệ thống dừng để hỏi người dùng khi dữ kiện chưa rõ, claim chưa có nguồn hoặc các đầu vào mâu thuẫn. Sơ đồ này mô tả logic nghiệp vụ; các sơ đồ PA1–PA5 bên dưới phải hiện thực hóa node bằng tool, skill/SOP và agent/subagent cụ thể, có bảng đối chiếu từng node.

~~~text
[S1 Nhận ảnh sản phẩm + brand guideline + kịch bản tùy chọn]
                           ↓
[S2 Kiểm file, quyền, checksum và lập hồ sơ tài sản]
                           ↓
[S3 Trích brand_spec + product_facts + nguồn/điều chưa rõ]
                           ↓
       ┌─ Có kịch bản ─→ [A1 QA, giữ nguyên kịch bản] ──────────┐
       │                                                       │
       └─ Không có ────→ [B1 Đề xuất brief + thời lượng/kênh]   │
                                  ↓                            │
                         [H1 Người dùng duyệt brief]           │
                                  ↓                            │
                         [B2 Viết kịch bản] ────────────────────┘
                                                               ↓
[S4 QA nội dung/claim/nhịp → S5 storyboard + scene_manifest]
                           ↓
[S6 Tạo cảnh nguồn 1080×1920 + lồng sản phẩm/brand asset gốc]
                           ↓
[S7 Dựng, âm thanh, phụ đề, color và render bản nháp]
                           ↓
[S8 QA tự động + báo cáo → lỗi thì retry có giới hạn]
                           ↓
              [H2 Người dùng duyệt video hoàn chỉnh]
                    ├─ Góp ý theo cảnh → quay lại S6/S7/S8
                    └─ Duyệt → lưu bản đã duyệt, không tự xuất bản
~~~

| Bước | Xử lý chuẩn | Đầu ra / điều kiện chuyển tiếp |
|---|---|---|
| S1–S2 | Nhận ảnh sản phẩm, brand guideline, và kịch bản nếu có; kiểm định dạng, file hỏng, quyền sử dụng, checksum, độ nét và tài sản logo/packshot. | `input_manifest` có nguồn và version. Thiếu tài sản bắt buộc hoặc quyền dùng chưa rõ thì dừng và hỏi. |
| S3 | Đọc chữ, bảng, hình, logo, màu và quy tắc trong guideline; trích thông tin sản phẩm chỉ từ nguồn được cung cấp. | `brand_spec`, `product_facts`, `claim_allowlist` và dẫn chiếu nguồn. Tách rõ dữ kiện, đề xuất và phần chưa biết. |
| A1 — có kịch bản | So kịch bản với guideline, dữ kiện, thời lượng và ảnh sản phẩm. Giữ nguyên câu chữ kịch bản; không tự sửa khi có xung đột. Không duyệt brief/kênh trung gian. | Script QA pass thì đi tiếp; mâu thuẫn/thiếu dữ kiện bắt buộc thì gửi câu hỏi, chờ trả lời rồi tiếp tục. |
| B1–H1 — chưa có kịch bản | Tạo brief có mục tiêu, khán giả, thông điệp, CTA, giọng điệu/hình ảnh, claim có thể dùng và đề xuất thời lượng/kênh. | `brief_proposal`; chưa chạy viết kịch bản hoặc tạo cảnh cho đến khi người dùng duyệt/sửa thành `approved_brief`. |
| B2 | Viết kịch bản dựa trên brief đã duyệt; chia cảnh, thoại, thời lượng và ý định hình ảnh. | `script` cùng `script_QA`; không thêm claim ngoài `claim_allowlist`. |
| S4–S5 | QA kịch bản ở cả hai nhánh; đo độ dài thoại; lập storyboard và manifest từng cảnh gồm vai/giọng, hành động, camera, sản phẩm, nguồn asset, kích thước và ngân sách. | `scene_manifest` được kiểm schema và quy tắc nghiệp vụ. Cảnh mơ hồ hoặc không vừa thời lượng thì hỏi/sửa trong phạm vi được duyệt. |
| S6–S7 | Chọn tuyến tạo từng cảnh theo khả năng đã pilot; dùng lại đúng `character_id`/`voice_id`. Ghép ảnh sản phẩm/logo gốc sau tạo sinh khi cần giữ chữ và bao bì chính xác; dựng timeline, nhạc, thoại, phụ đề và màu. | Mọi clip nguồn và bản nháp là 1080×1920. Không chấp nhận nguồn 720p được upscale. Retry có giới hạn; lỗi chưa giải được phải báo. |
| S8 | Kiểm kích thước/FPS/codec, thời lượng, âm thanh, transcript, chữ/claim, asset sản phẩm, tính liên tục nhân vật, chất nhìn như footage điện ảnh, chi phí và file hỏng; ghi lỗi theo scene ID. | `qa_report`, `cost_report`, MP4 và manifest/version. Cảnh lỗi cứng/phong cách hoạt hình/CGI không được qua H2. |
| H2 — duyệt cuối | Gửi MP4 và báo cáo để người dùng duyệt hoặc trả góp ý theo timestamp/scene. | Góp ý quay lại đúng cảnh, dựng lại và QA lại; giữ version trước. Khi được duyệt mới đánh dấu bản duyệt. Không tự đăng/xuất bản. |

### Luật dừng và lưu dấu

- Bất kỳ bước nào không phân biệt được dữ kiện với suy luận, gặp claim thiếu căn cứ, guideline mâu thuẫn hoặc yêu cầu chưa đủ thông tin đều chuyển job sang `needs_user_input`; không tự điền và không chạy các bước tốn phí phía sau.
- Lưu nguyên bản đầu vào và version đầu ra. Mỗi lần tạo lại phải ghi scene, model/công cụ, prompt/SOP version, attempt, chi phí và lý do retry để có thể lặp lại hoặc hoàn tác.
- Brief được duyệt ở nhánh B là căn cứ cho kịch bản; H2 là cổng duyệt video. Ý kiến sửa ở H2 không tự biến thành claim sản phẩm mới hoặc thay đổi brief; nếu làm đổi thông điệp thì quay lại xin duyệt brief.

## 4. Kiến trúc dữ liệu và phân công agent/subagent chung

Đây là **các vai trò trong quy trình đề xuất**, không phải các agent đang được chạy trong dự án này. “Skill/SOP” bên dưới là prompt, schema và checklist dự kiến được quản lý phiên bản khi triển khai; **chưa có skill tự động nào được cài đặt** cho pipeline Linux. Các plugin/skill của phiên chat không mặc nhiên là thành phần chạy không giám sát trên máy chủ.

| Giai đoạn | Agent/subagent | Đầu vào → đầu ra | Cổng dừng |
|---|---|---|---|
| Nhận việc | Producer/Orchestrator | Kịch bản nếu có, thư mục sản phẩm, guideline → job_id, nhánh A/B, giới hạn chi phí | Thiếu tài sản hoặc quyền dùng |
| Trích xuất thương hiệu | Brand/Product agent | Ảnh, guideline → brand_spec có nguồn, product_facts, claim_allowlist và điều chưa biết | Dữ kiện/claim không có nguồn hoặc guideline mâu thuẫn |
| Đề xuất brief (chỉ B) | Brief agent | brand_spec, product_facts → brief_proposal với mục cần quyết định | Chưa có người duyệt brief |
| Viết kịch bản (chỉ B) | Scriptwriter agent | approved_brief → kịch bản mới, lời thoại, thời lượng, shot intent | Claim sai, thiếu thời lượng, vượt brief |
| Phân tích kịch bản (A/B) | Script & Timing agent | Kịch bản đã có hoặc mới viết → scene manifest: vai, thoại, đạo cụ, thời gian, loại cảnh | Thoại không vừa slot, cảnh mơ hồ |
| Diễn viên | Cast & Continuity | Character bible, ảnh tham chiếu, voice asset và wardrobe → character_id/voice_id/version | Mặt/giọng chưa duyệt |
| Âm thanh | Voice & Sound | Bản thu trưởng thành, nhạc có quyền → WAV theo vai, timecode, nhạc | Giọng khác vai, quyền dùng không rõ |
| Hình ảnh | Shot Planner/Generator | Manifest + tài sản khóa → plate, clip 1080×1920 | Sai kích thước, sai người/đạo cụ |
| Dựng | Editor | Clip, WAV, sản phẩm thật → draft MP4 1080×1920 | Thiếu clip, sai đồng bộ |
| Kiểm duyệt máy | QA & Cost | Draft + manifest → qa.json, chi phí thực tế, lỗi theo cảnh | Lỗi nghiêm trọng hoặc vượt ngân sách |
| Kiểm duyệt người | Human approver | Draft + báo cáo → duyệt / yêu cầu sửa theo cảnh | Không tự xuất bản |

Đề xuất cấu trúc dữ liệu dùng chung:

~~~text
catalog/
  characters/<character_id>/<version>/  # ảnh chuẩn, trang phục, quyền dùng, nguồn tham chiếu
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

Mỗi scene manifest cần ít nhất: scene_id, thời gian, lời thoại nguyên văn, speaker_id, character_ids, voice_ids, product_asset_ids, frame_type, camera/light/look, required_resolution, tool_route, reference_version, attempt, chi phí và trạng thái QA. Producer không cho job tạo video chạy nếu scene chưa qua kiểm tra thời gian hoặc thiếu tài sản danh tính bắt buộc. Retry dùng cùng manifest và khóa tài sản tham chiếu, có giới hạn lượt để tránh tăng chi phí vô hạn.

**Quy trình âm thanh trước:** thu/nhập bản thoại, đo độ dài, dựng animatic thô, rồi khóa các mốc lời. Với nhánh A, nếu một hành động hoặc câu thoại không vừa thời gian, agent tạo phiếu điều chỉnh nhịp để người phụ trách duyệt, không tự viết lại thoại. Với nhánh B, Scriptwriter được sửa bản tự viết trong phạm vi brief đã duyệt trước khi tạo hình; mâu thuẫn không giải được phải hỏi người duyệt.

**Quy trình danh tính:** tạo hồ sơ từng diễn viên, duyệt ảnh trước/nghiêng/ba phần tư, vóc dáng, tóc, phục trang và giọng; gán `character_id` và `voice_id`, lưu checksum, version và quyền sử dụng. Mọi vai tái sử dụng đều lấy lại cùng hai ID/tham chiếu. Đầu ra AI vẫn có thể đổi mặt hoặc giọng; PA1–PA5 đều cần QA và có thể dừng nếu không đạt ngưỡng danh tính.

**Cách tính đủ chi phí:** video đầu tiên = onboarding guideline + brief/viết kịch bản nếu thuộc nhánh B + tạo cast + tạo bối cảnh + quyền/thu giọng + nhạc + tạo/render cảnh + dựng/QA + phí nền tảng. Video sau chỉ được bỏ hoặc phân bổ phần tài sản thực sự tái sử dụng; kịch bản mới vẫn có thể phát sinh bối cảnh, hành động và lời thoại mới. Không lấy phí model vài USD làm “giá sản xuất một video”.

## 5. Bảng so sánh nhanh

| Phương án | Lớp điều phối/dựng | Model tạo cảnh đề xuất | Độ tự động và cổng còn phải thử | Giá trị chính |
|---|---|---|---|---|
| PA1 — LTX Studio | Studio/Flows + tiền kỳ n8n | Model trong Studio, chưa khóa | API project, tải clip nguồn 1080×1920 | Tiền kỳ và storyboard nhanh |
| PA2 — n8n + API | n8n + FFmpeg | LTX‑2.5 Fast/Pro, FLUX.2 Pro | Kiểm mặt/giọng và cảnh 1080×1920 | API theo giây dễ định lượng |
| PA3 — GPU thuê | n8n + ComfyUI/FFmpeg | LTX‑2.5 open weights | Benchmark giờ GPU, kích thước và chất quay thật | Tự quản lý model/workflow |
| PA4 — OpenMontage | Pipeline YAML + Remotion/FFmpeg | HappyWan 1080p qua fal.ai | Chỉnh cổng duyệt mặc định; pilot clip nguồn | Có sẵn pipeline, skill và QA sản phẩm |
| PA5 — Hypit | Hypit Skill + Runtime/Studio; n8n giữ cổng duyệt | Bach 1.0 Pro 1080p qua HypiHub | Pilot clip nguồn, sửa project và ổn định nhân vật | Dựng có cấu trúc, sửa và tái dùng |

Chưa có quy trình nào được **kiểm chứng trong dự án này** là đáp ứng đồng thời kịch bản linh hoạt, chất phim điện ảnh kiểu quay thật, danh tính mọi diễn viên xuyên video, mọi cảnh nguồn 1080×1920 và tự động đến bản nháp. Phương án 1 dùng bộ dựng SaaS; phương án 2 tái dùng [template n8n có sẵn](https://n8n.io/workflows/3121-ai-powered-short-form-video-generator-with-openai-flux-kling-and-elevenlabs/) và thay các node chưa phù hợp; phương án 3 chạy workflow ComfyUI/LTX trên GPU thuê. PA4 dùng OpenMontage làm lớp điều phối; PA5 dùng Hypit để sản xuất/dựng. [InVideo Agent Two](https://invideo.io/make/ai-ad-films/) vẫn là ứng viên SaaS cần thử riêng, chưa được chọn.

### Tóm tắt phí công cụ/API/GPU cho video 30 giây

| Phương án | Phí trực tiếp ước tính/video | Setup một lần | Nhân công |
|---|---|---|---|
| PA1 — LTX Studio | **$35 ÷ số video/tháng** theo tháng lẻ; hoặc **$28 ÷ số video/tháng** nếu trả $336/năm. Ví dụ tháng lẻ 1/5/10/20 video = $35/$7/$3,50/$1,75. Extra credits và LLM chưa định lượng. | Tách riêng; chưa có đơn giá setup. | Tách riêng theo giờ × đơn giá; nhánh B thêm brief/script. |
| PA2 — LTX API + FLUX | **$13,22–$17,08** phần đã tính cho 1 lượt: 16×6s LTX, 16 still dọc, 500 ký tự TTS. Thêm reference image input, LLM, nhạc, storage và retry. | Tách riêng; chưa có đơn giá setup. | Tách riêng theo giờ × đơn giá; nhánh B thêm brief/script. |
| PA3 — ComfyUI/LTX + L40S thuê | **$1,83–$9,48** theo 1–8 GPU giờ; A100 **$2,83–$17,48**. Chưa benchmark giờ GPU. | Tách riêng; chưa có đơn giá setup. | Tách riêng theo giờ × đơn giá; nhánh B thêm brief/script. |
| PA4 — OpenMontage + fal HappyWan | **~$20,08** theo giá niêm yết: 96 giây cảnh 1080p + giả định token LLM, 500 ký tự TTS, 30 giây nhạc, 12 giây lip sync và ASR. Không gồm still mới, retry, lưu trữ. | Cấu hình hai pipeline YAML, provider, thư viện diễn viên và QA; tách riêng. | QA clip, sửa shot, duyệt; tách riêng. |
| PA5 — Hypit + HypiHub Bach | **~$18,88** quy đổi theo gói nạp 2.000 credits/$15: 96 giây cảnh = 2.400 credits, cộng cùng giả định LLM/TTS/nhạc/lip sync/ASR. Mua credit ban đầu tối thiểu $30 cho hai gói 2.000; credit dư dùng sau. Không gồm retry, lưu trữ. | Cấu hình Hypit Runtime, project template, n8n gate, thư viện diễn viên và QA; tách riêng. | QA clip, sửa project, duyệt; tách riêng. |

PA1 là phân bổ phí tháng; PA2/PA4 là phép tính API; PA3 là kịch bản GPU-hour; PA5 quy đổi credits mua theo gói. Các bảng PA4/PA5 nêu rõ giả định LLM/âm thanh. Không phương án nào đã có số đo pilot hoặc giá trọn gói đã chốt; so sánh số tiền cần đối chiếu cả sản lượng cảnh đạt sau retry.

## 6. PA1 — LTX Studio + Flows: bộ dựng có sẵn, có cổng xác minh

### Công cụ, dịch vụ, tài khoản

- [LTX Studio](https://ltx.io/studio/pricing) gói Standard trở lên để dùng thương mại, Storyboard, Elements và Flows. Standard niêm yết **$35 theo tháng lẻ** hoặc **$336 trả theo năm** (tương đương $28/tháng), có 28.000 credits/tháng. Tài khoản Studio **khác** tài khoản [LTX API](https://help.ltx.io/hc/en-us/articles/32477894635410-What-is-the-LTX-API-and-how-do-I-get-started); mua Studio không kèm credit API.
- [Elements](https://help.ltx.io/hc/en-us/articles/33578393195922-Introduction-to-Elements) cho từng diễn viên dùng lại, bối cảnh, màu và đạo cụ. Tài liệu gợi ý 3–5 ảnh nhiều góc cho mỗi nhân vật; Elements nằm trong từng project, trừ Brand Kit Enterprise.
- [n8n self-host](https://github.com/n8n-io/n8n) + [Wait node](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.wait/) + [OpenAI Responses API](https://developers.openai.com/api/docs/guides/structured-outputs), hoặc LLM khác có JSON Schema, phụ trách trích xuất guideline, đề xuất/duyệt brief và viết kịch bản **trước khi nhập Studio**. Phần này là lớp bổ sung; Studio chưa được xác minh có API project để nhận toàn bộ kết quả tự động.
- FFmpeg/ffprobe trên Ubuntu để kiểm kích thước, ghép PNG sản phẩm, kiểm âm thanh và tạo báo cáo kỹ thuật. Có thể dùng editor trong Studio cho dựng nháp, nhưng vẫn cần kiểm file tải xuống. [faster-whisper](https://github.com/SYSTRAN/faster-whisper) là ứng viên đối chiếu lời tiếng Việt; [Amazon Rekognition CompareFaces](https://docs.aws.amazon.com/rekognition/latest/dg/faces-comparefaces.html) và [SpeechBrain](https://github.com/speechbrain/speechbrain) là ứng viên sàng lọc sai mặt/giọng, chưa được hiệu chuẩn trên diễn viên số của dự án.
- Ổ catalog trên máy Ubuntu để lưu ảnh chuẩn và giọng WAV, không phụ thuộc bản sao trong từng project Studio.

### Setup một lần

1. Mở tài khoản Studio có quyền dùng thương mại; kiểm điều khoản của nhà cung cấp cho các loại vai cần dùng bằng cảnh thử hợp lệ.
2. Tạo thư viện diễn viên mở rộng: mỗi cá thể số gốc có 3–5 ảnh nhiều góc, trang phục chuẩn, `character_id`, `voice_id` và mã version. Duyệt tài sản trước khi dùng trong video. Ba vai của Khói Lam là ba mục đầu tiên nếu chạy video mẫu.
3. Tạo project mẫu 9:16, thêm Character/Location/Style Elements và một Flow chuẩn: script → storyboard → still có Elements → image-to-video → timeline. **Elements không được tag trực tiếp vào text-to-video**; phải đi qua still rồi image-to-video. [Tài liệu Elements](https://help.ltx.io/hc/en-us/articles/33578393195922-Introduction-to-Elements).
4. Chạy một cảnh thử có mặt bé và một cảnh packshot; tải clip nguồn, chạy ffprobe xác nhận 1080×1920, duyệt chất nhìn như cảnh phim người thật và kiểm chính sách nội dung/giọng. Nếu không đạt, PA1 không vượt cổng triển khai.
5. Định nghĩa cách tải clip gốc và export project; ghi lượng credit thực tế từ tài khoản Studio. Chưa có cơ sở để quy đổi credits công khai thành giá cho 19 cảnh.
6. Cài n8n + LLM cho giai đoạn tiền kỳ; định nghĩa schema `brand_spec`, `brief_proposal`, `approved_brief`, `script`, bộ kiểm claim/timecode và form duyệt brief. Khóa chi tiêu video khi brief nhánh B chưa được duyệt. Nếu định dạng guideline khác PDF, chọn parser tương ứng rồi kiểm bằng người ở pilot.

### Chạy mỗi video

Sơ đồ nghiệp vụ PA1 ánh xạ vai, tool, skill/SOP và cổng ngay trong mỗi node. Bảng kế tiếp ghi đầu vào/đầu ra đầy đủ.

<img src="diagrams/pa1.svg" alt="Sơ đồ nghiệp vụ PA1: LTX Studio và Flows" style="width:100%;max-width:1100px;border:1px solid #d8e0ea;border-radius:12px">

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
| V5 | QA agent | ffprobe; faster-whisper; Rekognition CompareFaces/SpeechBrain nếu pilot đạt; checklist người xem | `draft-qa`: kích thước từng nguồn, transcript, cinematic look, điểm sàng lọc mặt/giọng, logo, claim, chi phí → QA report; chặn hoạt hình/CGI và người duyệt quyết định lỗi danh tính |
| H2 | Người dùng | Giao diện duyệt/tệp nháp | Duyệt hoặc yêu cầu sửa theo cảnh; không tự xuất bản |

LTX công bố Storyboard nhận ý tưởng hoặc kịch bản và chia thành cảnh/shot, nhưng đó không thay cho brief đã duyệt ở nhánh B. [Storyboard Generator](https://ltx.io/studio/platform/ai-storyboard-generator). **Điểm chưa khép kín:** chưa xác minh API để n8n tự tạo/chỉnh project Studio hoặc lấy mọi clip nguồn; V1–V4 có thể cần người vận hành UI. Nếu mục tiêu là không thao tác UI sau brief, PA1 chỉ được chọn sau pilot chứng minh việc đó.

### Chi phí và điều kiện loại

| Khoản theo video 30 giây | Ước tính | Ghi chú |
|---|---:|---|
| LTX Studio Standard, thương mại | **$35/tháng lẻ** hoặc **$336 trả năm** ($28/tháng hiệu dụng) | Gói có 28.000 credits/tháng; chi phí credit cho đúng một video 30 giây và số clip/retry phải đo pilot. [Bảng giá LTX Studio](https://ltx.io/studio/pricing) |
| Phân bổ nếu 1 / 5 / 10 / 20 video/tháng | Tháng lẻ: **$35 / $7 / $3,50 / $1,75**; trả năm: **$28 / $5,60 / $2,80 / $1,40** mỗi video | Chỉ phân bổ phí cố định gói, chưa cộng mua thêm credits. |
| n8n/FFmpeg cài trên Ubuntu | $0 phí license trực tiếp trong baseline | Không gồm điện, lưu trữ, backup hoặc công vận hành. |
| LLM, mua thêm credits, voice/music | Chưa định lượng | Chưa chốt model tiền kỳ; quota/credit Studio cho từng video cần pilot; voice/music còn tùy cách làm và quyền. |

**Setup một lần:** project Studio, brand/style Elements, Flow, mẫu phân cảnh và kết nối tiền kỳ; chưa có giờ triển khai/đơn giá để quy ra USD. **Nhân công/video:** thao tác UI, chỉnh cảnh, QA và duyệt; nhánh B thêm duyệt brief/viết kịch bản, nhánh A chỉ QA kịch bản. Báo riêng theo giờ × đơn giá, không cộng vào bảng phí công cụ.

PA1 bị loại nếu không xuất được từng clip 1080×1920, không thể đạt chất phim quay thật, nhà cung cấp từ chối cảnh hợp lệ hoặc luồng thực tế cần thao tác UI trái mục tiêu tự động.

## 7. PA2 — n8n + LTX API + FLUX.2 + FFmpeg trên Ubuntu hiện có

### Công cụ, API, repo

| Thành phần | Nhiệm vụ | Nguồn |
|---|---|---|
| n8n self-host + PostgreSQL, Wait/Form/Webhook nodes | Orchestrator, phân nhánh A/B, chờ duyệt brief, queue, retry, phê duyệt bản nháp | [Repo n8n](https://github.com/n8n-io/n8n), [Wait node](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.wait/), [giấy phép Community](https://support.n8n.io/article/can-i-use-your-license-for-my-use-case) |
| Workflow mẫu n8n #3121 | Khung có sẵn cho ảnh → video → giọng → dựng; cần sửa để nhận kịch bản bất kỳ, 19 cảnh và 1080 | [Template cộng đồng](https://n8n.io/workflows/3121-ai-powered-short-form-video-generator-with-openai-flux-kling-and-elevenlabs/) |
| OpenAI Responses API, hoặc LLM khác có JSON Schema | Brand agent trích guideline; Brief agent đề xuất; Scriptwriter viết mới ở nhánh B; Script QA tạo scene manifest | [File Inputs](https://developers.openai.com/api/docs/guides/file-inputs), [Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs) |
| Parser/OCR theo loại guideline | Trích chữ, bảng, ảnh trang và nguồn trước khi gọi LLM; OCR phải kiểm lại | [PyMuPDF](https://github.com/pymupdf/PyMuPDF), [Tesseract](https://github.com/tesseract-ocr/tesseract) nếu PDF scan; định dạng khác chọn parser phù hợp |
| LTX API v2 | Tạo image-to-video/text-to-video 1080×1920 | [API I2V](https://docs.ltx.io/api-documentation/api-reference/async-video-generation/submit-image-to-video/), [Async jobs](https://docs.ltx.io/async-jobs/) |
| Creatify API, tuyến tạo quảng cáo thay thế | Tạo link từ tham số ảnh/logo rồi tạo ad qua REST; có script override và webhook | [Create link with params](https://docs.creatify.ai/api-reference/links/post-apilink_with_params), [Create video from link](https://docs.creatify.ai/api-reference/link_to_videos/post-apilink_to_videos); cần pilot kích thước pixel và độ trung thực |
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
5. Tạo character reference bank mở rộng: mỗi cá thể số có version, 3–5 ảnh nhiều góc; tạo still đúng vai bằng nhiều tham chiếu/LoRA nếu cần. Video mẫu cần ba diễn viên đầu tiên. **LoRA không đồng nghĩa khóa mặt**. Nếu điều kiện danh tính không đạt trong pilot, PA2 phải bị loại hoặc sửa tuyến API/model sau khi có bằng chứng; không chuyển sang CGI/3D.
6. Tạo schema và phép kiểm độc lập cho `brand_spec`, `brief_proposal`, `approved_brief`, `script` và `scene_manifest`; lưu phiên bản prompt/SOP, nguồn dữ kiện, người duyệt, thời điểm duyệt và giới hạn USD/job. Mỗi nhánh không được gọi API video trước cổng kiểm của chính nó.

### Diagram nghiệp vụ và mapping node

<img src="diagrams/pa2.svg" alt="Sơ đồ nghiệp vụ PA2: n8n, FLUX.2 Pro, LTX API và FFmpeg" style="width:100%;max-width:1100px;border:1px solid #d8e0ea;border-radius:12px">

`H1` chỉ xuất hiện ở nhánh **chưa có kịch bản**. Mỗi node trong sơ đồ ghi vai, tool, skill/SOP và cổng; bảng ngay dưới ghi chi tiết đầu vào/đầu ra.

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
| N9 | Image agent | fal FLUX.2 Pro API | `reference-still`: still 1080×1920 theo ảnh tham chiếu, phong cách quay thật, không vẽ lại chữ bao bì |
| N10 | Video agent | LTX v2 async image-to-video API, HTTP Request node | `video-generation`: clip nguồn 1080×1920, lưu job ID và chi phí |
| N11 | QA/Cost agent | ffprobe + faster-whisper; SpeechBrain/Rekognition CompareFaces nếu đã hiệu chuẩn; n8n retry + visual review | `shot-qa`: loại clip sai kích thước/transcript hoặc không như footage điện ảnh; điểm mặt/giọng chỉ sàng lọc, retry trong trần chi phí |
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

| Khoản trực tiếp | Một lượt | Nếu tạo lại toàn bộ 16 cảnh một lần |
|---|---:|---:|
| LTX‑2.5 Fast 1080×1920, 96 giây × $0,13/s | $12,48 | $24,96 |
| LTX‑2.5 Pro 1080×1920, 96 giây × $0,17/s | $16,32 | $32,64 |
| FLUX.2 Pro, 16 still đầu ra 1080×1920 | ~$0,72 | ~$1,43 nếu tạo thêm 16 still |
| TTS 500 ký tự (ElevenLabs API) | $0,02–$0,04 | $0,02–$0,04 nếu giữ cùng audio |
| **Tổng phần đã định lượng** | **$13,22–$17,08** | **$26,41–$34,11** |

Giá tính theo [LTX](https://docs.ltx.io/pricing/), [thời lượng tối thiểu 6 giây](https://docs.ltx.io/models/ltx-2-5/), [BFL FLUX.2](https://bfl.ai/pricing?category=flux.2) và [ElevenLabs API](https://elevenlabs.io/pricing/api). FLUX.2 Pro output 1080×1920 là khoảng 1,98 MP: ~$0,045/still. 16 still khoảng $0,72; nếu làm lại 16 still khác, cộng ~$0,72. Ảnh tham chiếu đầu vào FLUX tính riêng $0,015/MP/ảnh, nên tổng còn phụ thuộc số ảnh và độ phân giải. TTS dùng kịch bản tính toán 500 ký tự; thoại thu người thật thay bằng phí nhân công/quyền giọng, không cộng TTS.

n8n, PostgreSQL và FFmpeg chạy trên máy sẵn có nên phí license trực tiếp ở baseline là $0. **Chưa cộng** LLM trích guideline/brief/script (model và token chưa chốt), music/license, input references FLUX, storage, retry rải rác, nhân công, phí tạo diễn viên/giọng và bản dựng phát sinh. Nhánh A là phép tính tham chiếu; nhánh B cần thay số cảnh sau khi brief được duyệt. Shotstack $0,10/render là phương án trả phí thay FFmpeg, không tính vào baseline.

**Setup một lần:** schema, n8n workflow, kết nối LTX/FLUX, QA và lưu trữ; chưa có đơn giá/giờ setup. **Nhân công/video:** QA kịch bản ở nhánh A; nhánh B thêm duyệt brief/viết; cả hai có QA hình, sửa cảnh, duyệt cuối. Tách theo giờ × đơn giá, không tính vào tổng API ở trên.

**Kết quả phù hợp:** tự động ra bản nháp 1080 theo API và kiểm soát tiền rõ. **Rủi ro cốt lõi:** ảnh tham chiếu/LoRA và video AI không bảo đảm giữ nguyên khuôn mặt. Quy trình QA có thể chặn bản sai, nhưng cũng có thể khiến job dừng mà chưa tạo được bản đạt chuẩn.

## 8. PA3 — n8n + Runpod GPU thuê + ComfyUI/LTX‑2.5 tạo cảnh AI kiểu quay thật

PA3 bỏ hẳn nhân vật CGI/3D. Người/diễn viên trong cảnh được tạo sinh thành hình ảnh và video theo phong cách quay thật; sản phẩm và logo thật được ghép từ asset gốc. Đây là tuyến tự chạy model video trên GPU thuê, tách biệt với PA2 dùng API video tính tiền theo giây.

### Công cụ, API, repo

| Thành phần | Nhiệm vụ | Nguồn |
|---|---|---|
| n8n trên Ubuntu hiện có + PostgreSQL/Wait node | Điều phối hai nhánh đầu vào, duyệt brief, QA, thông báo và cổng duyệt bản nháp | [n8n](https://github.com/n8n-io/n8n), [Wait node](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.wait/) |
| LLM Structured Outputs + parser/OCR | Trích guideline, đề xuất brief, viết kịch bản nhánh B, lập scene manifest; kiểm bằng validator | [OpenAI File Inputs](https://developers.openai.com/api/docs/guides/file-inputs), [Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs), [PyMuPDF](https://github.com/pymupdf/PyMuPDF) |
| Runpod Pod API/CLI + volume | Cấp L40S/A100 sau cổng nội dung và dừng Pod sau khi tải kết quả | [Runpod Pods](https://docs.runpod.io/pods/manage-pods) |
| ComfyUI + ComfyUI-LTXVideo | Chạy workflow hình ảnh→video, xếp hàng job qua API và lưu cấu hình/version | [ComfyUI API](https://docs.comfy.org/development/comfyui-server/comms_routes), [LTX ComfyUI](https://docs.ltx.io/open-source-model/integration-tools/comfy-ui/) |
| LTX‑2.5 open weights | Tạo người/cảnh theo hướng AI mô phỏng quay thật; image-to-video và first/last frame. Chất lượng điện ảnh và danh tính vẫn phải pilot | [LTX workflow](https://docs.ltx.io/open-source-model/getting-started/quick-start/), [yêu cầu hệ thống](https://docs.ltx.io/open-source-model/getting-started/system-requirements/) |
| FLUX.2 Pro API | Tạo still tham chiếu dọc; không để model vẽ chữ/logo bao bì | [BFL pricing](https://bfl.ai/pricing?category=flux.2) |
| FFmpeg/ffprobe | Ghép clip, thoại, nhạc và PNG sản phẩm thật; kiểm kích thước và codec | [FFmpeg](https://ffmpeg.org/), [ffprobe](https://ffmpeg.org/ffprobe.html) |
| faster-whisper + SpeechBrain; Rekognition CompareFaces tùy chọn | Kiểm transcript; sàng lọc sai giọng/mặt sau pilot hiệu chuẩn | [faster-whisper](https://github.com/SYSTRAN/faster-whisper), [SpeechBrain](https://github.com/speechbrain/speechbrain), [CompareFaces](https://docs.aws.amazon.com/rekognition/latest/dg/faces-comparefaces.html) |

LTX‑2.5 cần GPU NVIDIA tối thiểu 32GB VRAM và 32GB RAM; tài liệu khuyến nghị A100/H100 và 64GB RAM. Workflow ComfyUI có image-to-video, nhưng kích thước mặc định không phải 1080×1920. Cổng triển khai phải kiểm được file nguồn sau render/crop; không coi setting 9:16 hoặc upscale từ 720p là bằng chứng đạt. Model có open weights nhưng điều khoản sử dụng thương mại riêng. [Yêu cầu](https://docs.ltx.io/open-source-model/getting-started/system-requirements/), [license](https://github.com/Lightricks/LTX-2/blob/main/LICENSE-2_x).

### Setup một lần

1. Cài n8n/PostgreSQL, schema cho `brand_spec`, `approved_brief`, `script`, `scene_manifest`, `cost_report` và cổng chờ; dùng CPU máy Ubuntu cho điều phối.
2. Đóng gói Pod L40S 48GB trước để benchmark; pin phiên bản CUDA, Python 3.12+, ComfyUI, custom nodes và model. Tài liệu Runpod đang niêm yết **$1,09/GPU-giờ Secure Cloud** cho L40S và **$2,09/GPU-giờ** cho A100 PCIe; giá Community có thể thấp hơn nhưng tùy nguồn máy. [L40S](https://www.runpod.io/gpu-models/l40s), [A100](https://www.runpod.io/gpu-models/a100-pcie).
3. Dựng workflow ComfyUI-LTX cho shot có người, cảnh phụ và packshot; mọi prompt phải mô tả máy quay/ống kính/ánh sáng/diễn xuất kiểu live-action. QA chặn cartoon, minh họa, mặt CGI/3D hoặc chuyển động trông như animation. Không dùng LoRA/ảnh tham chiếu như lời hứa giữ mặt tuyệt đối; pilot nhiều cảnh cùng vai.
4. Chuẩn hóa still tham chiếu dọc bằng FLUX.2 Pro API hoặc ảnh người thật đã có quyền; ghép logo, chữ và bao bì từ file gốc sau generation.
5. Lập reference bank `character_id`/`voice_id`, WAV có quyền, áo/quần và góc mặt. Chỉ lưu tham chiếu đã duyệt; khi model làm trôi mặt/giọng quá ngưỡng, gắn lỗi, retry có hạn hoặc dừng hỏi người dùng.
6. Benchmark ít nhất bốn cảnh: cận mặt có thoại, nhiều người, cảnh sản phẩm/khói và packshot. Ghi thời gian tải model, thời gian render, giờ GPU, VRAM đỉnh, file nguồn, lỗi mặt/bao bì và chất cinematic. Chưa có benchmark nên số giờ trong bảng giá là kịch bản để lập ngân sách, không phải kết quả đo.
7. Chỉ khởi tạo Pod sau khi G6–G8 pass; gửi scene job qua ComfyUI `/prompt`, poll `/history/{prompt_id}`, tải file, `ffprobe`, rồi dừng Pod. Lưu ý volume có thể tiếp tục tính phí khi Pod dừng.

### Diagram nghiệp vụ và mapping node

<img src="diagrams/pa3.svg" alt="Sơ đồ PA3: n8n điều phối ComfyUI và LTX trên GPU thuê, tạo video AI theo phong cách quay thật" style="width:100%;max-width:1100px;border:1px solid #d8e0ea;border-radius:12px">

| Node | Agent/người phụ trách | Tool/API | Skill/SOP; đầu vào → đầu ra/cổng dừng |
|---|---|---|---|
| G1 | Producer agent | n8n Form/Webhook/folder trigger + PostgreSQL | `intake-routing`: ảnh/guideline/script → job ID, nhánh A/B, asset manifest; dừng nếu thiếu file/quyền |
| G2 | Brand/Product agent | Parser/OCR + Responses API vision/text | `brand-extraction`: guideline/ảnh → brand_spec, product_facts, claim_allowlist, nguồn và điều chưa biết; dừng khi mâu thuẫn |
| G3 | Script QA agent | Responses Structured Outputs + validator mã | `script-preservation`: script có sẵn → QA report; giữ nguyên lời, dừng tại claim/thông tin thiếu |
| G4 | Brief agent | Responses Structured Outputs qua n8n | `brief-proposal`: brand_spec → mục tiêu/khán giả/thông điệp/CTA và đề xuất thời lượng/kênh, gắn nhãn phần cần duyệt |
| H1 | Người dùng | n8n Wait Form/Webhook xác thực | Duyệt/sửa brief → `approved_brief`; chưa duyệt thì không viết script hoặc thuê GPU |
| G5 | Scriptwriter agent | Responses Structured Outputs | `script-drafting`: approved_brief → script, lời thoại, scene/timecode; không thêm claim ngoài nguồn |
| G6 | Script QA + Cost agent | JSON Schema, validator và LLM kiểm chéo | `script-validation`: script/brand spec → QA, scene count, dự toán; dừng claim sai, thoại quá slot hoặc vượt trần |
| G7 | Cast/Audio agent | Cast/voice catalog, WAV quyền dùng hoặc ElevenLabs API; FLUX.2 Pro cho still tham chiếu nếu cần | `cast-reference`: script → character_id/voice_id và still đã duyệt; dừng nếu quyền hoặc danh tính chưa rõ |
| G8 | Render Planner agent | n8n Code node + ComfyUI workflow manifest | `cinematic-shot-planning`: script/assets → shot type, camera/light/prompt, GPU-hour budget; loại chỉ thị cartoon/CGI và dừng nếu scene không khả thi |
| G9 | Infrastructure agent | Runpod Pod API/CLI + persistent volume | `gpu-lifecycle`: manifest đã pass → Pod/job ID; chỉ bật sau G6–G8, ghi giờ bắt đầu/chi phí |
| G10 | Live-action Video agent | ComfyUI API + LTX‑2.5 I2V open weights | `live-action-generation`: still tham chiếu + shot manifest → cảnh người kiểu quay thật 1080×1920; lỗi CGI/hoạt hình hoặc kích thước thì reject |
| G11 | Product/Atmosphere agent | FLUX.2 Pro still API + ComfyUI/LTX; PNG sản phẩm gốc | `product-plate`: scene sản phẩm/cảnh phụ → clip dọc; ghép logo/chữ gốc, không yêu cầu model vẽ lại bao bì |
| G12 | Editor agent | FFmpeg, WAV, BGM có quyền, PNG gốc | `final-edit`: clip/âm thanh → MP4 30 giây và manifest; dừng thiếu shot/âm thanh hoặc lỗi timeline |
| G13 | QA/Cost agent | ffprobe, faster-whisper, face/audio sàng lọc, Runpod API + human visual review | `draft-qa-cinematic`: MP4/manifest → QA + cost report; chặn nếu không như footage thật, lỗi mặt/bao bì/thoại, nguồn không 1080×1920 hoặc vượt budget; tải xong thì dừng Pod |
| H2 | Người dùng | Form/link duyệt bản nháp | Duyệt hoặc góp ý timestamp/scene; chỉ quay lại cảnh/dựng liên quan rồi QA lại; không tự xuất bản |

Nhánh A đi G1→G2→G3; nhánh B đi G1→G2→G4→H1→G5; hai nhánh nhập tại G6.

### Chi phí công cụ/API/GPU cho video 30 giây

Giả định so sánh: **16 cảnh chuyển động × 6 giây = 96 giây video nguồn**, 16 still tham chiếu FLUX.2 Pro 1080×1920, cộng 500 ký tự thoại TTS; chưa tính lần retry, ảnh đầu vào tham chiếu, nhạc, lưu trữ hoặc phí LLM. Với L40S Secure Cloud $1,09/giờ, vì chưa benchmark, đây là ba kịch bản GPU-hours chứ chưa phải giá vận hành đã đo:

| GPU thuê | 1 giờ GPU | 4 giờ GPU | 8 giờ GPU |
|---|---:|---:|---:|
| L40S @ $1,09/h | $1,09 | $4,36 | $8,72 |
| A100 PCIe @ $2,09/h | $2,09 | $8,36 | $16,72 |

FLUX.2 Pro ở 1080×1920 xấp xỉ 1,98 MP, khoảng **$0,045/still** theo giá BFL; 16 still khoảng **$0,72**, chưa tính ảnh tham chiếu đầu vào (BFL tính $0,015/MP mỗi ảnh). 500 ký tự TTS có giá khoảng **$0,02–$0,04** theo model ElevenLabs. Vậy phần tiền mặt đã định lượng với L40S là **$1,83–$1,85 / $5,10–$5,12 / $9,46–$9,48** cho kịch bản 1/4/8 GPU giờ; A100 là **$2,83–$2,85 / $9,10–$9,12 / $17,46–$17,48**. Cộng volume, dữ liệu, nhạc/voice license và token LLM khi chốt provider. LTX self-host không có phí API mỗi giây; thời gian GPU thay cho phí đó. [BFL](https://bfl.ai/pricing?category=flux.2), [ElevenLabs API pricing](https://elevenlabs.io/pricing/api).

### Setup và nhân công — báo riêng

- **Setup một lần:** không gồm các số GPU/video ở trên. Hạng mục gồm pipeline n8n, container/ComfyUI, workflow LTX, manifest/QA, lưu trữ và benchmark. Chưa có yêu cầu đầu ra, số vòng thử hay đơn giá kỹ sư để báo USD; ghi theo `giờ setup × đơn giá` hoặc lấy báo giá triển khai. Model download/volume có thể phát sinh phí riêng.
- **Nhân công/video:** `giờ Producer + Brand/Script + Editor/QA + người duyệt × đơn giá tương ứng`. Nhánh A chỉ có QA kịch bản trước dựng; nhánh B thêm soạn/duyệt brief và viết kịch bản sau khi brief được duyệt. Không gộp vào phí GPU/API.
- **Giới hạn chất lượng:** PA3 tự chạy được model nhưng không tự bảo đảm chất cinematic, mặt/giọng ổn định, hoặc mọi shot đạt chuẩn ngay lần đầu. Điều kiện đầu ra là qua cổng QA nhìn như quay thật; nếu retry trong hạn mức vẫn lỗi thì gửi người dùng duyệt hướng xử lý.

## 9. Kế hoạch thử nghiệm và cách ra quyết định

Không triển khai cả 19 cảnh ngay. Dùng **cùng bốn cảnh thử** cho cả năm phương án: cảnh 2 (bé và bà), cảnh 9 (ba người), cảnh 16 (lời chúc của bé), cảnh 18 (hộp và gia đình). Cảnh 16 cần xử lý thời lượng lời trước khi đo chất lượng hình. Bài thử phải cho ra clip nguồn 1080×1920, báo giá thực tế từng lần gọi/render, thời gian đến bản nháp, số cảnh lỗi danh tính và lỗi chữ sản phẩm.

| Điều kiện | PA1 | PA2 | PA3 |
|---|---|---|---|
| Không đạt clip nguồn 1080×1920 | Loại | Loại cấu hình/model | Loại workflow/model |
| Nhà cung cấp từ chối cảnh bé hợp lệ | Loại | Đổi endpoint đã được duyệt hoặc loại | Đổi model/workflow sau khi kiểm chính sách; nếu không thì dừng |
| Khuôn mặt sai sau số lượt retry tối đa | Không đạt yêu cầu danh tính | Không đạt yêu cầu danh tính | Không đạt yêu cầu danh tính; không dựng CGI thay thế |
| Cần chạy không giám sát | Không chọn nếu Studio đòi thao tác UI | Có thể chọn | Có thể chọn |
| Chi phí và giờ công quan trọng nhất | Đo credit Studio | Đo API theo cảnh | Đo GPU giờ và chi phí tài sản |

Nếu ưu tiên **kiểm tra ý tưởng nhanh**, PA1 là ứng viên có nhiều công cụ dựng sẵn nhưng phải vượt cổng 1080 và tự động hóa. Nếu cần **bản nháp tự động với giá API đo được**, PA2 có chi phí theo cảnh minh bạch, với rủi ro danh tính. Nếu muốn **tự chạy video model và giảm phí API theo giây ở sản lượng đủ lớn**, PA3 là ứng viên cần benchmark; giờ GPU và chất lượng chưa đo. Đây là tiêu chí so sánh, **chưa phải quyết định thay người dùng**.

### Thông tin cần có để chốt báo giá tổng/video

Sản lượng dự kiến/tháng để phân bổ gói SaaS; số giờ GPU thực tế; model/giá LLM; số still/reference/attempt; lưu trữ và nhạc/voice rights. Setup và nhân công đã yêu cầu báo riêng; thiếu đơn giá/giờ setup và đơn giá nhân sự nên phần này là biến, không cộng vào phí tool/API/GPU. Với nhánh B số cảnh phụ thuộc brief/kịch bản được duyệt.

## 10. Rà soát lựa chọn công cụ cho từng công đoạn

**Trạng thái đánh giá:** các bảng dưới đây là lựa chọn kỹ thuật có căn cứ từ tài liệu nhà cung cấp/repo, **chưa phải kết quả so sánh chất lượng trên video của dự án**. “Ưu tiên thử” nghĩa là có lý do để chạy pilot trước; “chưa chốt” nghĩa là một điều kiện cứng còn thiếu bằng chứng. Không gọi công cụ nào là “phù hợp nhất” tuyệt đối khi chưa kiểm file cảnh nguồn 1080×1920, chất phim quay thật, danh tính xuyên video, tiếng Việt và chi phí thực tế.

### PA1 — SaaS: so sánh LTX Studio với InVideo và Creatify

| Công đoạn | Ưu tiên thử / công cụ đang thiết kế | Lý do và giới hạn quyết định |
|---|---|---|
| Nhận ảnh, guideline, brand memory | **InVideo Agent Two/CLI**, **Creatify Ad Agent/My Brand**, LTX Studio + n8n/LLM là các ứng viên | InVideo công bố nhận product images/brand assets và có CLI/MCP điều khiển timeline; Creatify My Brand có brand rules, hình, logo, màu và font. Cần thử file guideline thực tế và luồng upload qua API/CLI. [InVideo ad maker](https://invideo.io/make/ad-maker/), [InVideo CLI](https://invideo.io/cli/), [Creatify My Brand](https://help.creatify.ai/en/articles/18628808-set-up-my-brand), [LTX Elements](https://help.ltx.io/hc/en-us/articles/33578393195922-Introduction-to-Elements) |
| Đề xuất brief, duyệt, viết kịch bản | **n8n Wait + Responses** cho cổng duyệt có log và dữ liệu cấu trúc; InVideo/Creatify Agent là ứng viên tích hợp | InVideo và Creatify mô tả việc tạo concept/script từ sản phẩm. API Creatify có thể nhận `override_script` và gửi webhook trạng thái, nhưng đầu vào guideline phải được chuẩn hóa bên ngoài. [Creatify video API](https://docs.creatify.ai/api-reference/link_to_videos/post-apilink_to_videos), [n8n Wait](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.wait/) |
| Tạo/lưu diễn viên và giọng | **InVideo/Creatify** là ứng viên pilot; **LTX Elements** đối chứng | Tài liệu vendor mô tả avatar/voice và tài sản dùng lại, nhưng chưa chứng minh cùng mặt/giọng qua nhiều video và không gian dự án. Cần thử nhiều lần và kiểm điều khoản vai cụ thể. [InVideo CLI](https://invideo.io/cli/), [Creatify Custom Avatar API](https://docs.creatify.ai/api-documentation/custom-avatar/byoa), [LTX Elements](https://help.ltx.io/hc/en-us/articles/33578393195922-Introduction-to-Elements) |
| Storyboard, cảnh phim, dựng nháp | **Chưa chốt SaaS/API** giữa InVideo, Creatify và LTX | InVideo có timeline agentic/CLI; Creatify có API video; LTX API cho chọn 1080×1920 trực tiếp. Chưa có bằng chứng pilot rằng mọi clip nguồn từ các workflow quảng cáo SaaS đạt 1080×1920; tỉ lệ 9:16 không tự chứng minh kích thước pixel. [InVideo CLI](https://invideo.io/cli/), [Creatify video API](https://docs.creatify.ai/api-reference/link_to_videos/post-apilink_to_videos), [LTX pricing](https://docs.ltx.io/pricing/) |
| Packshot đúng nguyên bản, QA | **PNG gốc + FFmpeg/ffprobe ngoài SaaS** | Cam kết “sản phẩm nhất quán” của vendor chưa thay thế được kiểm logo/chữ/bố cục chính xác. Cần tải file nguồn để kiểm; nếu SaaS không cho tải, không đạt tiêu chí dự án. [ffprobe](https://ffmpeg.org/ffprobe.html) |

**Kết luận PA1:** InVideo Agent Two/CLI, Creatify Ad Agent/API và LTX Studio đều là ứng viên cần thử theo các tiêu chí cứng; chưa xếp hạng công cụ. InVideo có đường CLI để agent/script thao tác timeline và xuất về máy; Creatify API có đường lập job qua REST/webhook; LTX giữ lợi thế tài liệu hóa rõ độ phân giải API. Chưa công cụ nào được chứng minh trên tài sản dự án về chất phim điện ảnh, tất cả clip nguồn 1080×1920, bao bì, khuôn mặt/giọng và chi phí. Chính sách vai của từng nhà cung cấp phải kiểm theo video cụ thể.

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

**Kết luận PA2:** đây là stack API rõ nhất để tự động đến bản nháp với độ phân giải nguồn kiểm được, nhưng **chưa có chứng cứ giữ mặt cứng** cho mọi diễn viên. Nếu pilot danh tính không đạt ngưỡng, phải điều chỉnh API/model hoặc dừng PA2; QA không thể biến ảnh tham chiếu thành bảo đảm tuyệt đối.

### PA3 — ComfyUI/LTX self-host trên GPU thuê

| Công đoạn | Công cụ ưu tiên | Đối chứng/giới hạn |
|---|---|---|
| Brief/kịch bản/duyệt | **Cùng n8n + Responses + validator của PA2** | Chạy trên Ubuntu hiện có; Pod chỉ bật sau brief/script/chi phí pass. |
| Still và tham chiếu diễn viên | **FLUX.2 Pro API** hoặc ảnh người thật có quyền | 1080×1920 khoảng $0,045/still đầu ra; input references bị tính thêm. Chưa chứng minh giữ mặt xuyên các cảnh. [BFL pricing](https://bfl.ai/pricing?category=flux.2) |
| Tạo cảnh video | **ComfyUI + LTX‑2.5 open weights, I2V** trên Runpod | Có workflow local và yêu cầu 32GB+ VRAM; chất live-action, 1080×1920 và số giờ render cần pilot. [ComfyUI/LTX](https://docs.ltx.io/open-source-model/integration-tools/comfy-ui/), [system requirements](https://docs.ltx.io/open-source-model/getting-started/system-requirements/) |
| GPU và lưu trữ | **Runpod L40S/A100 + Pod API/volume** | L40S Secure Cloud $1,09/h; A100 PCIe $2,09/h. Volume/storage và giờ GPU lúc tải model cần cộng theo thực tế. [Runpod pricing](https://www.runpod.io/pricing) |
| Voice, dựng, QA | **WAV quyền dùng hoặc ElevenLabs API; FFmpeg/ffprobe + faster-whisper + visual review** | TTS 500 ký tự dự toán $0,02–$0,04; QA phải chặn CGI/cartoon, mặt trôi, bao bì sai, transcript sai và clip không đạt 1080×1920. [ElevenLabs](https://elevenlabs.io/pricing/api), [ffprobe](https://ffmpeg.org/ffprobe.html) |

**Kết luận PA3:** phù hợp để thử khi cần tự kiểm soát model/workflow và sản lượng có thể làm chi phí GPU thấp hơn giá API/video. Không khóa mặt bằng tài sản 3D; danh tính, cinematic look, độ phân giải và giờ GPU đều phải chứng minh bằng pilot. Setup workflow có thể tốn công đáng kể; chưa có báo giá hoặc benchmark.

### Cổng chốt công cụ sau nghiên cứu

1. **SaaS:** tạo ít nhất hai video dùng lại cùng diễn viên; yêu cầu tải từng clip nguồn; kiểm `ffprobe` 1080×1920, mặt/giọng, chữ bao bì và quyền dùng vai. Nếu không tải/kiểm nguồn được, loại cho yêu cầu hiện tại.
2. **API:** chạy cùng bốn cảnh mẫu trên LTX API và FLUX.2, ghi số ảnh tham chiếu, chi phí từng call, số lần retry và tỷ lệ cảnh giữ đúng từng `character_id`/`voice_id`. Thử bộ QA mặt/giọng trên bộ ảnh/giọng chuẩn trước khi đặt ngưỡng tự động.
3. **GPU thuê:** benchmark một cảnh cận mặt có thoại, một cảnh nhiều người, một cảnh phụ và packshot bằng live-action AI; ghi giờ GPU, VRAM, RAM, chi phí volume, lỗi cinematic/face/product và công hiệu chỉnh. Chỉ sau đó mới có giá/video có căn cứ.

### Cập nhật nguồn công cụ — 22/12/2026

- **Creatify API** hiện có endpoint tạo link từ tham số `title`, `description`, `image_urls` và `logo_url`; endpoint tạo video cho phép truyền kịch bản, ngôn ngữ, kênh mục tiêu, thời lượng 15/30/45/60 giây, tỉ lệ 9:16 và webhook trạng thái. Đây là ứng viên tự động hóa khi ảnh được cung cấp qua URL. API công khai ghi tỉ lệ khung hình nhưng chưa ghi cam kết kích thước pixel cho từng cảnh nguồn; brand guideline vẫn cần được trích xuất thành dữ liệu có cấu trúc ở lớp ngoài. [Create link with params](https://docs.creatify.ai/api-reference/links/post-apilink_with_params), [Create video from link](https://docs.creatify.ai/api-reference/link_to_videos/post-apilink_to_videos).
- **InVideo CLI/MCP** hiện cho agent tạo project, nhập media, sửa timeline, chụp frame để kiểm tra và xuất video hoặc project có thể chỉnh sửa. CLI chạy trong shell và có thể được gọi từ script; tài liệu mô tả export 1080p. Chưa có bằng chứng tài liệu rằng mọi clip nguồn luôn ở 1080×1920 hoặc rằng việc duyệt qua brief có thể chạy hoàn toàn không giám sát sau bước đăng nhập. [InVideo CLI](https://invideo.io/cli/), [InVideo MCP](https://invideo.io/mcp/).
- **LTX API v2** công bố image-to-video trực tiếp ở 1080×1920; giá hiện trên trang API là $0,13/giây với Fast và $0,17/giây với Pro. Đây là công đoạn tạo clip, không phải quy trình hoàn chỉnh từ guideline đến bản dựng. Vẫn cần kiểm kích thước file tải về bằng ffprobe và pilot chất lượng/độ ổn định. [API image-to-video](https://docs.ltx.io/api-documentation/api-reference/async-video-generation/submit-image-to-video/), [bảng giá](https://docs.ltx.io/pricing/).

Các nội dung trên là khả năng theo tài liệu nhà cung cấp tại ngày đối chiếu, chưa phải kết quả pilot hay quyết định chọn nền tảng.

## 11. PA4 — OpenMontage tự cài trên Ubuntu + HappyWan qua fal.ai

### Vai trò, model và nhà cung cấp đề xuất

PA4 dùng **[OpenMontage bản mã nguồn tự cài](https://github.com/OpenMontageInc/OpenMontage/blob/main/README.md)** làm lớp điều phối và dựng. Repo hướng dẫn cài trên macOS/Linux; **OpenMontage Studio desktop hiện chỉ công bố Windows và Apple Silicon Mac**, nên baseline Ubuntu của dự án là repo tự cài, không phải ứng dụng desktop. Studio có gói Free khi dùng tài khoản model/nhà cung cấp của mình; trong PA4 phí media trả trực tiếp cho provider. [Nguồn hệ điều hành và giá Studio](https://www.openmontage.video/).

| Công đoạn | Chọn cho baseline | Lý do và giới hạn |
|---|---|---|
| Agent trích guideline, brief, script, shot list | **OpenAI GPT‑6.1 Terra qua Responses API**; OpenMontage agent điều phối | Nhận text/ảnh, structured outputs; giá tham chiếu $1/1M input và $5/1M output token. Phải lưu claim cùng nguồn và hỏi người dùng khi thiếu dữ kiện. [Model và giá](https://developers.openai.com/api/docs/models/gpt-6.1-terra) |
| Video người thật mô phỏng quay thật | **Alibaba HappyWan 1080p qua fal.ai** bằng `happywan_fal_video` của OpenMontage | Có image-to-video từ first/last frame, `aspect_ratio=9:16`, duration theo giây và giá niêm yết $0,20/giây 1080p. Đặt `audio=false` khi dùng giọng đã khóa ở ElevenLabs. Ảnh tham chiếu không phụ phí trên endpoint image-to-video; nếu dùng reference video thì tính thêm giây đầu vào. Đây là cấu hình đề xuất để pilot, chưa chứng minh đạt 1080×1920 chính xác hoặc giữ mặt. [fal I2V](https://fal.ai/models/alibaba/happy-wan/image-to-video/api), [OpenMontage providers](https://github.com/OpenMontageInc/OpenMontage/blob/main/docs/PROVIDERS.md) |
| Tạo still khi tài sản chưa đủ | **fal Seedream 5 Pro**, chỉ cho bối cảnh hoặc frame người đã có tham chiếu hợp lệ | Chưa đưa vào baseline phí vì số still mới phụ thuộc shot; không dùng AI dựng lại chữ/logo/bao bì. [OpenMontage providers](https://github.com/OpenMontageInc/OpenMontage/blob/main/docs/PROVIDERS.md) |
| Giọng, lip sync, nhạc | **ElevenLabs v4 TTS + Eleven Lipsync + Eleven Music** qua API; file WAV/MP4 trả lại pipeline | Khóa `voice_id` từng diễn viên, kiểm tiếng Việt và quyền sử dụng. Lip sync chỉ dùng cho cảnh thực sự thấy miệng nói; phải kiểm file sau xử lý vẫn 1080×1920. Giá $0,08/1.000 ký tự, $3,30/phút lip sync, $0,15/phút nhạc. [Giá ElevenAPI](https://elevenlabs.io/pricing/api) |
| Dựng và QA | **OpenMontage cinematic/product guidance + Remotion/FFmpeg**, ffprobe, faster-whisper, người duyệt | Chỉ cảnh footage; dùng PNG sản phẩm/brand asset gốc làm lớp ghép. Skill sản phẩm có bước kiểm hình dạng SKU, chữ, contact và motion. [Product skill](https://github.com/OpenMontageInc/OpenMontage/blob/main/skills/creative/commercial-product-video.md) |

`cinematic.yaml` có sẵn research → proposal → script → scene_plan → assets → edit → compose → publish, nhưng đặt nhiều `human_approval_default: true` và có bước `publish`; còn gợi ý playbook motion graphics. Vì vậy cần tạo **hai manifest riêng**: A bỏ proposal/duyệt brief, chỉ QA script; B dừng sau brief đề xuất, đợi người duyệt rồi mới viết script. Cả hai khóa phong cách footage, bỏ `publish` và kết thúc ở file nháp để duyệt. Không coi tên pipeline “cinematic” là bằng chứng hình trông như phim. [Manifest gốc](https://github.com/OpenMontageInc/OpenMontage/blob/main/pipeline_defs/cinematic.yaml).

### Sơ đồ luồng nghiệp vụ PA4

<img src="diagrams/pa4.svg" alt="Sơ đồ nghiệp vụ PA4: OpenMontage tự cài, HappyWan qua fal.ai" style="width:100%;max-width:1100px;border:1px solid #d8e0ea;border-radius:12px">

| Node | Agent/người phụ trách | Tool/API | Skill/SOP; đầu vào → đầu ra/cổng dừng |
|---|---|---|---|
| O1 | Producer agent | OpenMontage dispatcher + manifest | `intake-routing`: ảnh/guideline/script → job ID, nhánh A/B, quyền tài sản; thiếu file/quyền thì hỏi |
| O2 | Brand/Product agent | Parser/OCR + GPT‑6.1 Terra Responses | `brand-extraction`: đầu vào → brand_spec, product_facts, claim_allowlist kèm nguồn; mâu thuẫn thì dừng |
| O3 | Script QA agent | Terra + schema validator | `script-preservation`: script nhánh A → QA nguyên văn; không duyệt brief trung gian |
| O4 | Brief agent | Terra + OpenMontage proposal artifact | `brief-proposal`: nhánh B → brief gồm thời lượng/kênh đề xuất; chưa thành quyết định |
| H1 | Người dùng | OpenMontage checkpoint/phiếu duyệt có ghi phiên bản | `brief-approval`: duyệt/sửa → approved_brief; chưa duyệt thì chặn O5 và mọi lệnh video |
| O5 | Scriptwriter agent | Terra + script artifact | `script-drafting`: approved_brief → kịch bản mới; claim ngoài nguồn bị chặn |
| O6 | Script QA/Cost agent | Schema validator + OpenMontage reviewer | `script-validation`: script từ A/B → claim/timing/cost report; lỗi cứng hoặc vượt trần thì dừng |
| O7 | Cast/Voice agent | Catalog diễn viên + ElevenLabs voice_id | `cast-reuse`: đúng ảnh/giọng/quyền từng vai; thiếu mẫu đã duyệt thì hỏi |
| O8 | Shot Planner agent | OpenMontage scene_plan + product skill | `cinematic-shot-plan`: phân cảnh người/sản phẩm, camera/light, 9:16, số giây; loại hoạt hình/CGI |
| O9 | Video agent | `happywan_fal_video`, fal.ai I2V 1080p | `reference-shot-generation`: ảnh tham chiếu + shot plan → clip; `ffprobe` từng clip, không chấp nhận nguồn 720p/upscale |
| O10 | QA/Cost agent | ffprobe + keyframes + cost log | `shot-qa`: clip → pass/reject theo cinematic, mặt, SKU, kích thước; retry trong trần đã duyệt |
| O11 | Editor/Audio agent | Remotion/FFmpeg + ElevenLabs APIs + PNG gốc | `exact-packshot-and-edit`: clip đạt → ghép sản phẩm, voice, lip sync, nhạc, grade; xuất MP4 |
| O12 | QA agent | ffprobe, faster-whisper, review toàn video | `draft-qa`: MP4 + source manifest → báo cáo hình/âm/claim/cost; lỗi quay đúng node gây lỗi |
| H2 | Người dùng | Link/tệp duyệt có feedback theo cảnh | `final-approval`: duyệt hoặc yêu cầu sửa; không xuất bản |

Nhánh A: O1→O2→O3→O6. Nhánh B: O1→O2→O4→H1→O5→O6. Sau đó đi chung O7→O12→H2. Việc dùng OpenMontage repo trên Ubuntu, tự sửa manifest và nối checkpoint là **thiết kế tích hợp**, chưa cài/chạy thử. Cần pilot xác nhận wrapper thực thi đủ hai nhánh và không vượt qua cổng duyệt.

### Dự toán phí trực tiếp/video 30 giây PA4

Giả định **16 clip × 6 giây = 96 giây nguồn**, ba cảnh packshot bằng PNG sản phẩm gốc trên canvas 1080×1920; 50.000 input + 10.000 output token Terra cho cả job, 500 ký tự TTS, 30 giây nhạc, 12 giây lip sync, 30 giây ASR. Ảnh diễn viên chuẩn/first frame đã có trong thư viện được duyệt; chi phí tạo thư viện là setup. **Đây là dự toán một lượt, chưa có retry**.

| Phí công cụ/API phát sinh | Phép tính | USD |
|---|---:|---:|
| fal HappyWan I2V 1080p | 96s × $0,20/s | $19,20 |
| OpenAI GPT‑6.1 Terra | 50k input × $1/1M + 10k output × $5/1M | $0,10 |
| ElevenLabs v4 TTS | 500 ký tự × $0,08/1.000 | $0,04 |
| Eleven Music | 0,5 phút × $0,15/phút | $0,075 |
| Eleven Lipsync | 0,2 phút × $3,30/phút | $0,66 |
| ElevenLabs Scribe ASR | 0,5 phút × $0,20/giờ | ~$0,002 |
| OpenMontage repo + Remotion/FFmpeg | License trực tiếp trong cấu hình tự cài | $0 |
| **Tổng phần đã định lượng** | | **~$20,08** |

Giá HappyWan nêu [ưu đãi giảm 50% đến 14/01/2027](https://fal.ai/models/alibaba/happy-wan/image-to-video/api); nếu tài khoản áp dụng đúng mức đó, 96 giây video giảm từ $19,20 xuống $9,60 và tổng còn khoảng **$10,48**. Bảng chính dùng **giá niêm yết**, không mặc định ưu đãi. Nếu tạo lại một clip 6 giây, cộng **$1,20** giá niêm yết; nếu tạo lại toàn bộ 16 clip một lần, riêng phí video tăng thêm $19,20. Chưa cộng still mới, video tham chiếu đầu vào nếu có, lưu trữ/băng thông, token vượt giả định, âm thanh mới do retry, thuế và phí bản quyền riêng nếu tài khoản yêu cầu. Phải lấy hóa đơn/usage thực tế sau pilot.

Kịch bản dự phòng **4/16 clip cần tạo lại một lần**: 24 giây video nguồn thêm × $0,20 = $4,80; tổng phần đã định lượng khoảng **$24,88/video**. Đây là giả định lập ngân sách, không phải tỷ lệ lỗi đã đo.

**Setup một lần:** cài repo trên Ubuntu, tạo hai manifest, kết nối provider, thư viện diễn viên/giọng có quyền, bộ QA và cổng duyệt; ghi giờ setup × đơn giá, chưa có số để quy ra USD. **Nhân công/video:** người duyệt brief ở B, người xem QA mặt/giọng/SKU, sửa shot và duyệt bản nháp; ghi giờ thực tế × đơn giá. Không cộng setup/nhân công vào $20,08.

## 12. PA5 — Hypit Skill/Runtime + HypiHub Bach 1.0 Pro

### Vai trò, model và nhà cung cấp đề xuất

**Hypit Skill** hướng dẫn agent sản xuất; **Hypit executable/Runtime** lưu project và dựng bản có thể sửa. Cài skill không kèm credit. Hypit có thể nhận ảnh sản phẩm, guideline, reference và kịch bản, nhưng dự án cần thêm cổng duyệt theo hai nhánh đã chốt. Trên Ubuntu, n8n self-host giữ trạng thái job và cổng H1/H2; sau khi cổng nội dung đạt, agent mới cho Hypit Build chạy. [Quickstart Hypit](https://github.com/hypit-ai/hypit/blob/main/docs/quickstart.md), [Providers](https://github.com/hypit-ai/hypit/blob/main/docs/guide/providers.md).

| Công đoạn | Chọn cho baseline | Lý do và giới hạn |
|---|---|---|
| Tiền kỳ/QA kịch bản | **OpenAI GPT‑6.1 Terra Responses API** qua n8n, cùng token budget PA4 | JSON/schema và dữ kiện có nguồn; nhánh A chỉ QA. Chi phí tính riêng với Hypit Runtime. [Model](https://developers.openai.com/api/docs/models/gpt-6.1-terra) |
| Tạo ảnh chuẩn diễn viên/first frame trong setup | **GPT Image 2 qua HypiHub Provider**, dùng ảnh có quyền làm tham chiếu khi cần | Là bước tạo thư viện diễn viên có phiên bản, phải duyệt hình và quyền trước khi đưa vào job. Chưa có số ảnh/tỷ lệ ảnh đạt hoặc quote đúng kích thước nên phí này để ở setup, không cộng vào video dùng lại. [HypiHub Provider](https://github.com/hypit-ai/hypit/blob/main/packages/provider-hypihub/README.md), [rate card](https://hypit.ai/api/hub/public/models) |
| Tạo cảnh | **Bach 1.0 Pro qua HypiHub Provider** (`@hypit/bach`), 1080p, reference-to-video 9:16 | Bảng model công khai có 5–16 giây, ảnh/âm thanh tham chiếu, 25 credits/giây 1080p; đặt `generate-audio=false` để dùng giọng đã khóa. Clip phải đo `ffprobe` để xác nhận **đúng 1080×1920**, không suy từ nhãn 1080p. Không dùng reference video trong dự toán vì giây đầu vào có thể bị tính phí. [Model card công khai](https://hypit.ai/api/hub/public/models), [Provider HypiHub](https://github.com/hypit-ai/hypit/blob/main/packages/provider-hypihub/README.md) |
| Đường thay thế nếu Bach không đạt chất quay thật/danh tính | **Seedance 2.5 1080p qua HypiHub**; thử trên bốn cảnh đối chứng trước khi chọn | Hypit hỗ trợ ảnh/âm thanh tham chiếu, `person-reference`, 9:16 và 1080p. Giá phụ thuộc mode/độ phân giải; phải đọc `hypit pricing` hoặc rate card tài khoản trước khi chạy, **không lấy headline 720p làm giá 1080p**. [Hypit generation](https://github.com/hypit-ai/hypit/blob/main/docs/quickstart/generation.md), [HypiHub rate card](https://hypit.ai/commercial/pricing/) |
| Giọng, lip sync, nhạc | **ElevenLabs v4 TTS + Eleven Lipsync + Eleven Music** qua API, nhập file vào Hypit project | Cùng `voice_id` đã duyệt; không phụ thuộc giọng phát sinh ngẫu nhiên từ video model. Cần kiểm giao diện import và thứ tự xử lý trong pilot. [ElevenAPI](https://elevenlabs.io/pricing/api) |
| Dựng và QA | **Hypit SVML/SVS/SVRun + Studio/Runtime**, FFmpeg/ffprobe, faster-whisper, người duyệt | Timeline có cấu trúc, reuse output đạt; PNG logo/bao bì gốc được ghép chính xác. Phải kiểm clip nguồn và file render, không dùng motion graphics hay CGI làm cảnh chính. [Hypit Skill](https://github.com/hypit-ai/hypit/blob/main/skills/hypit/SKILL.md) |

### Sơ đồ luồng nghiệp vụ PA5

<img src="diagrams/pa5.svg" alt="Sơ đồ nghiệp vụ PA5: Hypit Runtime, Bach qua HypiHub" style="width:100%;max-width:1100px;border:1px solid #d8e0ea;border-radius:12px">

| Node | Agent/người phụ trách | Tool/API | Skill/SOP; đầu vào → đầu ra/cổng dừng |
|---|---|---|---|
| Y1 | Producer agent | n8n Form/Webhook + asset catalog | `intake-routing`: ảnh/guideline/script → job ID, nhánh A/B, quyền tài sản; thiếu thì hỏi |
| Y2 | Brand/Product agent | Parser/OCR + Terra Responses | `brand-extraction`: tài sản → brand_spec, product_facts và nguồn claim; mâu thuẫn thì dừng |
| Y3 | Script QA agent | Terra + schema validator | `script-preservation`: script nhánh A → QA nguyên văn; không tạo/dừng duyệt brief |
| Y4 | Brief agent | Terra + n8n Form | `brief-proposal`: nhánh B → brief có đề xuất thời lượng/kênh; không tự coi là đã duyệt |
| H1 | Người dùng | n8n Wait Form/Webhook xác thực | `brief-approval`: sửa/duyệt → approved_brief; chặn Y5 và Build nếu chưa duyệt |
| Y5 | Scriptwriter agent | Terra Responses | `script-drafting`: approved_brief → script mới có thoại/timecode; không thêm claim |
| Y6 | Script QA/Cost agent | Schema validator + `hypit estimate/pricing` | `script-validation`: script + rate card → QA và budget; lỗi cứng/vượt trần thì dừng |
| Y7 | Cast/Voice agent | Catalog + Hypit media:Image/Audio + ElevenLabs voice_id | `cast-reuse`: khóa ảnh/giọng/consent từng diễn viên trước Build |
| Y8 | Hypit Director agent | Hypit Skill, Brief/Treatment, Recipe/SVML | `cinematic-shot-authoring`: script → 16 shot refs, prompt, 1080p/9:16, 6s; loại cartoon/CGI |
| Y9 | Video agent | Hypit Runtime + HypiHub Bach Provider | `reference-generation`: Build clip, lưu Result/credits; chặn nếu model không khả dụng hoặc thiếu quote |
| Y10 | QA/Cost agent | Hypit Results/Studio + ffprobe + keyframes | `shot-qa`: mỗi clip 1080×1920, mặt/SKU/điện ảnh đạt; retry từng shot trong budget, không nhận source 720p |
| Y11 | Editor/Audio agent | Hypit SVML/Runtime + ElevenLabs + PNG gốc | `exact-packshot-and-edit`: chỉ clip pass → ghép voice/lip sync/nhạc/sản phẩm; export MP4 |
| Y12 | QA agent | ffprobe + faster-whisper + Hypit Studio | `draft-qa`: xem/nghe file thực tế, đối chiếu script/manifest/cost; lỗi quay lại node liên quan |
| H2 | Người dùng | Hypit Studio/Comments hoặc link file + form duyệt | `final-approval`: duyệt hoặc góp ý theo timestamp; không xuất bản |

Nhánh A: Y1→Y2→Y3→Y6. Nhánh B: Y1→Y2→Y4→H1→Y5→Y6. Sau đó đi chung Y7→Y12→H2. Hypit Skill yêu cầu thống nhất tài khoản, phạm vi và ngân sách **trước tác vụ trả phí**; việc chọn PA5 trong thiết kế chưa phải chấp thuận chi tiền chạy pilot. [Skill Hypit](https://github.com/hypit-ai/hypit/blob/main/skills/hypit/SKILL.md).

### Dự toán phí trực tiếp/video 30 giây PA5

Cùng 96 giây cảnh, 50k/10k token Terra, 500 ký tự TTS, 30 giây nhạc, 12 giây lip sync, 30 giây ASR như PA4. [Rate card công khai](https://hypit.ai/api/hub/public/models) ghi Bach 1080p **25 credits/giây**; tức 96 × 25 = **2.400 credits**. [Gói nạp Hypit](https://hypit.ai/commercial/pricing/) là 2.000 credits/$15, 5.000/$35, 10.000/$65. Bảng dưới dùng **đơn giá quy đổi 2.000 credits/$15**, không cộng giá gói thêm lần nữa. Đây là phép tính consumption, tiền mặt nạp ban đầu khác số tiêu thụ.

| Phí công cụ/API phát sinh | Phép tính | USD quy đổi |
|---|---:|---:|
| HypiHub Bach 1.0 Pro 1080p | 2.400 credits × $15/2.000 credits | $18,00 |
| OpenAI GPT‑6.1 Terra | 50k input + 10k output token | $0,10 |
| ElevenLabs v4 TTS | 500 ký tự | $0,04 |
| Eleven Music | 30 giây | $0,075 |
| Eleven Lipsync | 12 giây | $0,66 |
| ElevenLabs Scribe ASR | 30 giây | ~$0,002 |
| Hypit framework/Runtime + n8n self-host | License trực tiếp trong baseline | $0 |
| **Tổng phần đã định lượng** | | **~$18,88** |

Hai gói 2.000 credits cần **$30 tiền nạp ban đầu**, dùng 2.400, còn 1.600 credits cho job sau. Nếu mua gói 5.000/$35, giá quy đổi 2.400 credits là **$16,80** và tổng khoảng **$17,68**, nhưng tiền nạp ban đầu $35. Gói tháng có giá/credit khác; chỉ phân bổ theo sản lượng và credits thật, không cộng tiền subscription vào cùng credits đã quy đổi. Một retry 6 giây Bach tốn **150 credits ≈ $1,125** theo gói 2.000/$15. Giá $0,125/giây trên rate card là **giá tham chiếu USD**, còn tài khoản Hypit tiêu credits; phải lấy quote `hypit pricing` và receipt trước khi chạy. Chưa tính phí agent nếu dùng AgentSky/cloud workspace, still mới, lưu trữ, phí reference video nếu thêm, token vượt giả định, thuế và lỗi retry khác. Chạy bằng coding agent trên máy sẵn có thay AgentSky để baseline không phát sinh workspace cloud; chi phí agent API đã mô phỏng bằng token Terra, nhưng usage thực tế phải đo.

Kịch bản dự phòng **4/16 clip cần tạo lại một lần**: 24 giây thêm = 600 credits ≈ $4,50 theo gói nạp 2.000/$15; tổng phần đã định lượng khoảng **$23,38/video**. Đây là giả định lập ngân sách, không phải tỷ lệ lỗi đã đo.

**Setup một lần:** cài Skill và executable, tạo project template SVML/SVS/SVRun, Profile/Endpoint HypiHub, n8n gate, catalog diễn viên/giọng, QA và quyền media; báo giờ setup × đơn giá riêng. **Nhân công/video:** duyệt brief nhánh B, QA cinematic/mặt/SKU, sửa project, duyệt bản nháp; báo giờ × đơn giá riêng. Không cộng setup/nhân công vào $18,88.

### Cổng pilot chung cho PA4 và PA5

1. Dùng **cùng bốn cảnh đối chứng** ở mục 9; tải file nguồn ngay sau generator và sau lip sync, ghi `ffprobe` từng file. Nhãn 1080p/9:16 hoặc file xuất cuối 1080×1920 không thay cho bằng chứng từng clip nguồn đúng 1080×1920.
2. Dùng ít nhất hai video/dự án có cùng một diễn viên số và `voice_id`; so ảnh mặt trước/nghiêng, transcript, giọng và lỗi lip sync. Nếu không đạt, ghi tỷ lệ reject và chi phí retry rồi mới cân nhắc model thay thế.
3. Kiểm hệ thống không gọi generator trước H1 ở nhánh B, nhánh A đi thẳng QA script, và H2 không dẫn tới publish. Kiểm logo/bao bì từ PNG gốc và bản dựng có chất footage quay thật.
4. Lưu receipt theo shot, tổng credits/API/token, thời gian thao tác người và thời gian từ đầu vào tới file nháp. Dùng số đo đó thay bảng giả định khi quyết định nền tảng.

**Chưa chọn PA4 hoặc PA5 làm nền tảng cuối.** Hai cấu hình model/provider và giá ở đây là đề xuất để người dùng quyết định và làm pilot; chưa cài tool, chưa gọi API trả phí và chưa tạo video thử.
