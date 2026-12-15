# EP07 — Xin GPU T4 Miễn Phí Từ Google Và Để Muse Tự Chạy: Colab CLI + VieNeu-TTS + Whisper

> **Trạng thái:** 🟡 Đang quay
> **Chủ đề:** Dùng Muse vận hành Google Colab CLI — xin GPU T4 free, chạy Whisper + VieNeu-TTS, tự sinh Short video và đăng lên YouTube/Facebook
> **Kênh:** [@laptrinhlacuocsong](https://youtube.com/@laptrinhlacuocsong)
> **Target runtime:** ~8:00 (480s)
> **Outcome:** Viewer thấy Muse xin GPU T4 miễn phí qua Colab CLI, chạy pipeline 2 chiều (Whisper làm phụ đề + VieNeu-TTS đọc kịch bản), tự dựng Short video tin tức và đăng lên YouTube + Facebook — tất cả host chỉ duyệt, không gõ Terminal.
> **Video liên quan:** Short 68s ngày 10/11 — https://www.youtube.com/shorts/M-NY6WnJoZw
> **Số liệu fact-check:** Repo 2.224 stars / 309 forks (11/11/2026), Google công bố 05/06/2026.

---

## PART 1 — SCRIPT

Máy bạn không có card màn hình? Vẫn train AI được, vẫn làm phụ đề bằng Whisper được, vẫn tạo giọng đọc tiếng Việt được. Vì Google cho mượn hẳn một con GPU T4 miễn phí. Và từ năm nay, không cần mở trình duyệt nữa. Chỉ một dòng lệnh trong Terminal là xin được máy.

Nhưng hôm nay mình không tự gõ Terminal. Mình để Muse làm.

Mình gửi cho Muse link repo google-colab-cli — Gúc-gồ cô-láp CLI — tool chính chủ của Google, mã nguồn mở, công bố từ tháng sáu năm hai ngàn hai mươi sáu. Và yêu cầu nó điều tra xem tool này làm được gì thật sự.

> ### 🎬 CLIP 1 — Muse điều tra Colab CLI + tự cài + OAuth (colab_001_google.mov)
>
> **Footage:** Muse App — host gửi link repo, Muse trả fact-check, tự cài CLI v0.8.0 trên Ubuntu 24.04, giải thích Whisper vs TTS, xử lý OAuth (chỉ tick quyền Colab, bỏ Drive + Cloud).
> **Conversation:** Mới — "Use Google Colab CLI for T4 GPU".
> **Thời lượng clip:** 12.8s (dùng hết, có thể tua nhẹ 1.5x).
> **Ghi chú quay:** Clip đã quay sẵn. Blur email + OAuth token nếu hiện.

Muse đọc repo rồi trả lại danh sách fact rõ ràng. Hai ngàn hai trăm hai mươi bốn stars. Apache-2.0. Xin được CPU, GPU T4 free, còn A100 hay H100 thì phải trả tiền. Chỉ chạy trên Linux và macOS, Windows chưa hỗ trợ.

Và nó không chờ mình bảo cài. Nó tự cài luôn google-colab-cli trên con Ubuntu của nó, đăng nhập Google, xong xuôi hết. Bước duy nhất cần tay người là tick quyền Colab khi Google hỏi — Muse gửi link, mình bấm đồng ý.

Nói trước cho đỡ thất vọng: free thật chỉ có T4 thôi. Mười sáu ghi-ga-bai VRAM. Quota động — Google không cam kết lúc nào cũng có máy. Session tối đa khoảng mười hai giờ, để idle chín mươi phút là bị ngắt.

Nhưng T4 free mà biết dùng thì làm được rất nhiều. Whisper làm phụ đề tiếng Việt. Sinh ảnh SDXL. Fine-tune model bảy đến chín tỷ tham số bằng QLoRA. Chạy thử LLM nhỏ bản quantized.

Nguyên tắc chọn việc cho T4: nặng tính toán, không cần model khổng lồ.

Vậy T4 cài được, giờ mình muốn Muse làm một việc thật: chạy Whisper để tạo phụ đề tiếng Việt cho video kênh. Và ngược lại — lấy kịch bản chữ, chạy model VieNeu-TTS để tạo giọng đọc.

> ### 🎬 CLIP 2 — Muse chạy Whisper + test Edge TTS (colab_002_google-2.mov)
>
> **Footage:** Muse App — test giọng đọc Edge TTS (NamMinh, HoaiMy), chạy Whisper trên T4, output file phụ đề .srt.
> **Conversation:** Tiếp tục.
> **Thời lượng clip:** 40.9s (tua 2–3x đoạn chờ, giữ nguyên lúc hiện kết quả .srt).
> **Ghi chú quay:** Clip đã quay sẵn.

Muse xin T4, cài faster-whisper, chạy transcribe rồi trả file .srt về. Cái hay là mình không phải mở Colab Notebook, không phải bấm từng ô. Muse tự gõ lệnh `colab new`, `colab exec`, `colab download` trên máy của nó.

Ngoài Whisper, mình muốn thử chiều ngược lại. Đưa chữ vào, lấy giọng đọc ra. Trước giờ kênh mình dùng giọng Meta AI Smooth — giọng chung chung, nghe được nhưng không tự nhiên. Edge TTS có hai giọng Việt — NamMinh nam, HoaiMy nữ — cũng tạm. Nhưng mình muốn giọng Việt thật sự tự nhiên hơn.

> ### 🎬 CLIP 3 — Muse chạy VieNeu-TTS trên T4 (colab_003-voice-free.mov)
>
> **Footage:** Muse App — VieNeu-TTS v3 Turbo, 25 giọng Bắc/Trung/Nam, demo audio Minh Quân + Minh Đức, pipeline 2 chiều.
> **Conversation:** Tiếp tục.
> **Thời lượng clip:** 128.0s (tua 3–4x đoạn Muse xử lý, giữ đoạn nghe thử giọng Minh Quân + Minh Đức nguyên tốc độ).
> **Ghi chú quay:** Clip đã quay sẵn. Khi nghe audio demo, KHÔNG tua — để viewer nghe rõ giọng.

Và đây là phát hiện hay. VieNeu-TTS v3 Turbo — model TTS tiếng Việt chạy trên T4, hai mươi lăm giọng sẵn có, đủ Bắc Trung Nam. Giấy phép Apache-2.0, dùng cho video kiếm tiền được.

Muse tạo hai bản nhập tạo giọng trên T4. Minh Quân — giọng Bắc, nam, đọc tự nhiên. Minh Đức — Bắc, nam, phong cách tin tức. Nghe thử thì Minh Quân tự nhiên hơn nhiều so với Edge TTS.

Session T4 tạo tất rồi, không tốn gì thêm. Từ nay pipeline chốt luôn hai chiều trên Colab: video sang .srt bằng Whisper, và .srt sang giọng đọc bằng VieNeu.

Mình chọn giọng Minh Quân để áp dụng cho Short kênh.

> ### 🎬 CLIP 4 — Chốt giọng + cập nhật quy trình Short (colab_004_short_video.mov)
>
> **Footage:** Muse App — chốt giọng Minh Quân cho kênh, workflow sinh Short mới (Colab CLI → VieNeu → Whisper), Muse scan tin tức mới.
> **Conversation:** Tiếp tục.
> **Thời lượng clip:** 40.1s (dùng hết, tua nhẹ 1.5x).
> **Ghi chú quay:** Clip đã quay sẵn.

Giờ mình chốt: giọng chuẩn cho kênh là Minh Quân. Muse tự cập nhật quy trình — từ nay mỗi Short mới sẽ xin T4 free qua Colab CLI, tạo giọng bằng VieNeu, phụ đề riêng.

Và để chứng minh pipeline chạy thật, mình bảo Muse dựng luôn một Short tin tức ngay bây giờ.

> ### 🎬 CLIP 5 — Muse tự dựng Short Gemini 4 Carbon (colab_005_short_video.mov)
>
> **Footage:** Muse App — scan tin Gemini 4 Carbon, soạn kịch bản, tạo TTS session, QA frames, dựng Short hoàn chỉnh.
> **Conversation:** Tiếp tục.
> **Thời lượng clip:** 186.8s (tua 4–6x đoạn Muse xử lý dài, giữ nguyên đoạn hiện kịch bản + QA frames).
> **Ghi chú quay:** Clip đã quay sẵn. Đây là clip dài nhất — cần voice-over narration trải đều lúc tua.

Muse scan ba tin hôm nay: một lỗ hổng Git, Gemini 4 Carbon mở cho developer, và Claude ra Sheets. Mình chọn Gemini 4 Carbon — model mạnh nhất của Google, giá hai đô cho developer qua AI Studio. Muse tự soạn kịch bản, kiểm tra fact từ Google Blog, tạo giọng Minh Quân trên T4, dựng Short bảy mươi giây có tiêu đề "Gemini 4 Carbon Mở Cho Developer", QA từng frame.

Đây là lúc mình thấy pipeline thật sự hoạt động. Từ tin tức đến video hoàn chỉnh, mình chỉ duyệt ở hai chỗ: chọn tin nào và bấm đăng.

> ### 🎬 CLIP 6 — Muse đăng YouTube Short + Facebook Reel (colab_006_end.mov)
>
> **Footage:** Muse App — đăng Short lên YouTube + Facebook Reel, preview video (dark terminal aesthetic).
> **Conversation:** Tiếp tục.
> **Thời lượng clip:** 17.8s (dùng hết, giữ nguyên tốc độ — cảnh quan trọng).
> **Ghi chú quay:** Clip đã quay sẵn.

Mình duyệt xong, bấm đăng. Muse upload lên YouTube Short và Facebook Reel cùng lúc. Tiêu đề, phụ đề tiếng Việt, comment ghim — tất cả đã soạn sẵn.

Quay lại nhìn toàn bộ: một con GPU T4 miễn phí, xin bằng một dòng lệnh, chạy được Whisper và VieNeu-TTS. Muse vận hành toàn bộ qua Colab CLI mà mình không mở Terminal lần nào.

Nhưng nói thẳng: đừng kỳ vọng quá. T4 free không thay được Claude hay ChatGPT. Nó là phần cứng, chỉ chạy model open-source nhỏ mà bạn tự tải về. Không train nổi model ba mươi tỷ tham số trở lên. Không dùng làm server hai mươi bốn trên bảy. Và tuyệt đối đừng đào coin — vi phạm điều khoản là khóa tài khoản.

Video Short một phút giới thiệu Colab CLI mình để link ở mô tả. Tập sau mình dùng Muse đăng bài tự động lên Binance Square — AI viết, người duyệt. Mình là Richard. Lập trình là cuộc sống.

---

## PART 2 — SHOT LIST / SCREEN RECORDING GUIDE

**Tổng thời lượng mục tiêu: ~8:00 (480s).**

**Cài đặt chung:** Tất cả footage đã quay sẵn — screen recording Muse App trên Mac. Dark theme. Font ≥18px khi zoom. Blur email, token, đường dẫn cá nhân nếu hiện.

| # | Thời lượng | Loại | Clip nguồn | Narration tương ứng | Cách xử lý footage | Ghi chú |
|---|---:|---|---|---|---|---|
| 1 | 10s | **[B-ROLL + TEXT]** | — | Hook: "Máy bạn không có card màn hình?… Mình để Muse làm" | Text overlay animated: `GPU T4 = 0đ` + `COLAB CLI` | Không cần clip — dùng background dark + text. Hoặc cắt 2–3s từ clip 1 làm flash preview |
| 2 | 40s | **[BROWSER]** | `colab_001_google.mov` (12.8s) | "Mình gửi cho Muse link repo… bấm đồng ý" | Chạy nguyên tốc độ (12.8s chỉ hơn 2 lượt). Voice-over giải thích 3 phần: (1) Muse fact-check repo stats, (2) tự cài CLI v0.8.0 trên Ubuntu 24.04, (3) OAuth flow — mình tick quyền Colab. Zoom vào: stars, cài đặt log, OAuth consent screen | Overlay text: `2.224 ⭐ · CLI v0.8.0 · OAuth ✓` · Blur email + token |
| 3 | 25s | **[DIAGRAM]** | — | "Nói trước cho đỡ thất vọng… không cần model khổng lồ" | Sơ đồ/bảng: T4 Free → Whisper, SDXL, QLoRA 7–9B ✓ / A100, H100, train 30B+ ✗ | Giới hạn rõ ràng — thẳng thắn trước khi demo |
| 4 | 60s | **[BROWSER]** | `colab_002_google-2.mov` (40.9s) | "Muse xin T4… NamMinh nam, HoaiMy nữ" | Tua 2x đoạn cài whisper. Giữ nguyên lúc hiện .srt output + Edge TTS audio. Zoom vào file .srt | Voice-over giải thích pipeline Whisper trong lúc tua |
| 5 | 105s | **[BROWSER]** | `colab_003-voice-free.mov` (128.0s) | "VieNeu-TTS v3 Turbo… pipeline chốt hai chiều" | Tua 3–4x đoạn Muse processing (typing/searching). GIỮA NGUYÊN tốc độ đoạn nghe Minh Quân + Minh Đức (~15s mỗi demo audio). Zoom vào 25 giọng list. **CẮT clip trước đoạn host type "Ok dùng giọng Minh Quân"** — đoạn đó trùng đầu clip 4 | Cảnh QUAN TRỌNG — viewer nghe giọng AI tiếng Việt tự nhiên. Overlay `VieNeu-TTS v3 · 25 giọng · Apache-2.0` |
| 6 | 35s | **[BROWSER]** | `colab_004_short_video.mov` (40.1s) | "Giọng chuẩn cho kênh là Minh Quân… dựng luôn một Short" | **BẮT ĐẦU từ đoạn "Ok dùng giọng Minh Quân"** (trùng cuối clip 3 — dùng clip 4 cho đoạn này). Tua nhẹ 1.5x. Zoom vào quy trình mới: Colab CLI → VieNeu → Whisper → Short | Transition — chuyển từ setup sang demo thật |
| 7 | 120s | **[BROWSER]** | `colab_005_short_video.mov` (186.8s) | "Muse chọn tin Gemini 4 Carbon… chọn tin nào và bấm đăng" | Tua 4–6x đoạn Muse soạn kịch bản + tạo TTS. Giữ nguyên: đoạn hiện kịch bản Short, QA frames, preview video | Voice-over narration TRẢI ĐỀU lúc tua: giải thích pipeline đang chạy. Clip dài nhất — cần edit kỹ |
| 8 | 35s | **[BROWSER]** | `colab_006_end.mov` (17.8s) | "Mình duyệt xong, bấm đăng… không mở Terminal lần nào" | Nguyên tốc độ — cảnh quan trọng. Giữ 3–4s lúc hiện Short preview (dark terminal aesthetic). Zoom vào YouTube Studio + Facebook upload | Overlay: `YouTube Short ✓ · Facebook Reel ✓` |
| 9 | 25s | **[DIAGRAM]** | — | "Đừng kỳ vọng quá… khóa tài khoản" | Bảng giới hạn: session ~12h, idle 90min ngắt, A100/H100 trả phí ($9.99/100 CU), Windows ✗, đào coin = ban | Thẳng thắn — không tô hồng |
| 10 | 25s | **[B-ROLL]** | — | Outro: "Tập sau mình dùng Muse đăng bài Binance Square… Lập trình là cuộc sống" | Fade logo kênh → outro chuẩn v2 (hero `< Lập trình là cuộc sống />` + nút Subscribe) | Teaser EP08 |

**Tổng: ~480s = 8:00.**

### Lưu ý edit

- **Tất cả 6 clips đã quay sẵn** — footage là screen recording Muse App, KHÔNG phải Terminal Mac.
- **Cảnh 5 là trụ cột video** (~105s) — đoạn nghe VieNeu-TTS giọng Minh Quân/Minh Đức phải giữ nguyên tốc độ. Đây là "wow moment" cho viewer.
- **Cảnh 7 dài nhất** (~120s) — cần voice-over narration kín lúc tua để không có dead time.
- **Cảnh 2 + 3:** Sơ đồ giới hạn T4 đặt SỚM trong video — thẳng thắn trước, demo sau. Viewer tin hơn.
- Tua đoạn Muse processing/typing ở 3–6x, luôn kèm voice-over.
- Zoom chữ khi nội dung quan trọng (stats repo, file .srt, giọng list, QA frames).

---

## PART 3 — THUMBNAIL IMAGE PROMPTS

**Prompt 1 — "GPU T4 Free + Muse" (khuyên dùng):**

A cinematic photograph of the Muse AI app interface on a dark Mac screen showing a chat conversation about Google Colab CLI with terminal commands and GPU statistics visible, dramatic neon green glow from the screen illuminating a dark desk, mechanical keyboard in foreground, shallow depth of field, bokeh city lights through window, 8k, 16:9, photorealistic, like a high-end tech documentary. Not a screenshot, not a tutorial, not cartoon.

**Prompt 2 — "Không Cần Card Màn Hình":**

A cinematic photograph of a laptop on a dark developer desk with a holographic GPU card floating above the screen being downloaded from a cloud, dramatic neon green glow on the GPU and cyan terminal reflections, no physical graphics card anywhere, dark moody atmosphere with rain on window, shallow depth of field, 8k, 16:9, photorealistic, like a sci-fi tech commercial. Not a screenshot, not cartoon.

**Prompt 3 — "Pipeline Tự Động":**

A cinematic photograph of a developer watching multiple floating holographic panels showing a video being transcribed into subtitles on one panel and text being converted to Vietnamese speech on another, neon green and cyan data streams connecting the panels, dark moody room with monitor glow, shallow depth of field, 8k, 16:9, photorealistic, like a developer documentary. Not a screenshot, not cartoon.

---

## PART 4 — TITLES (10)

1. Xin GPU T4 FREE từ Google — để Muse tự chạy Whisper và tạo giọng Việt | Lập trình là cuộc sống
2. Muse xin GPU miễn phí, tự dựng Short video, tự đăng YouTube — tôi chỉ duyệt | Lập trình là cuộc sống
3. GPU free + AI agent = pipeline video tự động: Whisper + VieNeu-TTS trên T4 | Lập trình là cuộc sống
4. Tôi không gõ Terminal lần nào — Muse tự xin GPU T4 và dựng Short video | Lập trình là cuộc sống
5. 1 dòng lệnh = GPU miễn phí — Muse chạy Whisper và tạo giọng đọc tiếng Việt | Lập trình là cuộc sống
6. Google Colab CLI + Muse: xin T4, làm phụ đề, tạo giọng Việt, đăng video | Lập trình là cuộc sống
7. Không có card màn hình? Muse xin GPU Google và dựng video cho bạn | Lập trình là cuộc sống
8. VieNeu-TTS — giọng đọc tiếng Việt 25 giọng, chạy free trên GPU Google | Lập trình là cuộc sống
9. Từ tin tức đến YouTube Short — Muse làm hết trên GPU T4 miễn phí | Lập trình là cuộc sống
10. colab new --gpu T4 — dòng lệnh biến Muse thành nhà sản xuất video | Lập trình là cuộc sống

**Khuyên dùng:** Title 2 (curiosity gap mạnh + workflow rõ) hoặc Title 4 (shock factor). A/B test Title 5 cho SEO keyword "GPU miễn phí".

---

## PART 5 — THUMBNAIL PACKAGE (3 OPTIONS)

### Option 1 — "GPU T4 FREE" (khuyên dùng — image Prompt 1)

**Text spec:**
- Line 1: **GPU T4** — `#00FF41` neon green
- Line 2: **FREE** — `#FFFFFF` white
- Line 3: **MUSE TỰ CHẠY** — `#00D4FF` cyan
- Badge: **COLAB CLI** — `#FFFFFF` white, nền `#1a1a2e` viền neon green

### Option 2 — "TỰ DỰNG SHORT" (image Prompt 3)

**Text spec:**
- Line 1: **TỰ DỰNG** — `#FFFFFF` white
- Line 2: **SHORT** — `#00FF41` neon green
- Line 3: **TỰ ĐĂNG** — `#FF4444` neon red
- Badge: **GPU FREE** — `#00D4FF` cyan, nền `#1a1a2e` viền neon

### Option 3 — "KHÔNG GÕ TERMINAL" (image Prompt 2)

**Text spec:**
- Line 1: **KHÔNG GÕ** — `#FFFFFF` white
- Line 2: **TERMINAL** — `#FF4444` neon red (gạch bỏ)
- Line 3: **MUSE LÀM HẾT** — `#00FF41` neon green
- Badge: **T4 16GB FREE** — `#00D4FF` cyan, nền `#1a1a2e` viền neon

**Typography chung (cả 3 option):** Canvas 1280×720. Font **Anton** cho line 1–3, **JetBrains Mono** cho badge. Mỗi line cao 110–140px. Line spacing 0.85. Text block bên trái ~1/3 khung. Neon glow: duplicate layer, blur 10–12px, opacity 60–70% màu trùng chữ. Black outline 8px. KHÔNG đè text lên subject. Scan-line overlay nhẹ. Giữ bản text-free.

---

## PART 6 — YOUTUBE SEO

### Description

```text
Muse xin GPU T4 miễn phí từ Google bằng Colab CLI, tự chạy Whisper làm phụ đề tiếng Việt, tạo giọng đọc bằng VieNeu-TTS, dựng Short video tin tức và đăng lên YouTube + Facebook — tôi chỉ duyệt.

⚠️ Nói cho đúng: Colab CLI Google công bố từ 05/06/2026. Free thật chỉ có T4 (quota động, session tối đa ~12h). A100/H100 cần Colab Pro/Pro+ hoặc compute units (~$9.99/100 CU).

⏩ 0:00 — GPU T4 free bằng 1 dòng lệnh
⏩ 0:10 — Muse điều tra Colab CLI — fact check
⏩ 0:50 — T4 làm được gì / không làm được gì
⏩ 1:15 — Muse chạy Whisper trên T4 — phụ đề .srt
⏩ 2:15 — VieNeu-TTS: 25 giọng tiếng Việt trên T4
⏩ 4:00 — Chốt giọng Minh Quân cho kênh
⏩ 4:35 — Muse tự dựng Short tin tức Gemini 4 Carbon
⏩ 6:35 — Đăng YouTube Short + Facebook Reel
⏩ 7:10 — Giới hạn T4 phải biết

Lệnh chính (Muse chạy trên máy nó):
colab new --gpu T4
colab exec -s gpu-free -f transcribe.py
colab run --gpu T4 train.py
colab usage
colab stop

━━━━━━━━━━━━━━━━━━━━━━
🔗 LINK HỮU ÍCH
━━━━━━━━━━━━━━━━━━━━━━
▸ Google Colab CLI repo: https://github.com/googlecolab/google-colab-cli
▸ Short 68s giới thiệu Colab CLI: https://www.youtube.com/shorts/M-NY6WnJoZw
▸ EP01 — Quản lý Facebook Page & YouTube: https://www.youtube.com/watch?v=D5NMKNz1Dmc
▸ EP02 — Điều khiển Muse từ điện thoại: https://www.youtube.com/watch?v=A4654WEvdIY

━━━━━━━━━━━━━━━━━━━━━━
🎁 NHẬN 1 TỶ TOKEN MUSE MIỄN PHÍ
━━━━━━━━━━━━━━━━━━━━━━
Check out Muse, your personal AI agent. Redeem my code in Settings within 48 hours of joining and we'll both get 1 billion Muse tokens.
👉 Code: 16NESL
👉 Đăng ký tại: https://muse.ai/join
⚠️ Bạn cần nhập mã trong vòng 48 giờ sau khi tạo tài khoản Muse!
🎥 Hướng dẫn đăng ký Muse: https://www.youtube.com/watch?v=hQzSDxDhX6s
🎥 Hướng dẫn đăng ký Muse (cách 2): https://www.youtube.com/watch?v=5B7GUlVM32g

#GoogleColab #ColabCLI #GPUFree #MuseAI #LapTrinhLaCuocSong
```

### Tags (paste vào YouTube Studio)

```
Google Colab CLI, google-colab-cli, GPU T4 miễn phí, GPU free, Colab Terminal, Muse AI Colab, Whisper phụ đề tiếng Việt, VieNeu-TTS, TTS tiếng Việt, giọng đọc AI tiếng Việt, Muse AI agent, Short video tự động, AI tự dựng video, colab new gpu T4, lập trình là cuộc sống, AI miễn phí
```

### Hashtags (3 hiển thị trên tiêu đề)

```
#GoogleColab #MuseAI #GPUFree
```

### Pinned Comment (ghim lên đầu)

```
📌 Mã giới thiệu Muse: 16NESL
👉 Đăng ký: https://muse.ai/join
⏰ Nhập mã trong Cài đặt → Quy đổi mã lời mời, trong vòng 48 giờ → cả hai được 1 TỶ token!

📌 Repo Colab CLI: https://github.com/googlecolab/google-colab-cli
Anh em xin được T4 lúc mấy giờ? Comment giờ + khu vực nhé 👇
Muốn mình làm video Whisper chi tiết thì comment "WHISPER".
```
