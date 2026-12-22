"""Generate the five standalone SVG workflow diagrams embedded in the design."""

from pathlib import Path
from xml.sax.saxutils import escape


OUT = Path(__file__).parent / "diagrams"
OUT.mkdir(exist_ok=True)

W, CARD_W, CARD_H = 1800, 620, 150
CX = (W - CARD_W) // 2
LX, RX = 100, 1080
FONT = "Inter, Arial, sans-serif"


def node(n, x, y, color="#315f9b"):
    title, role, tool, sop, gate = n["title"], n["role"], n["tool"], n["sop"], n["gate"]
    lines = [f"Phụ trách: {role}", f"Tool: {tool}", f"Skill/SOP: {sop}", f"Đầu ra/cổng: {gate}"]
    out = [
        f'<g class="node"><rect x="{x}" y="{y}" width="{CARD_W}" height="{CARD_H}" rx="18" fill="#ffffff" stroke="{color}" stroke-width="3"/>',
        f'<rect x="{x}" y="{y}" width="72" height="30" rx="14" fill="{color}"/>',
        f'<text x="{x + 36}" y="{y + 21}" text-anchor="middle" class="id">{escape(n["id"])}</text>',
        f'<text x="{x + 88}" y="{y + 23}" class="title">{escape(title)}</text>',
    ]
    for i, line in enumerate(lines):
        out.append(f'<text x="{x + 22}" y="{y + 54 + i * 23}" class="meta">{escape(line)}</text>')
    out.append("</g>")
    return "\n".join(out)


def arrow(x1, y1, x2, y2, color="#64748b"):
    return f'<path d="M{x1},{y1} L{x2},{y2}" fill="none" stroke="{color}" stroke-width="3" marker-end="url(#arrow)"/>'


def routed(points, color="#64748b"):
    d = "M" + " L".join(f"{x},{y}" for x, y in points)
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="3" marker-end="url(#arrow)"/>'


def branch_nodes(prefix, names):
    p = prefix
    n3, n4, h1, n5 = names
    return n3, n4, h1, n5


def render(name, title, prefix, first, second, branch_a, branch_b, script_node, after, split=None, h1_tool="n8n Wait Form/Webhook"):
    parts = [f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} 2800" role="img" aria-labelledby="title desc">
