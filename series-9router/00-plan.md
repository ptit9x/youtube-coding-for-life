# Series: 9Router — AI Gateway Cho Dev Thông Minh

## Tổng quan series

**Chủ đề:** 9Router — open-source local AI routing gateway giúp dev quản lý
nhiều AI coding tool (Claude Code, Cursor, Cline, Copilot...) qua 1 endpoint
duy nhất, tự động fallback khi hết quota, tiết kiệm token 20–40%.

**Đối tượng:** Junior/Fresher dev đang dùng hoặc muốn dùng AI coding tools
nhưng gặp vấn đề: tốn tiền subscription, bị rate limit, quản lý nhiều API key
phức tạp.

**Topic lane:** "Học lập trình bằng LLM" — series hướng dẫn tool cho dev,
storytelling-driven, không phải tutorial khô khan.

**Số tập:** 2 tập đã phát hành (có thể mở rộng thêm nếu cộng đồng quan tâm)

**Kênh:** [@laptrinhlacuocsong](https://youtube.com/@laptrinhlacuocsong) · **Playlist YouTube:** [AI Miễn Phí](https://www.youtube.com/playlist?list=PLKniGwl6vJ6I)

**Phiên bản 9Router:** v0.5.40–v0.5.123 (footage ban đầu v0.5.40–v0.5.55; bản quay cuối EP02 dùng v0.5.123)

---

## Trạng thái phát hành

| Tập | Trạng thái | Ngày đăng | Tiêu đề đã đăng | Thời lượng | YouTube |
|---|---|---|---|---|---|
| EP01 | ✅ Đã đăng | 2026-12-05 | 9Router: Gom ChatGPT, Claude, GLM Về 1 Endpoint Duy Nhất — Dùng Model Free Thoải Mái | 6:58 (418s) | https://www.youtube.com/watch?v=yPxLX17fzfA |
| EP02 | ✅ Đã đăng | 2026-12-07 | Học Claude Code MIỄN PHÍ trước khi trả tiền cho Claude — qua 9Router \| Lập trình là cuộc sống | 3:06 (186s) | https://www.youtube.com/watch?v=sUSs3G-M-Xs |

---

## Footage đã quay

| File | Thời lượng | EP | Nội dung |
|------|-----------|-----|---------|
| `001-install.mov` | 3:29 | EP01 | GitHub repo, npm install, providers, combo |
| `002-9router_cach_dung_co_ban.mov` | 6:54 | EP01 | Endpoint, API Key, Combo chi tiết, Usage, Settings |
| `002-9router_multi_task.mov` | 0:12 | EP01+02 | Heavy usage: 255 requests, $18.76 |
| `003_connect_claude01.mov` | 1:51 | EP02 | 9Router CLI Tools → Claude Cowork config |
| `003_use_with_claude_app.mov` | 6:52 | EP02 | Cowork: code review, plan |
| `003_use_with_claude_app002.mov` | 9:03 | EP02 | Cowork: fix bugs, commit, push |
| `003_use_with_claude_code.mov` | 9:48 | EP02 | Claude Code CLI: /init, CLAUDE.md, coding |
| `003_use_with_claude_code_install_plugin.mov` | 1:19 | EP02 | 9Router CLI interface + plugin install |
| `chatgpt_free_new_email.mov` | 0:33 | Bonus | ChatGPT Plus free trial trick |

---

## Danh sách tập

### EP01 — Cài đặt 9Router trên Mac và cách dùng cơ bản
- **Trạng thái:** ✅ Đã đăng YouTube — 2026-12-05 (`6:58`)
- **YouTube:** https://www.youtube.com/watch?v=yPxLX17fzfA
- **Folder:** `ep01-cai-dat-va-su-dung/` (`script-published.md` = bản đã đăng; `script.md` = bản nháp ban đầu)
- **Nội dung bản đã đăng:**
  - Nỗi đau lỗi 429 hết quota khi đổi qua lại giữa ChatGPT, Claude, GLM
  - Cài `npm install -g 9router`, khởi động cổng `20128`, lưu ý bảo mật `--host 127.0.0.1` và đổi mật khẩu dashboard mặc định
  - Kết nối OpenRouter (API key có đặt hạn mức chi tiêu) & kết nối ChatGPT subscription qua OAuth (không tốn phí API riêng)
  - Tạo Combo `free-router` (Muse Spark 1.2/1.3 OpenCode Free, DeepSeek V4.1 Flash, GLM 4.7 Flash Ollama Cloud) với 4 chiến lược (Fallback, Round Robin, Smart Router, Fusion)
  - Theo dõi hạn mức (quota GLM Coding) & Token Saver (RTK giảm 60–90% input token, Headroom, Caveman Lite/Full/Ultra)
  - Demo chạy thật trong VS Code với extension Zoo Code (OpenAI Compatible → `localhost:20128/v1`, combo `gemini-free-rounbin`), review `router.tsx`, tự sửa `route-guards`, 22/22 test pass, chi phí 0 đồng
  - Lưu ý trung thực về hạn mức free và điều khoản nhà cung cấp
- **Variant:** Học bằng LLM

### EP02 — 9Router + Claude Code & Claude Cowork
- **Trạng thái:** ✅ Đã đăng YouTube — 2026-12-07 (`3:06`)
- **YouTube:** https://www.youtube.com/watch?v=sUSs3G-M-Xs
- **Folder:** `ep02-claude-code-cowork/` (`script-v2.md` = bản đã đăng; `script.md` = bản nháp cũ)
- **Định vị bản đã đăng:** Học Claude Code & Claude Cowork cho thạo workflow bằng model miễn phí qua 9Router trước khi trả tiền dùng Claude thật.
- **Nội dung bản đã đăng:**
  - Trỏ Claude Code và Claude Cowork về `localhost:20128` (9Router v0.5.123)
  - Demo 1 — Claude Code trong Terminal: map model trong 9Router, chọn GLM 5.3, mở project `vibe-coding-dashboard-with-muse`, nạp skill review, build/test và lập plan sửa
  - Demo 2 — Claude Cowork (Claude Desktop): tạo combo `claude-free-llm`, xác nhận góc dưới hiện `richard · Gateway`, session `Work review and fix plan` ra plan 5 bước → duyệt trước khi sửa
  - Kết quả: sửa 3 file + cập nhật tasks, commit `550969b` lên `main` (4 files `+32/−8`), build sạch, 22/22 tests đạt, lint 0 lỗi, chi phí 0 đồng
  - Kết luận: học & thử sai bằng free qua 9Router; vào việc thật cần chất lượng cao nhất thì dùng Claude trả phí
- **Variant:** Học bằng LLM

---

## Branding & Visual

- **IDE theme:** Monokai / Dracula / One Dark Pro
- **Font:** JetBrains Mono ≥18px
- **Terminal:** iTerm2, dark background, clean prompt
- **Dashboard:** 9Router dashboard tại localhost:20128 (tiếng Việt, light theme — footage đã quay light)
- **Color accent:** Neon green #00FF41, cyan #00D4FF, purple #BD93F9
