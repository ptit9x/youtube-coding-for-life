# EP04 — Vibe Coding Với Muse: SKILL Trước, Prompt Sau

---

## PART 1 — SCRIPT

Bạn mở ChatGPT, gõ "tôi muốn làm một ERP dashboard" — và AI trả lại cả kiến trúc lẫn tech stack. Nhưng paste đống đó vào coding agent rồi bấm enter thì chuyện gì xảy ra? Code chạy được, UI trông đúng mẫu SaaS card grid mà mọi tutorial trên YouTube đều có. Không sai. Nhưng cũng không có gì đặc biệt.

Vấn đề không phải AI viết code dở. Vấn đề là AI không biết bạn muốn gì — ngoài mấy dòng prompt.

Hôm nay mình build Ledgerline ERP — một operations console cho công ty phân phối tầm trung. Từ đầu đến cuối, bốn phase. Nhưng trước khi gõ một dòng prompt nào cho coding agent, mình chuẩn bị hai thứ: SKILL và Master Prompt.

### 🎬 PROMPT 0 — Dùng ChatGPT soạn Master Prompt ERP (ChatGPT)

> **Mục đích:** Tạo blueprint chi tiết cho toàn bộ ERP, chia bước triển khai.
> **Conversation:** Mới trong ChatGPT web. Tên conversation sẽ thành "Prompt xây dựng ERP".
> **Prompt:**
> ```text
> Tôi muốn làm một hệ thống ERP hoàn chỉnh cho doanh nghiệp vừa, sử dụng React 19 + Vite + TypeScript, shadcn/ui, Zustand, TanStack Query, TanStack Table, React Router, Recharts, Lucide React. Có login RBAC, dashboard KPI, các module HR, CRM, Sales, Inventory, Purchasing, Finance, Projects, Reports, Administration. Hãy cho tôi tech stack đầy đủ, kiến trúc Modular Architecture, và Master Prompt bằng tiếng Anh để paste vào AI coding agent.
> ```
> **Tiếp theo, host gõ thêm:**
> ```text
> Prompt khá đầy đủ, cho tôi 1 prompt rút ngắn lại là chỉ làm UI trước, backend sẽ làm sau, tuy nhiên vẫn đủ chất lượng. Chia thành các bước triển khai.
> ```
> **Kết quả mong đợi:** ChatGPT trả về tech stack bảng rõ ràng (shadcn/ui, Zustand, TanStack, Recharts...), mười module ERP, Master Prompt bằng English, và chia ba bước: Foundation & Layout → Authentication & Dashboard → Complete Business Module — mỗi bước có nút "Copy prompt".

ChatGPT trả về prompt dài, có cấu trúc. Mười module. Tech stack cụ thể đến từng library. Và quan trọng nhất — chia ra ba bước, mỗi bước có nút copy riêng. Thay vì bắt AI làm hết một lần rồi nhận ra source code chỉ có giao diện mà chưa có nghiệp vụ.

Đây gọi là meta-prompting. Dùng một AI soạn yêu cầu chi tiết, AI khác thực hiện.

Bước hai: cài SKILL. SKILL là file markdown chứa quy tắc, pattern, giới hạn — AI đọc trước khi viết code. Thay vì AI tự quyết kiến trúc, SKILL nói cho nó biết: dùng component nào, không dùng gì.

### 🎬 PROMPT 1 — Cài SKILL bằng Claude Code Templates CLI (Terminal)

> **Mục đích:** Cài hai bộ SKILL UI/UX vào thư mục `.claude/skills/` của project.
> **Conversation:** Terminal iTerm2, thư mục `vibe-coding-dashboard-with-muse` (Git repo trống).
> **Lệnh chạy:**
> ```bash
> npx claude-code-templates@latest --skill creative-design/frontend-design
> npx claude-code-templates@latest --skill creative-design/ui-ux-pro-max
> ```
> **Kết quả mong đợi:** `.claude/skills/frontend-design/` (2 files) và `.claude/skills/ui-ux-pro-max/` (27 files) — cài từ aitmpl.com (Claude Code Templates v1.33.1).

`frontend-design` là SKILL từ Anthropic — dạy AI tránh năm dấu hiệu "AI slop": cream background với serif, dark mode với acid green, SaaS card grid, ALL-CAPS eyebrow label, mũi tên kèm link.

`ui-ux-pro-max` chứa năm mươi style, hai mươi mốt palette, pre-delivery checklist bắt AI tự kiểm hover state và contrast trước khi giao code. Hai mươi bảy file.

Trên aitmpl.com có chín trăm ba mươi hai SKILL miễn phí. Tìm "tailw" ra Tailwind Patterns, Senior Frontend — đủ cả. Link trong phần mô tả video.

Giờ mình có hai thứ: Master Prompt từ ChatGPT và SKILL rules trong project. Ghép lại rồi đưa cho Muse.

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

Trong lúc Muse xử lý, mình giải thích. Muse có thể ghi file trực tiếp vào thư mục trên máy bạn qua Computer Use. Nhưng Muse không chạy terminal — nghĩa là `npm install` hay `npm run build` bạn phải tự chạy.

Và đây là điểm quan trọng. Cái mình đang dùng là Muse Spark — phiên bản desktop, có giao diện đồ họa, chat trực tiếp. Nó ghi file qua Computer Use nhưng không đọc được file có sẵn, không chạy terminal, không có git diff. Muse Code thì ngược lại — CLI thuần chạy trong terminal, đọc sửa file trực tiếp, chạy npm, chạy test, có git. Nhưng không có GUI, không preview UI. Hai sản phẩm khác nhau, bổ sung cho nhau. Video này dùng Spark cho Phase 1 và 2, rồi kết hợp muse2api để có terminal trong VS Code.

