# EP01 — Cài Đặt 9Router Trên Mac & Cách Dùng Cơ Bản

> **Trạng thái:** ✅ Đã đăng YouTube — 2026-12-05
> **YouTube:** https://www.youtube.com/watch?v=yPxLX17fzfA
> **Playlist:** [AI Miễn Phí](https://www.youtube.com/playlist?list=PLKniGwl6vJ6I)
> **Thời lượng bản đăng:** 6:58 (418s)
> **Bản phát hành (transcript + chapters + mô tả YouTube):** [script-published.md](file:///Users/richard/freelancer_videos/youtube-coding-for-life/series-9router/ep01-cai-dat-va-su-dung/script-published.md)
> **Thumbnail bản đăng:** [thumbnail-published.jpg](file:///Users/richard/freelancer_videos/youtube-coding-for-life/series-9router/ep01-cai-dat-va-su-dung/thumbnails/thumbnail-published.jpg)

---

## PART 1 — SCRIPT

Bạn có hai tài khoản ChatGPT. Hoặc một ChatGPT, một Claude, thêm một GLM. Tài khoản nào cũng có quota riêng — và tài khoản nào cũng hết đúng lúc bạn đang code dở.

Không có 9Router, hết là bạn phải tự đổi: đăng xuất tài khoản này, đăng nhập tài khoản kia, hoặc vào settings đổi provider, đổi model. Đứt mạch liên tục.

9Router gom hết đống tài khoản đó vào một gateway chạy ngay trên máy bạn, về một endpoint duy nhất: localhost hai-không-một-hai-tám. Tài khoản này hết quota, nó tự chuyển sang tài khoản kế tiếp — cùng provider cũng được, khác provider cũng được. Bạn vẫn ngồi ở đúng tool đó và code tiếp, không phải đổi bất cứ thứ gì. Open source, miễn phí hoàn toàn.

Video này mình cài 9Router từ đầu, tạo một combo toàn model free, rồi test thật trong VS Code để bạn xem nó chuyển tài khoản, chuyển model như thế nào.

Cài đặt thì đơn giản. Mở terminal. node đét-vi — phiên bản hai-sáu-chấm-ba. Chạy en-pi-em install đét-gi 9router. Mười package, hai mươi giây. Gõ 9router. Dashboard mở ra.

Việc đầu tiên — kết nối provider. Tab Nhà cung cấp. Bạn thấy ba nhóm. OAuth Providers — Claude Code, OpenAI Codex, GitHub Copilot, Cursor IDE. Đăng nhập một lần, 9Router tự refresh token. Mỗi provider thêm được nhiều tài khoản — ví dụ hai tài khoản ChatGPT, hai tài khoản Claude. Hết quota tài khoản này, nó tự chuyển sang tài khoản kế tiếp, bạn không phải đăng xuất, đăng nhập lại. Free Tier — MiMo Code Free, OpenCode Free, Kiro AI. Miễn phí, không cần API key. Và API Key Providers — OpenRouter, GLM Coding, DeepSeek, Anthropic. Paste key vào là xong.

Kết nối xong, vào phần hay nhất — Combo. 9Router cho bạn bốn chiến lược. Fallback — thử model theo thứ tự, cái nào fail thì nhảy sang cái tiếp. Vòng tròn — Round Robin, xoay vòng đều giữa các model để chia tải và chia quota. Smart Router — cái mới nhất. Một model điều phối nhỏ đọc prompt trước, rồi chọn model phù hợp nhất trong combo cho request đó. Nó còn cố giữ nguyên một model cho cả phiên làm việc, để không mất cache prompt — chuyển model là cache mất, turn sau tốn token hơn. Nếu model điều phối không trả lời kịp, nó quay về chạy Fallback theo thứ tự như thường. Và Fusion — query tất cả model song song, rồi nhờ một model trọng tài tổng hợp câu trả lời tốt nhất. Chất lượng cao nhất, nhưng tốn nhất — mỗi request là gọi tất cả model, cộng thêm một lần trọng tài.

Mình tạo một combo tên FreeModels. Bấm Add Model — danh sách hiện ra theo provider. Kiro AI có Claude Opus năm, Sonnet năm-chấm-năm, cả thinking. MiMo Code Free — MiMo Auto. Gemini có bốn Argon, ba-chấm-sáu Flash. GLM Coding có năm-chấm-ba. Chọn vài model, chiến lược Fallback. Xong.

Phía dưới là Vision Adapter. Bật lên — nếu model đang dùng không đọc được hình ảnh, 9Router tự chuyển sang model có vision.

Giờ lấy API key. Vào tab Endpoint and Key. Endpoint là localhost hai-không-một-hai-tám slash v1. Bật Require API key. Bấm Create Key, đặt tên. Copy key này.

Thử ngay. Mở VS Code. Vào settings AI provider — Base URL trỏ về localhost hai-không-một-hai-tám slash v1. Paste API key vào. Model chọn combo FreeModels vừa tạo. Gõ một prompt — "Review source code".

Nó chạy. Request đi qua 9Router, 9Router chọn model đầu tiên trong combo. Nếu model đó hết quota — tự nhảy sang model tiếp theo. Bạn không thấy gì. Chỉ thấy kết quả trả về.

Quay lại dashboard — tab Thống kê. Bạn thấy request vừa chạy hiện ngay. Total Requests, Input Tokens, Cached Tokens, Output Tokens, Estimated Cost. Provider graph ở giữa — thấy request chạy qua provider nào. Recent Requests bên phải — model nào xử lý, bao nhiêu token, bao lâu trước. Mọi thứ transparent, real-time.

Một tính năng nữa — Token Saver. Bốn mục. RTK — nén output từ các tool như git diff, grep, ls trước khi gửi cho LLM. Giảm sáu mươi đến chín mươi phần trăm input tokens. Headroom — nén toàn bộ prompt trước khi route đến model. Caveman — nén output của LLM, bớt sáu mươi lăm phần trăm output tokens. Ponytail — Lazy senior dev — hướng model viết code tối giản, ưu tiên stdlib, xóa hơn thêm. Và bạn có thể viết custom system prompt riêng, inject vào mọi request.

Cuối cùng — tab Công cụ. 9Router hỗ trợ hơn hai mươi AI coding tool. Claude Code, Claude Cowork, Cursor, Cline, Roo, Devin CLI, OpenCode, Kilo Code. Mỗi tool có trang config riêng — trỏ endpoint, paste key, chọn combo, gắn MCP server. Config một lần, dùng mãi.

9Router không phải magic. Nó là engineering tốt — một proxy nhỏ chạy local, nhưng cho bạn thứ quan trọng nhất khi code với AI — sự liên tục. Không gián đoạn. Không lo quota. Chỉ code.

---

## PART 2 — SHOT LIST / SCREEN RECORDING GUIDE

**Tổng thời lượng mục tiêu: ~7 phút (~630–770 words, script trên ~620 words)**

**Cài đặt chung:** Dark terminal (iTerm2), font ≥18px. Dashboard v0.5.112 (light hoặc dark tùy lúc quay). Browser: ẩn bookmark bar, 1 tab. VS Code: dark theme, font ≥18px.

| # | Thời lượng | Loại | Narration | Footage | Ghi chú |
|---|-----------|------|-----------|---------|---------|
| 1 | 10s | **[TERM]** | "Bạn có hai tài khoản ChatGPT...đang code dở." | B-roll: nhiều tài khoản/provider, 1 tài khoản báo 429/quota | Cold open |
| 2 | 8s | **[B-ROLL]** | "Không có 9Router, hết là bạn phải tự đổi...Đứt mạch liên tục." | Tay gõ bàn phím + quick cuts đăng xuất/đăng nhập, đổi provider | |
| 3 | 12s | **[BROWSER]** | "9Router gom hết đống tài khoản đó...không phải đổi bất cứ thứ gì. Video này mình cài 9Router từ đầu..." | **001a_install_9router.mov** ~0:00–0:30 | GitHub repo decolua/9router, README architecture diagram |
| 4 | 15s | **[TERM]** | "Cài đặt thì đơn giản...Dashboard mở ra." | **001-install.mov** ~0:45–1:15 | `node -v` → `npm install -g 9router` → `9router` → dashboard mở |
| 5 | 15s | **[BROWSER]** | "Việc đầu tiên — kết nối provider...Paste key vào là xong." | **004_providers.mov** (MỚI) | Tab Nhà cung cấp v0.5.112: scroll OAuth → Free Tier → API Key. Hoặc giữ footage cũ 001-install.mov frame providers |
| 6 | 35s | **[BROWSER]** | "Kết nối xong...Vision Adapter...model có vision." | **004_combos_smart_router.mov** (MỚI) | Tab Combo: 4 chiến lược (dừng Smart Router). Create Combo "FreeModels". Add Model dialog — scroll Kiro AI, MiMo, Gemini, GLM. Chọn Fallback. Vision Adapter toggle ON |
| 7 | 15s | **[BROWSER]** | "Giờ lấy API key...Copy key này." | **004_endpoint_key.mov** (MỚI) | Tab Endpoint & Key: endpoint URL, Require API key ON, Create Key, copy |
| 8 | 25s | **[IDE]** | "Thử ngay. Mở VS Code...kết quả trả về." | **Footage VS Code MỚI** | VS Code: Settings → AI provider → Base URL = localhost:20128/v1, paste API key, model = FreeModels. Gõ prompt "Review source code". Kết quả stream về |
| 9 | 20s | **[BROWSER]** | "Quay lại dashboard — tab Thống kê...real-time." | **004_usage.mov** (MỚI) | Tab Thống kê: total requests, tokens, cost. Provider graph. Recent Requests hiện model vừa chạy. Quay NGAY SAU KHI chạy VS Code để có data mới |
| 10 | 25s | **[BROWSER]** | "Token Saver...inject vào mọi request." | **004_token_saver.mov** (MỚI) | Tab Token Saver: RTK ON, Headroom, Caveman (Full), Ponytail (Full). Custom system prompt nếu có |
| 11 | 20s | **[BROWSER]** | "Tab Công cụ...Config một lần, dùng mãi." | **004_cli_tools.mov** (MỚI) | Tab Công cụ: grid 20+ tools. Rê chuột qua Claude Code, Cowork, Cursor, Cline, Roo, Devin CLI. Bấm vào 1 tool → thấy config page |
| 12 | 8s | **[B-ROLL]** | "9Router không phải magic...Chỉ code." | Tay gõ bàn phím, fade out | |

**Tổng: ~206s visuals + pauses ≈ ~7 phút**

**Thứ tự quay đề xuất (batch recording):**
1. Mở 9Router dashboard → quay clip 5 (providers), 6 (combos), 7 (endpoint key) liên tục
2. Mở VS Code → config 9Router → chạy prompt → quay clip 8
3. Quay lại browser dashboard → tab Thống kê → quay clip 9
4. Tab Token Saver → quay clip 10
5. Tab Công cụ → quay clip 11
6. B-roll tay gõ phím → clip 1, 2, 12

---

## PART 3 — THUMBNAIL IMAGE PROMPTS

**Prompt 1:**
A cinematic photograph of a developer sitting at a dark desk at night, three glowing monitors showing different AI dashboards with routing diagrams and provider connections in green and cyan, the developer's face lit by warm amber monitor glow, shallow depth of field, bokeh city lights through window, dark moody atmosphere, code visible on screens with syntax highlighting in green and cyan on dark background, 8k, photorealistic, like a high-end tech commercial or developer documentary. Not a screenshot, not a tutorial, not cartoon.

**Prompt 2:**
A cinematic close-up photograph of a dark computer screen showing a network routing diagram with glowing neon green and cyan connection lines between circular provider nodes, dramatic rim lighting on the screen edges, dark moody background with purple ambient glow, code text reflecting on the glass surface of the monitor, shallow depth of field, 8k, photorealistic, like a developer documentary. Not a screenshot, not a tutorial, not cartoon.

**Prompt 3:**
A cinematic photograph of a mechanical keyboard with neon green keycap backlighting in a dark room, a terminal window on the monitor behind showing a successful npm install log with green text on black background, dramatic low-key lighting with monitor glow illuminating the scene, coffee cup nearby, shallow depth of field, bokeh city lights through window, 8k, photorealistic, like a high-end tech commercial. Not a screenshot, not a tutorial, not cartoon.

---

## PART 4 — TITLES (10)

1. Tool này cứu tôi khỏi cái bẫy rate limit lúc 2 giờ sáng | Lập trình là cuộc sống
2. Tại sao tôi KHÔNG BAO GIỜ bị hết quota AI nữa | Lập trình là cuộc sống
3. 1 proxy nhỏ, tiết kiệm 40% tiền AI mỗi tháng | Lập trình là cuộc sống
4. Rate limit killed my flow — cho đến khi tôi tìm ra thứ này | Lập trình là cuộc sống
5. Dev thông minh không trả tiền AI gấp đôi — họ dùng gateway | Lập trình là cuộc sống
6. 9Router: cách tôi chạy 5 AI tool chỉ với 1 endpoint | Lập trình là cuộc sống
7. Cài 1 tool, xóa nỗi sợ "quota exhausted" vĩnh viễn | Lập trình là cuộc sống
8. 40+ AI provider, 1 địa chỉ localhost — thay đổi cách tôi code | Lập trình là cuộc sống
9. Đừng trả tiền thêm cho AI — hãy route nó thông minh hơn | Lập trình là cuộc sống
10. Bí mật nhỏ giúp tôi code với AI 24/7 không gián đoạn | Lập trình là cuộc sống

---

## PART 5 — THUMBNAIL PACKAGE (3 options)

### Option 1 — "Hết Quota"

**5a. Image prompt:**
A cinematic photograph, developer silhouette sitting in front of three monitors showing red error screens in a dark room, dramatic neon red and cyan lighting, code text floating and reflecting off the desk surface, dark moody background with city bokeh through rain-streaked window, high contrast, dramatic rim lighting from monitors, deep shadows, vivid saturated neon colors, subject positioned on the right side of the frame leaving empty dark space on the left for text, 8k, 16:9. Photorealistic, not cartoon or illustration.

**5b. Text spec:**
- Line 1: **HẾT QUOTA** — `#00FF41` neon green
- Line 2: **LÚC 2 GIỜ SÁNG** — `#FFFFFF` white
- Line 3 (small badge): **1 TOOL CỨU TẤT CẢ** — `#00FF41` neon green, trên nền badge `#1a1a2e` viền neon

**5c. Typography specs:**
- Canvas 1280×720. Font **JetBrains Mono**.
- Mỗi line cao 110–140px. Line spacing 0.85. Text block ~1/3 frame bên trái.
- Neon glow: duplicate layer, blur 10px, opacity 65%. Black outline 8px.
- Scan-line overlay. Giữ text-free version.

### Option 2 — "1 Endpoint"

**5a. Image prompt:**
A cinematic photograph, a single glowing neon green terminal window floating in a completely dark void, multiple faded provider logos orbiting around it like satellites, dramatic neon green and purple lighting, code fragments floating in the air, extreme contrast between the bright terminal and deep black surroundings, dramatic rim lighting, subject positioned on the right side of the frame leaving empty dark space on the left for text, 8k, 16:9. Photorealistic, not cartoon or illustration.

**5b. Text spec:**
- Line 1: **5 AI TOOL** — `#FFFFFF` white
- Line 2: **1 ENDPOINT** — `#00FF41` neon green
- Line 3 (small badge): **MIỄN PHÍ** — `#00FF41` neon green, nền badge `#1a1a2e` viền neon

**5c. Typography specs:**
- Canvas 1280×720. Font **Anton**. Mỗi line cao 120–140px. Line spacing 0.85.
- Neon glow: duplicate layer, blur 12px, opacity 70%. Black outline 8px.
- Scan-line overlay. Giữ text-free version.

### Option 3 — "Smart Router"

**5a. Image prompt:**
A cinematic photograph, a glowing holographic brain-like neural network floating above a dark coding desk, five colored routing paths emanating from it to different AI provider logos arranged in a semicircle, dramatic neon green and purple lighting, code fragments and data streams flowing along the paths, dark moody background with monitor glow, high contrast, deep shadows, subject positioned on the right side of the frame leaving empty dark space on the left for text, 8k, 16:9. Photorealistic, not cartoon or illustration.

**5b. Text spec:**
- Line 1: **SMART ROUTER** — `#00FF41` neon green
- Line 2: **AI CHỌN MODEL** — `#FFFFFF` white
- Line 3: **GIÚP BẠN** — `#FFFFFF` white

**5c. Typography specs:**
- Canvas 1280×720. Font **JetBrains Mono**. Mỗi line cao 110–130px. Line spacing 0.85.
- Neon glow: duplicate layer, blur 10px, opacity 65%. Black outline 8px.
- Scan-line overlay. Giữ text-free version.
