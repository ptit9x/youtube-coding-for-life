# EP02 — Học Claude Code & Claude App qua 9Router trước khi dùng Claude thật (script v2)

> **Trạng thái:** ✅ Đã đăng YouTube — 2026-12-07
> **YouTube:** https://www.youtube.com/watch?v=sUSs3G-M-Xs
> **Tiêu đề đã đăng:** Học Claude Code MIỄN PHÍ trước khi trả tiền cho Claude — qua 9Router | Lập trình là cuộc sống
> **Playlist:** [AI Miễn Phí](https://www.youtube.com/playlist?list=PLKniGwl6vJ6I)
> **Thời lượng:** 3:06 (186s)
> **Tags:** `#ClaudeCode #9Router #LapTrinh`
> **Thumbnail bản đăng:** [thumbnail-published.jpg](file:///Users/richard/freelancer_videos/youtube-coding-for-life/series-9router/ep02-claude-code-cowork/thumbnails/thumbnail-published.jpg)
>
> v2 viết 2026-12-04, khớp footage mới trong `videos/` (quay 2026-12-04).
> Bản này KHÔNG ghi đè script.md cũ — giữ bản cũ để đối chiếu.
>
> **Định vị (Henry chốt 2026-12-04):** Học Claude cho thạo TRƯỚC khi dùng Claude thật.
> Luyện workflow bằng model free qua 9Router để không đốt quota trả phí vào giai đoạn mò mẫm —
> vì Claude thật đáng tiền, nên khi trả tiền phải dùng cho hiệu quả. Free qua 9Router là sân tập, không phải đồ thay thế Claude trả phí cho việc nghiêm túc.
>
> **Thứ tự demo (Henry chốt 2026-12-04):** Lần lượt, KHÔNG song song.
> Terminal (Claude Code) trước → câu chuyển nguyên văn: "Nếu bạn cảm thấy Terminal khó dùng thì có thể dùng Claude Cowork" (Henry đổi App → Cowork 2026-12-05 cho đồng nhất thuật ngữ) → Claude App sau.
>
> **Quy tắc đọc khi thu voice Hải Đăng (text thu tiếng viết theo cột "đọc", phụ đề/chữ trên hình giữ nguyên văn):**
> - `9Router` → đọc "Nine Router"
> - `localhost` → đọc "lô cồ host"
> - `20128` → đọc "hai không một hai tám"
>
> **Số liệu được phép nói (đã kiểm chứng từ footage):** 9Router v0.5.123 · cổng localhost:20128 ·
> model combo `claude-free-llm` · Claude App hiện "richard · Gateway" · project demo `vibe-coding-dashboard-with-muse` ·
> kết quả chốt: commit 550969b, 4 files +32/−8, build sạch, 22/22 tests pass, lint 0 errors / 5 warnings.
> **CẤM dùng lại số của script cũ** (255 requests, $18.76, model "claude-free-models", project vibe-tube-atlas, /init CLAUDE.md, glm-5.1, plugin context7) — không còn footage nào chứng minh.

---

## PART 1 — SCRIPT NÓI

### S1 · Hook

Học Claude Code bằng model miễn phí qua 9Router — thạo rồi hãy trả tiền dùng Claude thật.

> Hook rút còn 1 câu ~5 giây theo chốt của Henry 2026-12-04 (bản cũ 24 giây bị chê quá dài). Mọi giải thích để S2 lo; ý "Claude đáng tiền" để dành cho S7.

### S2 · Ý tưởng trong 30 giây

Nine Router là một gateway chạy ngay trên máy bạn, ở địa chỉ lô cồ host hai không một hai tám. Ở tập trước mình đã nối sẵn các tài khoản miễn phí vào đó. Hôm nay mình chỉ làm một việc: trỏ Claude Code và Claude Cowork về gateway này, thay vì trỏ thẳng về Claude trả phí.

Cách làm việc của Claude không đổi chút nào — vẫn đọc code, lập plan, sửa file, chạy kiểm tra như thường. Chỉ khác một chỗ: người trả lời phía sau không còn là Claude trả phí, mà là các model miễn phí mình đã nối vào Nine Router, nên bạn thử sai bao nhiêu lần cũng không tốn tiền. Học xong, muốn chuyển về Claude thật, bạn chỉ đổi lại địa chỉ kết nối.

### S3 · Demo 1 — Claude Code trong Terminal

Mở terminal, Nine Router đang chạy. Nhưng trước hết nhìn vào trang cấu hình Claude Code trong Nine Router: ở đây các model của Claude được map tương ứng với những model đã kết nối vào Nine Router. Cấu hình xong thì bấm Áp dụng. Claude Code gọi model nào, Nine Router trả đúng model đã map đó. Vào terminal, mình chọn model GLM 5.3, mở Claude Code ngay trong project vibe-coding-dashboard-with-muse và giao đúng một việc thật: review source code và lập plan sửa.

> Đính chính MỚI NHẤT của Henry 2026-12-05 (thay cho đính chính mapping-only trước đó): trang cấu hình Claude Code THÍCH DÙNG COMBO VẪN ĐƯỢC — không được nói "không dùng combo", và bỏ đoạn liệt kê map từng model khỏi lời thoại.

Claude Code bắt đầu làm việc ngay trong terminal: nó nạp skill review của project, tự đọc các file liên quan, chạy build và test của project, rồi trả về một bản review kèm plan sửa. Bạn không phải làm gì thêm — mọi request vẫn đi qua Nine Router như đã cấu hình.

> Rút gọn theo chốt của Henry 2026-12-05: video này là demo cách Claude làm việc VỚI Nine Router, không sa đà vào nội dung review code — bỏ toàn bộ phần liệt kê findings (Settings/navigation.ts, index.lock, lint .claude) khỏi lời thoại.

### S4 · Câu chuyển (nguyên văn Henry chốt)

Nếu bạn cảm thấy Terminal khó dùng thì có thể dùng Claude Cowork.

### S5 · Demo 2 — Claude Cowork (trong app Claude Desktop)

Làm rõ trước: Claude Code là công cụ chạy trong terminal, còn Claude Cowork là chế độ làm việc agent ngay trong app Claude Desktop — cùng một Claude, hai cách dùng. Để nối Cowork: trong dashboard Nine Router, vào tab Công cụ, chọn Claude Cowork, tạo combo claude-free-llm rồi bấm Áp dụng, sau đó mở lại app. Mở Cowork lên, góc dưới bên trái hiện "richard · Gateway" — nghĩa là app đang chạy qua Nine Router, và model đang dùng là combo claude-free-llm.

Trong app, session "Work review and fix plan" chạy qua bốn bước. Nó cũng đọc code, đối chiếu với tài liệu của project, rồi viết ra một plan sửa gồm năm bước rõ ràng.

Đến đây app hỏi bạn muốn làm tiếp thế nào — áp dụng tất cả và commit, chỉ sửa mà chưa commit, hay chỉ giữ plan. Mình chọn áp dụng tất cả. Đây là thói quen đáng luyện nhất khi học Claude: luôn đọc plan trước, đồng ý rồi mới cho nó đụng vào code.

### S6 · Kết quả

Và đây là kết quả cuối: app sửa xong ba file, cập nhật tasks, commit 550969b lên nhánh main — bốn file thay đổi, cộng ba mươi hai dòng, trừ tám dòng. Toàn bộ kiểm tra chạy lại trên đúng bản đã commit: build sạch, hai mươi hai trên hai mươi hai tests đạt, lint không lỗi. Working tree sạch, không còn file lock sót lại.

Toàn bộ quá trình này chạy bằng model miễn phí qua Nine Router — tiền tốn: không đồng.

### S7 · Kết — khi nào học free, khi nào dùng Claude thật

Tóm lại cách dùng đúng: giai đoạn học và làm quen — học cách ra prompt, cách đọc plan, cách kiểm soát nó sửa file — cứ chạy qua Nine Router với model miễn phí, sai thì làm lại, không xót tiền. Còn khi vào việc thật, cần chất lượng cao nhất, cần nó đúng ngay từ lần đầu — hãy dùng Claude trả phí. Lúc đó bạn đã thạo workflow rồi, nên mỗi đồng trả cho Claude đều đi vào việc khó, không đi vào việc học.

Ở tập trước mình đã cài Nine Router và nối các tài khoản — bạn chưa xem thì xem lại tập đó trước. Hẹn gặp lại.

---

## PART 2 — SHOT LIST (khớp footage thật)

| # | Cảnh | Footage | Thời lượng gốc | Ghi chú cắt |
|---|------|---------|----------------|-------------|
| 1 | S1 Hook | B-roll terminal/app (lấy từ 001/003, làm mờ nền + chữ hook) | — | Không dùng số liệu cũ |
| 2 | S2 Ý tưởng | `001_use_with_claude_code_02.mov` đoạn đầu (màn 9Router Choose Interface v0.5.123, localhost:20128) | clip 199s | Chỉ lấy vài giây đoạn menu gateway |
| 3 | S3 Terminal demo | `001_use_with_claude_code_01.mov` + `001_use_with_claude_code_02.mov` | 01 chưa đo được (file >50MB), 02 = 199s | Tua nhanh các đoạn "thinking" dài (có đoạn ~3m54s); giữ lúc nạp skill code-reviewer + 3 phát hiện |
| 4 | S4 Câu chuyển | Chữ trên nền template xanh lá kênh | 3–4s | Nguyên văn câu Henry chốt |
| 5 | S5 Claude App demo | `002_install_claude_app.mov` + `002_install_claude_app2.mov` (117s) + `002_install_claude_app3.mov` (20s) | app phần 1 chưa đo được (file >50MB) | Giữ chi tiết "richard · Gateway" + model claude-free-llm + hộp chọn cách áp dụng plan; tên clip có chữ "install" nhưng hình là demo — đừng để narration nói "cài đặt app" ở đoạn này |
| 6 | S6 Kết quả | `003_install_claude_app4.mov` | 7,7s | Cảnh chốt: commit 550969b, 22/22 tests — giữ nguyên tốc độ |
| 7 | S7 Kết | Outro text-only chuẩn kênh (chỉ nút Subscribe, không tên kênh trong card) | — | Nhắc lại tập 1 + hẹn video sau |

**Thiếu footage (cần Henry quyết):** phần "trỏ Claude về 9Router" trong mục Công cụ của dashboard (connect Claude Code / Claude App) — nếu không nằm trong 2 clip chưa soi được (001_01, 002 phần 1) thì S2 chỉ nói miệng, không có hình thao tác. Không quay bổ sung thì cắt bớt lời ở S2 cho khớp hình.

**Kiểm tra trước khi dựng:** quét mọi frame tìm API key/email nhạy cảm; footage quay ở độ phân giải Retina 3024×1964, dựng về 1920×1080.

---

## PART 3 — TITLES (định vị học trước khi trả tiền)

1. Học Claude Code MIỄN PHÍ trước khi trả tiền cho Claude — qua 9Router | Lập trình là cuộc sống
2. Đừng đốt quota Claude vào buổi học đầu tiên — luyện workflow bằng model free trước
3. Claude đáng tiền — nên học cho thạo bằng 9Router rồi hãy dùng Claude thật
4. Từ review code đến commit bằng model free: buổi luyện Claude Code đầu tiên của tôi
5. Terminal khó dùng? Học Claude trong app desktop — cùng qua 9Router

## PART 4 — THUMBNAIL (hướng mới, thay package cũ trong script.md)

- Ý chính: "HỌC CLAUDE TRƯỚC" / badge "0 ĐỒNG LÚC HỌC" — bỏ hẳn hướng "255 requests / 0 đồng thay Claude" của bản cũ.
- Giữ template xanh lá chuẩn kênh (#0d1117 nền, #7ee787 accent), chữ lớn bên trái, hình terminal Claude Code thật bên phải.
- 2 options để Henry chọn trước khi dùng, dựng trên frame thật từ footage (không dùng ảnh prompt điện ảnh của bản cũ).

---

## PART 5 — CHAPTERS & METADATA YOUTUBE (ĐÃ ĐĂNG)

### Chapters

| Thời gian | Chương |
|---|---|
| 00:00 | Học Claude trước khi trả tiền |
| 00:04 | Kết nối Claude Code qua 9Router |
| 00:38 | Demo Claude Code trong Terminal |
| 01:18 | Nếu Terminal khó dùng — Claude Cowork |
| 01:24 | Demo Claude Cowork |
| 02:15 | Kết quả — commit và 22/22 tests |
| 02:40 | Khi nào học free, khi nào dùng Claude thật |

### Mô tả đã đăng YouTube

```text
Học Claude Code bằng model miễn phí qua 9Router — thạo workflow rồi hãy trả tiền dùng Claude thật.

Trong video này, mình nối cả Claude Code (trong terminal) và Claude Cowork (trong app Claude Desktop) vào 9Router, rồi giao một việc thật: review source code, lập plan, sửa và commit. Toàn bộ quá trình chạy bằng model miễn phí — tiền tốn: 0 đồng. Mục tiêu không phải thay thế Claude, mà là luyện cho thạo cách làm việc với Claude trước, để khi dùng Claude trả phí, mỗi đồng đều đi vào việc khó thay vì đi vào việc học.

Chưa cài 9Router? Xem tập trước: Cài đặt và sử dụng 9Router — https://youtu.be/yPxLX17fzfA

Nội dung:
0:00 Học Claude trước khi trả tiền
0:04 Kết nối Claude Code qua 9Router
0:38 Demo Claude Code trong Terminal
1:18 Nếu Terminal khó dùng — Claude Cowork
1:24 Demo Claude Cowork
2:15 Kết quả — commit và 22/22 tests
2:40 Khi nào học free, khi nào dùng Claude thật

#ClaudeCode #9Router #LapTrinh
```

---

## PART 6 — REFRESH CTR: THUMBNAIL, TITLE, DESCRIPTION & TAGS (v2 — 2026-12-14)

- **Thumbnail v2 (đã render 1280×720):** [thumbnail-v2.jpg](file:///Users/richard/freelancer_videos/youtube-coding-for-life/series-9router/ep02-claude-code-cowork/thumbnails/thumbnail-v2.jpg)
- **Ảnh nền sạch (không chữ):** [thumbnail-v2-base.jpg](file:///Users/richard/freelancer_videos/youtube-coding-for-life/series-9router/ep02-claude-code-cowork/thumbnails/thumbnail-v2-base.jpg)

### Titles (chọn #1 làm chính, #2–#3 để A/B test YouTube Studio)

1. **(Khuyên dùng — 63 ký tự):** `Dùng Claude Code & Claude Cowork MIỄN PHÍ 0đ với 9Router (Demo thật)`
2. **(A/B Test — 61 ký tự):** `Cách chạy Claude Code KHÔNG TỐN TIỀN qua 9Router — 22/22 test pass`
3. **(A/B Test — 64 ký tự):** `Đừng vội mua Claude Pro $20! Luyện Claude Code 0đ bằng 9Router trước`
4. `Nối Claude Code + Claude Desktop vào 9Router chạy model miễn phí`
5. `Claude Code miễn phí 0 đồng: Review, sửa code, commit thật qua 9Router`

### SEO Description (copy-paste thẳng vào YouTube Studio)

```text
Muốn dùng Claude Code và Claude Cowork nhưng ngại đốt $20–$200/tháng ngay lúc mới làm quen? Video này hướng dẫn nối cả Claude Code (Terminal) lẫn Claude Cowork (Claude Desktop) vào 9Router chạy bằng model miễn phí — demo thật từ review code, lập plan, sửa 3 file đến commit và pass 22/22 tests với chi phí 0 đồng.

✅ Trong video này bạn sẽ làm được:
• Trỏ Claude Code (CLI) về 9Router (localhost:20128) và map sang model miễn phí (GLM 5.3)
• Trỏ Claude Cowork (Claude Desktop app) vào 9Router với combo claude-free-llm — dành cho bạn ngại dùng Terminal
• Quy trình chuẩn: đọc plan 5 bước → duyệt → AI tự sửa code → chạy build, lint & 22/22 tests
• Khi nào nên luyện miễn phí qua 9Router và khi nào đáng trả tiền dùng Claude thật

⏱️ Nội dung video:
0:00 Học Claude trước khi trả tiền
0:04 Kết nối Claude Code qua 9Router
0:38 Demo Claude Code trong Terminal
1:18 Nếu Terminal khó dùng — Claude Cowork
1:24 Demo Claude Cowork
2:15 Kết quả — commit và 22/22 tests
2:40 Khi nào học free, khi nào dùng Claude thật

📺 Xem thêm (chưa cài 9Router xem tập 1 trước):
▸ EP01 — Cài đặt 9Router gom ChatGPT, Claude, GLM về 1 cổng: https://youtu.be/yPxLX17fzfA
▸ Trọn playlist AI Miễn Phí cho Developer: https://www.youtube.com/playlist?list=PLKniGwl6vJ6I

🔗 Mã nguồn 9Router (Open Source, MIT): https://github.com/decolua/9router

Bạn đang dùng Claude Code trong Terminal hay thích giao diện Claude Cowork hơn? Comment chia sẻ nhé!

#ClaudeCode #ClaudeCowork #9Router #AIMienPhi #AICoding #LapTrinh #LapTrinhLaCuocSong
```

### YouTube Tags (copy-paste)

```text
claude code miễn phí, claude code free, cách dùng claude code miễn phí, claude cowork, claude desktop 9router, 9router claude code, 9router hướng dẫn, ai coding miễn phí, claude code tutorial tiếng việt, ai gateway local, glm 5.3 claude code, claude pro miễn phí, lập trình với ai, vibe coding, công cụ ai cho developer, tiết kiệm token ai, anthropic claude code, lập trình là cuộc sống
```