Mình mở Settings xem quota. Free plan đã dùng chín mươi ba phần trăm, hai mươi bảy tỷ additional token còn lại, reset ngày mười chín tháng mười một. Token không phải vô hạn.

Muse xong Phase 1 và 2. Mình chạy `npm install`, `npm run dev`. Browser mở `localhost:5173`. Ledgerline ERP hiện ra — sidebar, header, theme switcher Light Dark System, Settings page. DevTools sạch. Muse báo: build sạch, audit ba trăm bảy mươi lăm pixel và một ngàn hai trăm tám mươi pixel không lỗi, ba mươi sáu file đã vào.

Nhưng giờ mình muốn thêm Phase 3 và 4 — authentication, RBAC, executive dashboard. Và muốn dùng coding agent trong VS Code để có terminal, có git diff, có file system.

Đây là lúc cần `muse2api`.

### 🎬 PROMPT 3 — Setup muse2api (Browser + Terminal)

> **Mục đích:** Cài và cấu hình muse2api để VS Code dùng được Muse model qua chuẩn OpenAI API.
> **Các bước:**
> 1. Mở GitHub `www222fff/muse2api` — async gateway biến muse.ai thành OpenAI-compatible API. FastAPI, Python, pluggable drivers.
> 2. Cài Chrome extension `muse2api-extension` bằng Developer Mode → Load unpacked.
> 3. Mở extension popup trên muse.ai → nhập Gateway URL `http://127.0.0.1:18610`, Admin Key, account label `muse-main`.
> 4. Dashboard chuyển Healthy — một trên một accounts ready.
> 5. Request log xác nhận: GET `/v1/models` 200, POST `/v1/chat/completions` gpt-4o 200.

`muse2api` nhận request theo chuẩn OpenAI, chuyển sang Muse backend. Bất kỳ tool nào hỗ trợ OpenAI API — Zoo Code, LobeChat, Cherry Studio — đều kết nối được.

Tiếp, cài thêm SKILL shadcn trong terminal, rồi cấu hình Zoo Code extension trong VS Code.

### 🎬 PROMPT 4 — Config Zoo Code + tạo API key (VS Code)

> **Mục đích:** Kết nối Zoo Code extension với muse2api, tạo API key riêng cho VS Code.
> **Config Zoo Code:** Provider OpenAI Compatible, Base URL `http://localhost:18610/v1`, API Key từ muse2api dashboard, Model `gpt-4o` (muse2api map sang `muse-chat`), context window một trăm hai mươi tám ngàn token.
> **Cài thêm skill:**
> ```bash
> npx claude-code-templates@latest --skill web-development/shadcn
> ```
> **Kết quả mong đợi:** Zoo Code gửi request qua muse2api, dashboard log hiện streaming muse-chat 200 OK, latency ba trăm ba mươi mili-giây.

Dashboard muse2api hiện request từ VS Code Key — streaming muse-chat qua tài khoản muse-main, tất cả 200 OK. Kết nối hoạt động.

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

Mở VS Code. File `CLAUDE.md` cập nhật tới Phase 4. Có file test `route-guards.test.tsx`. Code `login-page.tsx` — TypeScript chuẩn, state management rõ, JSDoc comment giải thích scope từng phase.

Không SKILL, AI sinh ra SaaS card grid giống mọi dashboard trên internet. Có SKILL, Ledgerline ERP có cá tính. Thêm Master Prompt từ ChatGPT chia bước, AI không làm ẩu. Thêm `CLAUDE.md`, AI biết boundary.

Vibe coding không phải ngừng suy nghĩ. Nó chỉ chuyển phần gõ cho AI. Nhưng AI gõ đúng hướng hay không, phụ thuộc vào context bạn cho nó trước khi bấm enter.

Chín trăm ba mươi hai SKILL trên aitmpl.com. Link trong mô tả. Năm phút tìm SKILL tiết kiệm ba mươi phút sửa code AI viết sai pattern.

Comment SKILL nào bạn đang dùng.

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

1. Tìm SKILL trước, prompt sau — vibe coding không còn hên xui | Lập trình là cuộc sống
2. Tôi để AI viết app — nhưng cho nó đọc SKILL trước | Lập trình là cuộc sống
3. AI viết UI giống AI vì thiếu một thứ | Lập trình là cuộc sống
4. Một bước mà 90% video vibe coding bỏ qua | Lập trình là cuộc sống
5. SKILL là gì và tại sao coding agent cần nó? | Lập trình là cuộc sống
6. Anthropic dạy AI cách KHÔNG sinh UI generic | Lập trình là cuộc sống
7. 932 SKILL miễn phí thay đổi cách AI viết code cho tôi | Lập trình là cuộc sống
8. Vercel, Anthropic và shadcn đều viết SKILL cho AI — bạn đã dùng chưa? | Lập trình là cuộc sống
9. Context quyết định chất lượng code AI viết | Lập trình là cuộc sống
10. Năm phút trên GitHub tiết kiệm ba mươi phút sửa code AI | Lập trình là cuộc sống

**Khuyên dùng:** Title 3 hoặc 7.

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
⏩ 4:00 — Giới thiệu muse2api (GitHub)
⏩ 4:30 — Config muse2api: Chrome extension, cookie import
⏩ 5:30 — Review code Phase 1+2: Ledgerline ERP chạy trên browser
⏩ 7:10 — Tạo API key, config Zoo Code extension
⏩ 8:50 — Fix mock driver → browser, Zoo Code tạo CLAUDE.md
⏩ 10:50 — Demo thành phẩm: Login RBAC, Dashboard KPI, code review
⏩ 12:30 — Kết luận: SKILL + ChatGPT + Muse + muse2api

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