<title id="title">{escape(title)}</title><desc id="desc">Workflow with tools, responsible roles, skills or SOPs, outputs and gates in every node.</desc>
<defs><marker id="arrow" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#64748b"/></marker></defs>
<style>
text {{ font-family:{FONT}; fill:#15243a }}
.canvas-title {{ font-size:30px; font-weight:750; fill:#10223d }}
.subtitle {{ font-size:17px; fill:#52657d }}
.title {{ font-size:22px; font-weight:700 }}
.id {{ font-size:14px; font-weight:700; fill:#fff }}
.meta {{ font-size:18px; fill:#394a60 }}
.branch {{ font-size:16px; font-weight:700; fill:#34506e }}
.badge {{ font-size:14px; font-weight:700; fill:#fff }}
</style>
<rect width="100%" height="100%" fill="#f6f8fb"/>
<text x="90" y="52" class="canvas-title">{escape(title)}</text>
<text x="90" y="78" class="subtitle">Mỗi node ghi vai phụ trách · tool · skill/SOP · đầu ra/cổng</text>
''']

    y1, y2 = 110, 295
    parts.append(arrow(CX + CARD_W / 2, y1 + CARD_H, CX + CARD_W / 2, y2 - 8))
    parts.append(node(first, CX, y1))
    parts.append(node(second, CX, y2))

    split_y, branch_y = 465, 495
    parts.append('<text x="310" y="458" class="branch">Kịch bản đã có — QA nguyên văn</text>')
    parts.append('<text x="1260" y="458" class="branch">Chỉ có ảnh + brand guideline</text>')
    parts.append(routed([(CX + CARD_W / 2, y2 + CARD_H), (CX + CARD_W / 2, split_y), (LX + CARD_W / 2, split_y), (LX + CARD_W / 2, branch_y - 8)]))
    parts.append(routed([(CX + CARD_W / 2, y2 + CARD_H), (CX + CARD_W / 2, split_y), (RX + CARD_W / 2, split_y), (RX + CARD_W / 2, branch_y - 8)]))
    parts.append(node(branch_a, LX, branch_y, "#4774a6"))
    parts.append(node(branch_b, RX, branch_y, "#4774a6"))

    h_y, script_y, join_y = 680, 865, 1050
    parts.append(arrow(RX + CARD_W / 2, branch_y + CARD_H, RX + CARD_W / 2, h_y - 8))
    parts.append(node({"id":"H1", "title":"Duyệt brief", "role":"Người dùng", "tool":h1_tool, "sop":"brief-approval", "gate":"approved_brief; chưa duyệt thì dừng"}, RX, h_y, "#8a5bb5"))
    parts.append(arrow(RX + CARD_W / 2, h_y + CARD_H, RX + CARD_W / 2, script_y - 8))
    parts.append(node(script_node, RX, script_y, "#4774a6"))

    merge_x = CX + CARD_W / 2
    parts.append(routed([(LX + CARD_W / 2, branch_y + CARD_H), (LX + CARD_W / 2, join_y), (merge_x, join_y + 25)]))
    parts.append(routed([(RX + CARD_W / 2, script_y + CARD_H), (RX + CARD_W / 2, join_y), (merge_x, join_y + 25)]))

    y = 1090
    if split:
        for n in after:
            parts.append(arrow(merge_x, y - 30, merge_x, y - 8))
            parts.append(node(n, CX, y))
            y += 185
        left, right, merged = split
        split_mid = y + 5
        parts.append(routed([(merge_x, y - 30), (merge_x, split_mid), (LX + CARD_W / 2, split_mid), (LX + CARD_W / 2, split_mid + 28)]))
        parts.append(routed([(merge_x, split_mid), (RX + CARD_W / 2, split_mid), (RX + CARD_W / 2, split_mid + 28)]))
        parts.append(node(left, LX, split_mid + 35, "#2f8b72"))
        parts.append(node(right, RX, split_mid + 35, "#2f8b72"))
        merge2 = split_mid + CARD_H + 75
        parts.append(routed([(LX + CARD_W / 2, split_mid + 35 + CARD_H), (LX + CARD_W / 2, merge2), (merge_x, merge2 + 25)]))
        parts.append(routed([(RX + CARD_W / 2, split_mid + 35 + CARD_H), (RX + CARD_W / 2, merge2), (merge_x, merge2 + 25)]))
        y = merge2 + 50
        for n in merged:
            parts.append(arrow(merge_x, y - 20, merge_x, y - 8))
            parts.append(node(n, CX, y))
            y += 185
    else:
        for n in after:
            parts.append(arrow(merge_x, y - 30, merge_x, y - 8))
            parts.append(node(n, CX, y))
            y += 185

    parts.append('<text x="90" y="2745" class="subtitle">QA cứng: footage người thật/AI mô phỏng quay thật · 1080×1920 · logo/bao bì gốc · chi phí trong giới hạn</text>')
    parts.append("</svg>")
    (OUT / f"{name}.svg").write_text("\n".join(parts), encoding="utf-8")


def n(id_, title, role, tool, sop, gate):
    return {"id": id_, "title": title, "role": role, "tool": tool, "sop": sop, "gate": gate}


branch_p1 = n("P5", "Viết kịch bản mới", "Scriptwriter agent", "Responses Structured Outputs", "script-drafting", "script + scene/timecode theo brief đã duyệt")
render("pa1", "PA1 · LTX Studio + Flows", "P", n("P1", "Nhận đầu vào", "Producer agent", "n8n Form/Webhook + PostgreSQL", "intake-routing", "job_id + nhánh A/B; dừng nếu thiếu quyền/file"), n("P2", "Trích brand/product facts", "Brand/Product agent", "Parser/OCR + Responses API", "brand-extraction", "brand_spec + claim source; hỏi nếu mâu thuẫn"), n("P3", "QA kịch bản có sẵn", "Script QA agent", "Structured Outputs + validator", "script-preservation", "giữ thoại gốc; dừng lỗi claim/thiếu dữ kiện"), n("P4", "Đề xuất brief", "Brief agent", "Responses Structured Outputs", "brief-proposal", "brief + thời lượng/kênh để người duyệt"), branch_p1, [n("P6", "QA script + cost", "Script QA/Cost agent", "Schema validator + LLM", "script-validation", "claim/timing/cost pass; dừng lỗi cứng"), n("V1", "Lấy diễn viên và giọng", "Cast agent", "LTX Elements + catalog", "cast-reuse", "character_id/voice_id đúng version"), n("V2", "Storyboard", "Storyboard agent", "LTX Studio Storyboard", "shot-planning", "shot list theo script; dừng cảnh mơ hồ"), n("V3", "Tạo video nguồn", "Shot agent", "LTX Flows image-to-video", "shot-generation", "clip dọc 1080×1920; kiểm cinematic look"), n("V4", "Packshot + dựng", "Product/Editor agent", "PNG gốc + Studio Timeline/FFmpeg", "exact-packshot", "ghép asset thật + thoại/nhạc/timecode"), n("V5", "QA hình/âm thanh/chi phí", "QA agent", "ffprobe + ASR + visual review", "draft-qa", "chặn lỗi cinematic/face/product/claim"), n("H2", "Duyệt video hoàn chỉnh", "Người dùng", "Form/link duyệt", "final-approval", "duyệt hoặc góp ý theo scene; không tự đăng")])

branch_p2 = n("N5", "Viết kịch bản mới", "Scriptwriter agent", "Responses Structured Outputs", "script-drafting", "script + scene/timecode theo brief đã duyệt")
render("pa2", "PA2 · n8n + LTX API + FLUX + FFmpeg", "N", n("N1", "Nhận đầu vào", "Producer agent", "n8n Form/Webhook + PostgreSQL", "intake-routing", "job_id + nhánh A/B; dừng nếu thiếu quyền/file"), n("N2", "Trích brand/product facts", "Brand/Product agent", "Parser/OCR + Responses API", "brand-extraction", "brand_spec + claim source; hỏi nếu mâu thuẫn"), n("N3", "QA kịch bản có sẵn", "Script QA agent", "Structured Outputs + validator", "script-preservation", "giữ thoại gốc; dừng lỗi claim/thiếu dữ kiện"), n("N4", "Đề xuất brief", "Brief agent", "Responses Structured Outputs", "brief-proposal", "brief + thời lượng/kênh để người duyệt"), branch_p2, [n("N6", "QA script + cost", "Script QA/Cost agent", "JSON Schema + validator + LLM", "script-validation", "claim/timing/cost pass; dừng lỗi cứng"), n("N7", "Khóa cast/voice reference", "Cast/Voice agent", "Catalog + FLUX reference + WAV", "cast-reuse", "reference/voice ID đã duyệt"), n("N8", "Lập shot manifest", "Shot Planner agent", "Responses API + n8n Code", "shot-routing", "scene type, prompt, retry budget"), n("N9", "Tạo still tham chiếu", "Image agent", "fal FLUX.2 Pro API", "reference-still", "still 1080×1920; không vẽ lại bao bì"), n("N10", "Tạo clip AI", "Video agent", "LTX v2 I2V API", "video-generation", "clip 1080×1920; log job/chi phí"), n("N11", "QA/retry", "QA/Cost agent", "ffprobe + faster-whisper + retry", "shot-qa", "chặn sai cinematic/size/face/voice; retry có trần"), n("N12", "Packshot + dựng", "Product/Editor agent", "FFmpeg + PNG gốc + WAV", "exact-packshot", "MP4 + QA/cost manifest"), n("H2", "Duyệt video hoàn chỉnh", "Người dùng", "Form/link duyệt", "final-approval", "duyệt hoặc góp ý theo scene; không tự đăng")])

render("pa3", "PA3 · n8n + Runpod + ComfyUI/LTX self-host", "G", n("G1", "Nhận đầu vào", "Producer agent", "n8n Form/Webhook + PostgreSQL", "intake-routing", "job_id + nhánh A/B; dừng nếu thiếu quyền/file"), n("G2", "Trích brand/product facts", "Brand/Product agent", "Parser/OCR + Responses API", "brand-extraction", "brand_spec + claim source; hỏi nếu mâu thuẫn"), n("G3", "QA kịch bản có sẵn", "Script QA agent", "Structured Outputs + validator", "script-preservation", "giữ thoại gốc; dừng lỗi claim/thiếu dữ kiện"), n("G4", "Đề xuất brief", "Brief agent", "Responses Structured Outputs", "brief-proposal", "brief + thời lượng/kênh để người duyệt"), n("G5", "Viết kịch bản mới", "Scriptwriter agent", "Responses Structured Outputs", "script-drafting", "script + scene/timecode theo brief đã duyệt"), [n("G6", "QA script + cost", "Script QA/Cost agent", "Schema validator + LLM", "script-validation", "claim/timing/cost pass; dừng lỗi cứng"), n("G7", "Khóa cast/voice reference", "Cast/Audio agent", "Catalog + FLUX ref + WAV", "cast-reference", "character_id/voice_id + still đã duyệt"), n("G8", "Lập cinematic shot manifest", "Render Planner agent", "n8n Code + ComfyUI manifest", "cinematic-shot-planning", "camera/light/prompt/GPU hours; loại cartoon/CGI"), n("G9", "Cấp GPU sau cổng QA", "Infrastructure agent", "Runpod Pod API/CLI", "gpu-lifecycle", "Pod/job ID + giờ tính phí")], (n("G10", "Tạo cảnh có người kiểu quay thật", "Live-action Video agent", "ComfyUI + LTX‑2.5 I2V", "live-action-generation", "1080×1920; chặn CGI/hoạt hình"), n("G11", "Tạo cảnh sản phẩm/phụ", "Product/Atmosphere agent", "FLUX still + ComfyUI/LTX", "product-plate", "clip dọc + packshot ghép asset gốc"), [n("G12", "Dựng bản nháp", "Editor agent", "FFmpeg + WAV/BGM + PNG gốc", "final-edit", "MP4 + manifest; dừng lỗi timeline"), n("G13", "QA điện ảnh + cost + dừng Pod", "QA/Cost agent", "ffprobe + ASR + visual review + Runpod API", "draft-qa-cinematic", "chặn lỗi style/size/face/product/chi phí"), n("H2", "Duyệt video hoàn chỉnh", "Người dùng", "Form/link duyệt", "final-approval", "duyệt hoặc góp ý theo scene; không tự đăng")]))

render("pa4", "PA4 · OpenMontage + fal HappyWan", "O",
       n("O1", "Nhận tài sản và chọn nhánh", "Producer agent", "OpenMontage dispatcher", "intake-routing", "job ID + quyền; thiếu thì hỏi"),
       n("O2", "Trích brand/product facts", "Brand/Product agent", "Parser/OCR + Terra API", "brand-extraction", "brand_spec + nguồn claim; lỗi thì dừng"),
       n("O3", "QA kịch bản có sẵn", "Script QA agent", "Terra + schema validator", "script-preservation", "giữ nguyên thoại; lỗi thì hỏi"),
       n("O4", "Đề xuất brief", "Brief agent", "Terra + proposal artifact", "brief-proposal", "brief/thời lượng/kênh để duyệt"),
       n("O5", "Viết kịch bản mới", "Scriptwriter agent", "Terra + script artifact", "script-drafting", "script theo brief đã duyệt"),
       [n("O6", "QA script + trần tiền", "Script QA/Cost agent", "Schema + reviewer", "script-validation", "claim/timing/cost đạt mới qua"),
        n("O7", "Khóa diễn viên và giọng", "Cast/Voice agent", "Catalog + ElevenLabs", "cast-reuse", "character_id/voice_id có quyền"),
        n("O8", "Lập shot plan điện ảnh", "Shot Planner agent", "OpenMontage scene_plan", "cinematic-shot-plan", "camera/light/9:16; loại CGI"),
        n("O9", "Tạo clip tham chiếu 1080", "Video agent", "fal HappyWan I2V", "reference-shot-generation", "clip 1080×1920; log phí"),
        n("O10", "QA từng cảnh và retry", "QA/Cost agent", "ffprobe + keyframes", "shot-qa", "chặn lỗi mặt/SKU/style/size"),
        n("O11", "Dựng và xử lý âm thanh", "Editor/Audio agent", "Remotion/FFmpeg + ElevenLabs", "exact-packshot-and-edit", "MP4 + packshot PNG gốc"),
        n("O12", "QA toàn video", "QA agent", "ffprobe + ASR + review", "draft-qa", "QA/cost report; lỗi quay lại"),
        n("H2", "Duyệt video hoàn chỉnh", "Người dùng", "Link/tệp duyệt", "final-approval", "duyệt hoặc góp ý; không publish")],
       h1_tool="OpenMontage checkpoint")

render("pa5", "PA5 · Hypit + HypiHub Bach", "Y",
       n("Y1", "Nhận tài sản và chọn nhánh", "Producer agent", "n8n Form + catalog", "intake-routing", "job ID + quyền; thiếu thì hỏi"),
       n("Y2", "Trích brand/product facts", "Brand/Product agent", "Parser/OCR + Terra API", "brand-extraction", "brand_spec + nguồn claim; lỗi thì dừng"),
       n("Y3", "QA kịch bản có sẵn", "Script QA agent", "Terra + schema validator", "script-preservation", "giữ nguyên thoại; lỗi thì hỏi"),
       n("Y4", "Đề xuất brief", "Brief agent", "Terra + n8n Form", "brief-proposal", "brief/thời lượng/kênh để duyệt"),
       n("Y5", "Viết kịch bản mới", "Scriptwriter agent", "Terra Responses", "script-drafting", "script theo brief đã duyệt"),
       [n("Y6", "QA script + báo giá", "Script QA/Cost agent", "Schema + hypit pricing", "script-validation", "claim/timing/cost đạt mới qua"),
        n("Y7", "Khóa diễn viên và giọng", "Cast/Voice agent", "Catalog + Hypit media", "cast-reuse", "character_id/voice_id có quyền"),
        n("Y8", "Viết Recipe và shot graph", "Hypit Director agent", "Hypit Skill + SVML/SVS", "cinematic-shot-authoring", "shot 1080p/9:16; loại CGI"),
        n("Y9", "Build cảnh 1080p", "Video agent", "Hypit + HypiHub Bach", "reference-generation", "Result + credits; thiếu quote thì dừng"),
        n("Y10", "QA từng cảnh và retry", "QA/Cost agent", "Hypit Results + ffprobe", "shot-qa", "chặn lỗi mặt/SKU/style/size"),
        n("Y11", "Dựng và xử lý âm thanh", "Editor/Audio agent", "Hypit Runtime + ElevenLabs", "exact-packshot-and-edit", "MP4 + packshot PNG gốc"),
        n("Y12", "QA toàn video", "QA agent", "ffprobe + ASR + Studio", "draft-qa", "QA/cost report; lỗi quay lại"),
        n("H2", "Duyệt video hoàn chỉnh", "Người dùng", "Hypit Studio/Comments", "final-approval", "duyệt hoặc góp ý; không publish")])

