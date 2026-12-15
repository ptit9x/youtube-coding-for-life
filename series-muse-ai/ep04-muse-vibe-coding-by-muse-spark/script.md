# EP04 — Vibe Coding Với Muse Spark: Thử Code ERP Dashboard

> **Trạng thái:** ✅ Đã đăng YouTube — 2026-11-23
> **URL:** https://www.youtube.com/watch?v=Gku_JItpozQ
> **Thời lượng:** 6:22 (382s)
> **Kênh:** [@laptrinhlacuocsong](https://youtube.com/@laptrinhlacuocsong)

---

## PART 1 — SCRIPT

Chào mọi người, hôm nay mình sẽ thử code một ERP dashboard bằng Muse — xem chất lượng code của nó ra sao.

Trước khi làm điều này, mình sẽ nhờ Chát-gi-pi-ti để định nghĩa các prompt sẽ dùng trong Muse. Bạn nên làm điều này nhé, vì Chát-gi-pi-ti hay Cờ-lốt lên plan rất tốt.

Giờ mình prompt như sau.

### 🎬 PROMPT 0 — Dùng ChatGPT soạn Master Prompt ERP (ChatGPT)

> **Mục đích:** Tạo blueprint chi tiết cho toàn bộ ERP, chia bước triển khai.
> **Conversation:** Mới trong ChatGPT web. Tên conversation sẽ thành "Prompt xây dựng ERP".
> **Prompt:**
> ```text
> Tôi muốn làm một ERP bằng ReactJS + Vite, hãy cho tôi một prompt đầy đủ
> ```
> **Kết quả mong đợi:** ChatGPT trả về tech stack bảng rõ ràng (React 19 + Vite + TypeScript, shadcn/ui, Zustand, TanStack, Recharts...), mười module ERP, Master Prompt bằng English (project name "Nexus ERP"), và chia ba bước — mỗi bước có nút "Copy prompt":
> - Bước 1 — Foundation & Layout (Phase 1+2)
> - Bước 2 — Authentication & Dashboard (Phase 3+4)
> - Bước 3 — Complete Business Module (Phase 5+6)

Chát-gi-pi-ti trả về một prompt rất dài với nhiều module. Bạn có thể thấy nó còn chia thành nhiều prompt nhỏ theo từng bước. Video này mình sẽ thử prompt hai bước đầu của nó để làm UI trước nhé.

Đây gọi là meta-prompting. Dùng một AI soạn yêu cầu chi tiết, AI khác thực hiện.

Bước hai: cài SKILL. SKILL là file markdown chứa quy tắc, pattern, giới hạn — AI đọc trước khi viết code. Thay vì AI tự quyết kiến trúc, SKILL nói cho nó biết: dùng component nào, không dùng gì.

Mình tìm được một vài SKILL phổ biến tại trang aitmpl.com. Trên đó có chín trăm ba mươi hai SKILL miễn phí. Tìm "tailw" ra Tailwind Patterns, Senior Frontend — đủ cả. Link trong phần mô tả video.

Giờ mình sẽ cài lần lượt bằng câu lệnh nhé.

### 🎬 PROMPT 1 — Cài SKILL bằng Claude Code Templates CLI (Terminal)

> **Mục đích:** Cài hai bộ SKILL UI/UX vào thư mục `.claude/skills/` của project.
> **Conversation:** Terminal iTerm2, thư mục `vibe-coding-dashboard-with-muse` (Git repo trống).
> **Lệnh chạy:**
> ```bash
> npx claude-code-templates@latest --skill creative-design/frontend-design
> npx claude-code-templates@latest --skill creative-design/ui-ux-pro-max
> ```
> **Kết quả mong đợi:** `.claude/skills/frontend-design/` (2 files) và `.claude/skills/ui-ux-pro-max/` (27 files) — cài từ aitmpl.com (Claude Code Templates v1.33.1).

`frontend-design` là SKILL từ Anthropic — dạy AI tránh năm dấu hiệu "AI slop". `ui-ux-pro-max` chứa năm mươi style, hai mươi mốt palette, pre-delivery checklist. Hai mươi bảy file.

Giờ mình có hai thứ: Master Prompt từ Chát-gi-pi-ti và SKILL rules trong project. Ghép lại rồi đưa cho Muse.

Trước tiên mình cài đặt Muse Desktop nhé. Bạn tải về từ trang chính thức, cài như app bình thường. Muse đã kết nối Mac qua Computer Use, nên nó có thể ghi file trực tiếp vào thư mục trên máy bạn.

Giờ mình paste prompt từ Chát-gi-pi-ti vào Muse.

### 🎬 PROMPT 2 — Paste prompt vào Muse desktop app (Muse)

> **Mục đích:** Dùng Muse desktop app build Phase 1 và Phase 2: foundation, design system, layout, sidebar, header, routing, theme switching.
> **Conversation:** Mới trong Muse desktop app — "Code verification for Muse dashboard".
> **Chuẩn bị:** Muse đã kết nối Mac qua Computer Use, thư mục `vibe-coding/vibe-coding-dashboard-with-muse` đã có sẵn trên máy.
> **Prompt:**
> ```text
> Tao muốn kiểm chứng cách mày viết Code. Tao sẽ đưa mày prompt và mày sẽ code vào thư mục vibe-coding/vibe-coding-dashboard-with-muse cho tao nhé
> ```
> **Sau khi Muse xác nhận thư mục trống, paste tiếp:**
> ```text
> Using the ERP Master Prompt, implement Phase 1 and Phase 2 only. Build the complete React + Vite foundation, modern enterprise design system, responsive layout, sidebar, header, routing, theme switching, and reusable application shell. Create actual runnable code. Validate the build and fix errors before stopping.
> => Nhớ dùng skill trong đó nhé
> ```
> **Kết quả mong đợi:** Muse bắt đầu Listing files → Checking environment → Building foundation. Ghi trực tiếp ba mươi sáu file vào thư mục trên Mac.

Trong lúc Muse xử lý, mình giải thích. Cái mình đang dùng là Muse Spark — một thằng cùi bắp của Muse thôi. Nó có giao diện đồ họa, chat trực tiếp, ghi file qua Computer Use. Nhưng không đọc được file có sẵn, không chạy terminal, không có git diff. Muse Code thì ngược lại — CLI thuần chạy trong terminal, đọc sửa file trực tiếp, chạy en-pi-em, chạy test, có git. Nhưng không có GUI. Hai sản phẩm khác nhau, bổ sung cho nhau. Video này mình dùng Spark.

Mình mở Settings xem quota. Free plan đã dùng chín mươi ba phần trăm, hai mươi bảy tỷ additional token còn lại. Token không phải vô hạn.

Muse xong. Mình chạy `npm install`, `npm run dev`. Browser mở `localhost:5173`. Ledgerline ERP hiện ra — sidebar, header, theme switcher, Settings page. DevTools sạch.

Review code một chút, thấy khá ổn nhé. Mặc dù mình không yêu cầu làm feature-based nhưng nó cũng đã biết cách chia folder, phân bổ common components và chia các pages riêng biệt. Code TypeScript chuẩn, state management rõ ràng.

Tuy nhiên bạn có thể thấy một nhược điểm — Muse App không cho chọn thư mục output. Và cái UI desktop này có thể bạn chưa quen. Vì thế mình có cài thêm một repository tên `muse2api` để biến muse.ai thành OpenAI-compatible API — nghĩa là bất kỳ tool nào hỗ trợ OpenAI API đều kết nối được với Muse.

Bạn tải về và cài đặt theo hướng dẫn trong repo nhé. Link mình để trong mô tả video.

### 🎬 PROMPT 3 — Setup muse2api (Browser + Terminal)

> **Mục đích:** Cài và cấu hình muse2api để VS Code dùng được Muse model qua chuẩn OpenAI API.
> **Các bước:**
> 1. Mở GitHub `www222fff/muse2api` — async gateway biến muse.ai thành OpenAI-compatible API. FastAPI, Python, pluggable drivers.
> 2. Cài Chrome extension `muse2api-extension` bằng Developer Mode → Load unpacked.
> 3. Mở extension popup trên muse.ai → nhập Gateway URL `http://127.0.0.1:18610`, Admin Key, account label `muse-main`.
> 4. Dashboard chuyển Healthy — một trên một accounts ready.
> 5. Request log xác nhận: GET `/v1/models` 200, POST `/v1/chat/completions` gpt-4o 200.

`muse2api` nhận request theo chuẩn OpenAI, chuyển sang Muse backend. Bất kỳ tool nào hỗ trợ OpenAI API — Zoo Code, LobeChat, Cherry Studio — đều kết nối được.

Sau đó mình mở VS Code lên, cài Zoo Code Extension. Zoo Code là một coding agent chạy trong VS Code, tương tự Cờ-lốt Code hay Cơ-xờ.

### 🎬 PROMPT 4 — Config Zoo Code + tạo API key (VS Code)

> **Mục đích:** Kết nối Zoo Code extension với muse2api, tạo API key riêng cho VS Code.
> **Config Zoo Code:** Provider OpenAI Compatible, Base URL `http://localhost:18610/v1`, API Key từ muse2api dashboard, Model `gpt-4o` (muse2api map sang `muse-chat`), context window một trăm hai mươi tám ngàn token.
> **Cài thêm skill:**
> ```bash
> npx claude-code-templates@latest --skill web-development/shadcn
> ```
> **Kết quả mong đợi:** Zoo Code gửi request qua muse2api, dashboard log hiện streaming muse-chat 200 OK, latency ba trăm ba mươi mili-giây.

Dashboard muse2api hiện request từ VS Code Key — streaming muse-chat qua tài khoản muse-main, tất cả 200 OK. Kết nối hoạt động.

Rồi mình thử prompt code như bình thường trong Zoo Code — giống như dùng bất kỳ coding agent nào khác.

Nhưng có một vấn đề. Zoo Code gửi tool definitions cho muse2api, nhưng muse2api đang chạy driver `mock` — chỉ trả text giả, không hiểu function calling. Lỗi hiện: "The model provided text but did not call any of the required tools."

### 🎬 PROMPT 5 — Fix driver mock → browser (Terminal)

> **Mục đích:** Chuyển muse2api từ mock driver sang browser driver để hỗ trợ tool calling.
> **Fix:** Trong file `.env`, đổi `MUSE2API_DRIVER=mock` thành `MUSE2API_DRIVER=browser`. Restart server.
> **Sau đó prompt Zoo Code:**
> ```text
> scan code and add CLAUDE.md for muse project
> ```
> **Kết quả mong đợi:** Zoo Code scan codebase, tạo `CLAUDE.md` — file context cho AI coding agent: scope Phase 1+2, negative constraints (no backend, no real auth), kiến trúc hiện tại.

Zoo Code tạo thành công `CLAUDE.md — Ledgerline ERP (Operations Console)`. File này giống bản đồ cho AI — nói rõ cái gì đã có, cái gì chưa có, không được giả định. AI đọc file này trước mỗi lần viết code.

Tiếp, mình prompt Phase 3 và 4 trong Muse.

Muse lên plan: mock authentication bốn tài khoản — admin, manager, accountant, viewer — tất cả dùng password `demo123`. AuthProvider, route guards, RBAC mười một quyền, permission-aware navigation.

Muse thực hiện. Browser demo: Login page có branding Ledgerline xanh đậm, bốn tài khoản demo bấm một click. Đăng nhập admin, dashboard hiện: KPI cards, Revenue trend chart sáu mươi ba phẩy hai triệu đồng, biểu đồ đơn hàng bốn ngàn hai trăm ba mươi ba đơn, Cash flow, Stock alerts.

Mở VS Code. File `CLAUDE.md` cập nhật tới Phase 4. Code `login-page.tsx` — TypeScript chuẩn, state management rõ, JSDoc comment giải thích scope từng phase.

Mặc dù khá là cùi bắp nhưng chúng ta có thể thấy Muse Spark cũng hỗ trợ coding được. Nếu bạn có app nhỏ muốn làm và cần tìm một giải pháp tiết kiệm, free, thì Muse cũng là một lựa chọn tốt.

Workflow tóm lại: dùng Chát-gi-pi-ti soạn Master Prompt, cài SKILL vào project, paste cho Muse build, rồi kết hợp muse2api với Zoo Code nếu muốn dùng trong VS Code. Không phức tạp, nhưng mỗi bước đều giúp code AI viết ra tốt hơn.

Comment cho mình biết bạn thử Muse chưa nhé.

Tập sau, mình cài đặt Muse vận hành Colab CLI — GPU T4 free, Whisper phụ đề, giọng đọc tiếng Việt, tự dựng Short. Mình là Richard. Lập trình là cuộc sống.

---

## PART 2 — SHOT LIST / SCREEN RECORDING GUIDE

**Tổng thời lượng mục tiêu: ~14:00 (840 giây) — tua nhanh các đoạn chờ.**

**Lưu ý:** Tất cả footage đã quay. Shot list map vào 9 video clip thực tế. Thời lượng là sau khi tua nhanh đoạn AI processing.

| # | Video clip | Raw duration | Edited est. | Loại | Narration | Footage |
|---|---|---:|---:|---|---|---|
| 1 | `001_prompt_by_chatgpt.mov` | 3:51 | 90s | **[BROWSER]** | "Bạn mở ChatGPT… meta-prompting… chia ba bước" | ChatGPT: gõ yêu cầu ERP → tech stack table (shadcn, Zustand, TanStack) → 10 module → Master Prompt → host yêu cầu rút ngắn UI-first → 3 bước với nút Copy. Tua nhanh ChatGPT processing. |
| 2 | `002_install_skill.mov` | 5:26 | 80s | **[TERM + BROWSER]** | "SKILL là file markdown… cài bằng CLI… 932 skill trên aitmpl" | Terminal: `cd vibe-coding-dashboard-with-muse` (thư mục trống) → `npx claude-code-templates --skill creative-design/frontend-design` (2 files) → `--skill creative-design/ui-ux-pro-max` (27 files). Browser: aitmpl.com/skills/ search "tailw". |
| 3 | `003_prompt_in_muse.mov` | 3:50 | 70s | **[MUSE APP]** | "Ghép lại đưa cho Muse… ghi file trực tiếp… quota 93%" | Muse desktop app: conversation "Code verification for Muse dashboard". Paste prompt Phase 1+2 + "=> Nhớ dùng skill". Muse: Listing files → Checking environment → Building foundation. VS Code kiểm tra folder. Settings: Free plan 93% used, 27B tokens. |
| 4 | `scene-004-spark-vs-code.html` | — | 15s | **[DIAGRAM]** | "Cái mình đang dùng là Muse Spark… Muse Code thì ngược lại… hai sản phẩm khác nhau" | Graphic HTML animation: bảng so sánh Muse Spark (desktop, GUI, Computer Use, không terminal) vs Muse Code (CLI, terminal, file system, không GUI). Record bằng `node record.mjs` hoặc screen-record trình duyệt. |
| 5 | `005-introduce_muse2api.mov` | 0:33 | 30s | **[BROWSER]** | "muse2api… async gateway… OpenAI-compatible" | GitHub `www222fff/muse2api`: 380 stars, v0.4.0, FastAPI, pluggable drivers. Scroll README, highlight `/v1/chat/completions`. |
| 6 | `006_config_muse2api.mov` | 3:57 | 60s | **[BROWSER]** | "Cài extension… import cookie… dashboard Healthy" | Chrome extensions Developer Mode → Load unpacked `muse2api-extension`. Popup trên muse.ai: Gateway URL `127.0.0.1:18610`, Admin Key, account label. Dashboard: Healthy 1/1, request log GET/POST 200. |
| 7 | `007_review_code.mov` | 6:29 | 100s | **[TERM + BROWSER + MUSE + IDE]** | "Cài thêm shadcn skill… npm i… Ledgerline ERP chạy… prompt Phase 3+4" | Terminal: cài skill shadcn (13 files), `npm i`. Browser: localhost:5173/settings — Ledgerline ERP, theme switcher, DevTools. Muse chat: audit report (build sạch, 36 files). Host type prompt Phase 3+4. muse2api dashboard: Healthy. VS Code: review `settings-page.tsx`. |
| 8 | `008_create_api_key.mov` | 11:49 | 100s | **[BROWSER + IDE]** | "Tạo API key… config Zoo Code… verify requests" | muse2api Cookie Import extension → re-import với VS Code Key. Zoo Code settings: OpenAI Compatible, `localhost:18610/v1`, gpt-4o (map → muse-chat). README.md API examples (curl, Python). Dashboard: streaming requests VS Code Key muse-chat 200 OK ~330ms. Add muse2api folder to workspace. Test curl /v1/images/generations. |
| 9 | `009_prompt_update_md.mov` | 14:52 | 120s | **[TERM + IDE + BROWSER]** | "Lỗi mock driver… fix browser… Zoo Code tạo CLAUDE.md" | Terminal (Claude Code CLI): debug — `MUSE2API_DRIVER=mock` không hỗ trợ tool calling → fix `.env` → `MUSE2API_DRIVER=browser`. Zoo Code: "scan code and add CLAUDE.md" → API Request → tua nhanh. Dashboard: gpt-4o streaming 200, một 504 timeout. VS Code: preview CLAUDE.md — Phase 1+2 scope, negative constraints. Zoo Code tiếp: "Continue implementing the ERP Master…" |
| 10 | `010_done_demo.mov` | 1:58 | 90s | **[MUSE + BROWSER + IDE]** | "Phase 3+4 xong… Login RBAC… Dashboard KPI… code review" | Muse Spark plan: Phase 3 mock auth (4 accounts @ledgerline.vn, demo123), RBAC 11 permissions. Browser demo: Login page (dark green branding, 4 demo accounts 1-click) → Dashboard (KPI cards, Revenue đ63.2M, Orders donut 4,233, Cash flow, Stock alerts). VS Code: CLAUDE.md Phase 1-4, `route-guards.test.tsx`, review `login-page.tsx` code. |
| 11 | — | — | 20s | **[IDE + B-ROLL]** | "Vibe coding không phải ngừng suy nghĩ… Mình là Richard." | Dashboard chạy trên monitor. IDE bên cạnh. Fade. |

**Tổng edited: ~775s ≈ 12:55** (có thể kéo tới ~14:00 nếu giữ thêm demo footage).

**Lưu ý quay/edit:**
- One Dark Pro, JetBrains Mono 18px, ẩn minimap khi review diff.
- Processing tua 6-10x; narration voice-over trên fast-forward.
- Che email cá nhân, Admin Key (m2a-...) khi edit.
- Video 001: crop rõ bảng tech stack và 3 nút Copy prompt.
- Video 002: zoom cận terminal khi skill install thành công + website aitmpl.com.
- Video 003: highlight Muse status badges (Listing files → Building foundation) + Settings quota.
- Video 004 (Graphic): Record HTML `scene-004-spark-vs-code.html` bằng `node record.mjs` hoặc screen-record browser. Animation 12s, chờ hết animation rồi dừng. Chèn vào timeline lúc narrate "Cái mình đang dùng là Muse Spark".
- Video 006: focus popup extension + dashboard Healthy moment.
- Video 007: browser demo Ledgerline ERP là payoff moment — giữ đủ lâu cho viewer thấy UI.
- Video 009: lỗi mock driver là twist quan trọng — giữ error message rõ, narrate giải thích. Sau fix sang browser driver, dashboard chuyển model sang gpt-4o.
- Video 010: demo cuối là climax — dừng từng page, zoom KPI charts, login RBAC flow.

---

## PART 3 — THUMBNAIL IMAGE PROMPTS

1. A cinematic photograph of a Vietnamese developer browsing multiple GitHub repository tabs on a glowing monitor with a checklist of AI coding skills visible, dark moody lighting, neon green and cyan syntax highlighting on a second screen, monitor glow illuminating the face, shallow depth of field, bokeh city lights through window, 8k, 16:9, photorealistic, like a high-end developer documentary. Not a screenshot, not a tutorial, not cartoon.
2. A cinematic photograph of an AI coding agent reading a glowing skill instruction manual that says do not generate generic UI while a developer reviews a distinctive dashboard on another screen, dramatic neon lighting in green and cyan, reflection of code on eyeglasses, shallow depth of field, rain and city bokeh, film grain, anamorphic lens flare, 8k, 16:9, photorealistic, like a tech commercial. Not a screenshot, not a tutorial, not cartoon.
3. A cinematic photograph of a dark developer desk with a terminal showing a green score badge next to a stylish React dashboard on a monitor, dramatic neon green and purple lighting, code reflections on the desk surface, shallow depth of field, bokeh city lights, 8k, 16:9, photorealistic, like a high-end developer documentary. Not a screenshot, not a tutorial, not cartoon.

---

## PART 4 — TITLES (10)

1. Thử code ERP dashboard bằng Muse Spark — kết quả bất ngờ | Lập trình là cuộc sống
2. Muse Spark cùi bắp nhưng code FREE — liệu có dùng được? | Lập trình là cuộc sống
3. AI viết UI giống AI vì thiếu một thứ | Lập trình là cuộc sống
4. Tôi để AI FREE viết cả ERP — và đây là kết quả | Lập trình là cuộc sống
5. SKILL là gì và tại sao coding agent cần nó? | Lập trình là cuộc sống
6. Meta-prompting: dùng ChatGPT soạn prompt cho Muse code | Lập trình là cuộc sống
7. Muse Spark + muse2api + VS Code = coding agent miễn phí | Lập trình là cuộc sống
8. Code ERP bằng AI free — chất lượng có tệ như bạn nghĩ? | Lập trình là cuộc sống
9. Vibe coding bằng Muse: từ prompt đến dashboard chạy được | Lập trình là cuộc sống
10. AI free cũng code được ERP — nếu bạn biết cách prompt | Lập trình là cuộc sống

**Khuyên dùng:** Title 2 hoặc 8.

---

## PART 5 — THUMBNAIL PACKAGE

### Option 1 — AI VIẾT UI / GIỐNG AI / VÌ THIẾU THỨ NÀY

**Image prompt:** A cinematic photograph, a developer silhouette on the right looking at two monitors comparing a generic AI-generated dashboard and a distinctive polished dashboard, dramatic neon green and cyan lighting, floating skill cards between the screens, dark rainy city bokeh, extreme contrast, empty dark space on the left, 8k, 16:9. Photorealistic, not cartoon or illustration.

**Text:** `AI VIẾT UI` trắng `#FFFFFF` / `GIỐNG AI` xanh `#00FF41` / `VÌ THIẾU` trắng `#FFFFFF` / `THỨ NÀY` xanh `#00FF41`.

### Option 2 — 932 SKILL / MIỄN PHÍ / TRÊN GITHUB

**Image prompt:** A cinematic photograph, hundreds of floating glowing skill cards arranged in a spiral pattern above a dark coding desk, dramatic neon green and purple rim lighting, code reflections, extreme contrast, empty dark text space on the left, 8k, 16:9. Photorealistic, not cartoon or illustration.

**Text:** `932 SKILL` xanh `#00FF41` / `MIỄN PHÍ` trắng / `TRÊN GITHUB` trắng.

### Option 3 — SKILL → PLAN → SCORE

**Image prompt:** A cinematic photograph, three giant luminous panels showing a skill markdown file, a code plan, and a glowing green score badge with number 90 above a dark coding desk, dramatic neon green and cyan lighting, code reflections, extreme contrast, key visual on the right leaving empty space on the left, 8k, 16:9. Photorealistic, not cartoon or illustration.

**Text:** `SKILL` xanh `#00FF41` / `PLAN` trắng / `SCORE` trắng.

**Typography chung:** Canvas 1280×720. Anton cho hook, JetBrains Mono cho badge. Mỗi line cao 110–140px, spacing 0.85. Text bên trái khoảng một phần ba khung. Neon blur 10px, opacity 65%, black stroke 8px. Typeset trong Canva và lưu bản sạch.

---

## PART 6 — YOUTUBE SEO

### Description

```text
Trước khi prompt AI code UI, mình làm 2 việc: tìm SKILL trên aitmpl.com và dùng ChatGPT soạn Master Prompt chi tiết. Kết quả: Ledgerline ERP — Operations Console có login RBAC, dashboard KPI, 4 phase hoàn chỉnh.

⚡ TOOLS TRONG VIDEO:
• Muse desktop app — ghi file trực tiếp vào thư mục trên Mac qua Computer Use
• muse2api — async gateway biến muse.ai thành OpenAI-compatible API
  👉 https://github.com/www222fff/muse2api
• Zoo Code Extension — coding agent trong VS Code, kết nối Muse model qua muse2api
• Claude Code Templates CLI — cài SKILL bằng 1 lệnh npx
  👉 https://aitmpl.com/skills/

🔗 SKILL ĐÃ DÙNG TRONG VIDEO:
• creative-design/frontend-design (Anthropic) — Anti-AI-slop, 5 dấu hiệu UI generic
• creative-design/ui-ux-pro-max — 50 styles, 21 palettes, pre-delivery checklist (27 files)
• web-development/shadcn — Official shadcn compose patterns (13 files)

📐 CÀI SKILL BẰNG CLI:
npx claude-code-templates@latest --skill creative-design/frontend-design
npx claude-code-templates@latest --skill creative-design/ui-ux-pro-max
npx claude-code-templates@latest --skill web-development/shadcn

🔧 SETUP MUSE2API:
1. Clone repo: git clone https://github.com/www222fff/muse2api
2. Cài Chrome extension (Developer Mode → Load unpacked)
3. Import cookie từ muse.ai vào gateway
4. Config Zoo Code: Base URL http://localhost:18610/v1, model gpt-4o
5. Đổi MUSE2API_DRIVER=browser trong .env (mock không hỗ trợ tool calling)

⏩ 0:00 — ChatGPT soạn Master Prompt ERP (meta-prompting)
⏩ 1:30 — Cài SKILL bằng Claude Code Templates CLI
⏩ 2:50 — Prompt Muse desktop app: Phase 1+2
⏩ 4:00 — Muse Spark vs Muse Code — sự khác biệt
⏩ 4:15 — Giới thiệu muse2api (GitHub)
⏩ 4:45 — Config muse2api: Chrome extension, cookie import
⏩ 5:45 — Review code Phase 1+2: Ledgerline ERP chạy trên browser
⏩ 7:25 — Tạo API key, config Zoo Code extension
⏩ 9:05 — Fix mock driver → browser, Zoo Code tạo CLAUDE.md
⏩ 11:05 — Demo thành phẩm: Login RBAC, Dashboard KPI, code review
⏩ 12:45 — Kết luận: SKILL + ChatGPT + Muse + muse2api

#MuseAI #VibeCoding #React #CodingAgent #SKILL #aitmpl #ChatGPT #MetaPrompting #Anthropic #shadcn #ZooCode #muse2api #ERPDashboard #LedgerlineERP #RBAC

📲 Tải Muse App: https://ai.meta.com/muse/download/

━━━━━━━━━━━━━━━━━━━━━━
🎁 NHẬN 1 TỶ TOKEN MUSE MIỄN PHÍ
━━━━━━━━━━━━━━━━━━━━━━
Check out Muse, your personal AI agent. Redeem my code in Settings within 48 hours of joining and we'll both get 1 billion Muse tokens.
👉 Code: 16NESL
👉 Đăng ký tại: https://muse.ai/join
⚠️ Bạn cần nhập mã trong vòng 48 giờ sau khi tạo tài khoản Muse!
🎥 Hướng dẫn đăng ký Muse: https://www.youtube.com/watch?v=hQzSDxDhX6s
🎥 Hướng dẫn đăng ký Muse (cách 2): https://www.youtube.com/watch?v=5B7GUlVM32g
```

### Tags

`Muse AI, Muse desktop app, muse2api, Zoo Code, Zoo Code Extension, ChatGPT, meta-prompting, SKILL, vibe coding, AI coding agent, ERP dashboard, Ledgerline ERP, React TypeScript, shadcn, Vite, RBAC, CLAUDE.md, aitmpl, Claude Code Templates, ui-ux-pro-max, frontend-design, Anthropic, AI slop, context cho AI, lập trình bằng AI, lập trình là cuộc sống`

### Pinned Comment

```text
📐 3 SKILL dùng trong video (cài bằng 1 lệnh):
• creative-design/frontend-design (Anthropic) — anti-AI-slop, 5 dấu hiệu UI generic
• creative-design/ui-ux-pro-max — 50 styles, 21 palettes, 27 files
• web-development/shadcn — official shadcn compose patterns

⚡ Tools:
• Muse desktop app — ghi file trực tiếp vào Mac
• muse2api — biến muse.ai thành OpenAI API
  👉 https://github.com/www222fff/muse2api
• Zoo Code Extension — coding agent trong VS Code
• Claude Code Templates — 932 SKILL miễn phí
  👉 https://aitmpl.com/skills/

💡 Workflow: ChatGPT soạn Master Prompt → cài SKILL → Muse build Phase 1+2 → muse2api + Zoo Code build Phase 3+4 → CLAUDE.md context → Ledgerline ERP hoàn chỉnh

⚠️ Lưu ý: muse2api driver phải đặt "browser" (không phải "mock") để hỗ trợ tool calling

Bạn đang dùng SKILL nào? 👇

🎥 Chưa có Muse? Đăng ký: https://www.youtube.com/watch?v=hQzSDxDhX6s
```
