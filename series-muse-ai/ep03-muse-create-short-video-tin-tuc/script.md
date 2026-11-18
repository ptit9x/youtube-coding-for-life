# EP03 — Muse Tự Dựng Short Video Tin Tức Mỗi Ngày

> **Trạng thái:** ✅ Đã đăng YouTube — 2026-11-11
> **YouTube:** https://www.youtube.com/watch?v=Kg7gDhj0RRc

---

## PART 1 — SCRIPT

Video trước, mình đã chia sẻ cách dùng Muse quản lý kênh và đăng bài tự động lên Facebook và YouTube. Lần này, mình muốn đi xa hơn: để Muse tự dựng video.

Mình biết ngoài kia có rất nhiều cao thủ chia sẻ cách tạo video long hay short một cách chuyên nghiệp rồi. Mình không tranh chỗ đó. Mình chỉ muốn chia sẻ cách Muse làm short video tin tức theo phong cách của mình.

Bắt đầu đơn giản. Mình yêu cầu Muse tìm tin nóng hôm nay.

### 🎬 PROMPT 1 — Tìm tin tức hot hôm nay

> **Mục đích:** Lấy tin nóng trong ngày để làm nguồn nội dung cho short video.
> **Conversation:** Mới.
> **Prompt:**
> ```text
> Tìm tin công nghệ hot nhất hôm nay, phù hợp với developer Việt.
> Ưu tiên nguồn chính thức. Tóm tắt trong 5 ý chính, ghi link nguồn.
> ```
> **Kết quả mong đợi:** Muse trả danh sách tin kèm nguồn.

Muse trả về một vài tin đáng chú ý. Mình chọn tin phù hợp nhất và yêu cầu Muse dựng short video từ đó.

### 🎬 PROMPT 2 — Yêu cầu Muse dựng short video

> **Mục đích:** Kiểm tra khả năng tạo video mặc định của Muse.
> **Conversation:** Tiếp tục.
> **Prompt:**
> ```text
> Dựng một short video dọc từ tin tức vừa tìm được.
> Video khoảng 30–60 giây, có text overlay và voice-over.
> ```
> **Kết quả mong đợi:** Muse trả một video cơ bản.

Và đây là kết quả. Khá tệ đúng không? Chỉ đơn giản có mỗi chữ trắng trên nền đen. Không có chuyển cảnh, không có animation, không có gì gọi là "video" cả. Nó giống một slide PowerPoint hơn là một short video.

Nếu đăng cái này lên YouTube Shorts hay Facebook Reels, viewer sẽ lướt qua trong nửa giây.

Vậy làm sao để nâng cấp? Mình dùng Remotion — Rê-mô-sần. Đây là một thư viện mã nguồn mở dùng React để dựng video bằng code. Developer viết component React, Remotion render ra file MP4.

### 🎬 PROMPT 3 — Cài Remotion vào máy Muse

> **Mục đích:** Cài thư viện dựng video chuyên nghiệp vào môi trường Muse.
> **Conversation:** Tiếp tục.
> **Prompt:**
> ```text
> Cài đặt repository https://github.com/remotion-dev/remotion vào máy.
> Đây là thư viện dựng video bằng React.
> Cài xong thì xác nhận và cho tôi biết các skill mới có thể dùng.
> ```
> **Kết quả mong đợi:** Muse cài Remotion trên máy Ubuntu của nó.

Muse sẽ cài repository này vào máy Ubuntu riêng của Muse. Đúng rồi, Muse có một máy Ubuntu của riêng nó. Bạn không cần cài bất kỳ thứ gì trên máy cá nhân.

Trong lúc Muse cài đặt, mình giải thích nhanh. Remotion biến React component thành frame video. Bạn viết JSX như làm web, nhưng output là MP4 thay vì HTML. Đó là lý do nó mạnh: developer dùng đúng kỹ năng đã có để làm video.

Cài xong. Giờ mình yêu cầu Muse dựng lại short video với Remotion.

### 🎬 PROMPT 4 — Dựng lại video với Remotion

> **Mục đích:** So sánh chất lượng video trước và sau khi có Remotion.
> **Conversation:** Tiếp tục.
> **Prompt:**
> ```text
> Dựng lại short video tin tức vừa rồi, nhưng lần này dùng Remotion.
> Thêm animation, chuyển cảnh và typography đẹp hơn.
> Giữ voice-over và nội dung như cũ.
> ```
> **Kết quả mong đợi:** Video có animation và chuyển cảnh chuyên nghiệp hơn rõ rệt.

Và đây là kết quả. Tốt hơn rõ rệt đúng chưa? Có animation, có chuyển cảnh, typography sạch sẽ. Trông giống một short video thật.

Nhưng mình muốn nhiều hơn thế. Mình muốn video theo đúng format của kênh: đúng font, đúng màu, đúng nhịp. Muse dựng được video đẹp, nhưng nó dựng theo cách của nó, không phải theo cách của mình.

Nên mình đã tự dựng một template riêng. Repository tại github chấm com, gạch chéo, pê-tít-chín-ích, gạch chéo, auto generate short videos. Template này mình thiết kế sẵn layout, color scheme, font và animation cho kênh "Lập trình là cuộc sống". Muse chỉ cần điền nội dung vào.

### 🎬 PROMPT 5 — Dựng video theo template riêng

> **Mục đích:** Tạo short video đúng format và brand của kênh.
> **Conversation:** Tiếp tục.
> **Prompt:**
> ```text
> Cài repository https://github.com/ptit9x/auto-generate-short-videos vào máy.
> Đây là template short video của kênh tôi.
> Sau khi cài xong, dùng template này để dựng short video từ tin tức hôm nay.
> Giữ đúng format, font và color scheme trong template.
> ```
> **Kết quả mong đợi:** Video output theo đúng brand và format kênh.

Và kết quả đây. Video trả về đúng format mình muốn. Đúng font, đúng màu, đúng nhịp chuyển cảnh. Nội dung tin tức được tự động sắp xếp vào template.

Nhưng có một vấn đề: giọng đọc. Template mặc định dùng giọng NamMinh free của Edge TTS. Giọng này đọc tiếng Việt thì ổn, nhưng gặp từ tiếng Anh là tệ. Các bạn nghe thử đoạn này — ChatGPT, API, developer — phát âm sai hết. Đối với short video tin tức công nghệ mà đầy thuật ngữ tiếng Anh thì đây là vấn đề lớn.

Rất may là bản thân Muse cũng có giọng TTS tiếng Việt. Không phải giọng hay nhất, nhưng ít nhất phát âm từ tiếng Anh không bị sai. Nên mình prompt tiếp:

### 🎬 PROMPT 5b — Chuyển sang TTS của Muse

> **Mục đích:** Sửa lỗi phát âm tiếng Anh trong voice-over.
> **Conversation:** Tiếp tục.
> **Prompt:**
> ```text
> Ổn về UI rồi, giờ thay bằng TTS của mày thay vì giọng Namminh được không?
> ```
> **Kết quả mong đợi:** Muse render lại video với giọng TTS của chính nó, phát âm tiếng Anh chính xác hơn.

Kết quả tốt hơn hẳn. Giọng không tự nhiên bằng Vbee hay ElevenLabs, nhưng ít nhất không phát âm sai. Đối với short video tin tức, thế là đủ dùng.

Đó là sức mạnh của template. AI không cần đoán phong cách của bạn. Bạn định nghĩa format một lần, AI fill nội dung mỗi ngày.

Giờ mình gộp tất cả thành một workflow tự động.

### 🎬 PROMPT 6 — Tạo job hằng ngày

> **Mục đích:** Tự động hóa toàn bộ quy trình: tìm tin → dựng video → sẵn sàng upload.
> **Conversation:** Tiếp tục.
> **Prompt:**
> ```text
> Tạo job chạy mỗi ngày lúc 7 giờ sáng.
> Bước 1: Tìm tin công nghệ hot nhất trong 24 giờ.
> Bước 2: Dựng short video từ tin đó, dùng template auto-generate-short-videos.
> Bước 3: Lưu video và báo lại cho tôi review.
> Không tự upload. Chờ tôi duyệt.
> ```
> **Kết quả mong đợi:** Muse tạo lịch chạy hằng ngày và ghi rõ output là video chờ duyệt.

Vậy là mỗi sáng, mình có một short video tin tức sẵn sàng. Mình chỉ cần review và quyết định upload lên Facebook hay YouTube. Kết hợp với workflow đăng bài tự động ở tập một, toàn bộ quy trình từ tìm tin đến publish có thể chạy trong một ngày mà mình chỉ cần duyệt hai lần.

Về chất lượng giọng đọc, như mình vừa cho thấy, giọng NamMinh free đọc tiếng Anh rất tệ. TTS của Muse thì ổn hơn nhưng chưa phải tự nhiên nhất. Nếu bạn muốn giọng thật sự tự nhiên, vẫn phải dùng dịch vụ chuyên dụng như Vbee hoặc ElevenLabs — Ê-le-vần-lép. Thêm API key vào repository là dùng được.

Điều mình thấy giá trị nhất ở đây không phải video đẹp hay xấu. Mà là Muse có một máy tính riêng. Mình không cần cài Remotion trên máy cá nhân. Không cần chạy render làm nóng máy. Không cần tải video về rồi tự upload lên. Muse quản lý toàn bộ pipeline từ tìm tin, dựng video, đến sẵn sàng upload, trên máy của nó.

Bạn muốn template khác? Fork repository về, yêu cầu AI thay nội dung "Lập trình là cuộc sống" thành brand của bạn. Template là code React, AI đọc và sửa được.

Prompt nằm trong phần mô tả. Comment cách bạn đang dùng AI để tạo short video.

Tập sau mình sẽ dùng Muse Spark để build một app nhỏ, xem vibe coding có thật sự tiết kiệm thời gian không. Mình là Richard. Lập trình là cuộc sống.

---

## PART 2 — SHOT LIST / SCREEN RECORDING GUIDE

**Tổng thời lượng mục tiêu: ~7:00 (420 giây).**

| # | Thời lượng | Loại | Narration tương ứng | Footage cụ thể |
|---|---:|---|---|---|
| 1 | 15s | **[BROWSER]** | "Video trước… đăng bài tự động" | Montage nhanh: recap EP01 — Muse đăng Facebook, upload YouTube. |
| 2 | 10s | **[B-ROLL]** | "Mình chỉ muốn chia sẻ…" | Desk setup, monitor glow, bàn phím cơ. |
| 3 | 25s | **[BROWSER]** | Prompt 1 — tìm tin | Muse App: paste prompt, Muse trả danh sách tin. Tua 4x đoạn chờ. File: `001_find_news.mov`. |
| 4 | 15s | **[BROWSER]** | "Mình chọn tin phù hợp…" | Highlight tin được chọn, paste Prompt 2. |
| 5 | 25s | **[BROWSER]** | Prompt 2 — video tệ | Muse trả video cơ bản. Play video: chữ trắng nền đen, không animation. Dừng ở frame "tệ nhất". |
| 6 | 20s | **[DIAGRAM]** | "Remotion biến React component…" | Sơ đồ: JSX Component → Remotion Renderer → MP4. Overlay text giải thích. |
| 7 | 30s | **[BROWSER]** | Prompt 3 — cài Remotion | Muse cài repo trên Ubuntu. Tua 6–8x đoạn cài đặt. Giữ xác nhận cuối. |
| 8 | 30s | **[BROWSER]** | Prompt 4 — dựng lại video | Muse render video mới. Tua fast-forward + narration voice-over giải thích Remotion. File: `002_request_generate_by_remotion.mov`. |
| 9 | 20s | **[BROWSER]** | "Tốt hơn rõ rệt…" | Play video Remotion. So sánh side-by-side với video cũ nếu có. |
| 10 | 15s | **[BROWSER]** | "Mình đã tự dựng template…" | Mở GitHub repo `ptit9x/auto-generate-short-videos`. Scroll nhanh README. |
| 11 | 35s | **[BROWSER]** | Prompt 5 — dựng theo template | Muse cài repo template + render. Tua 8x đoạn cài; tốc độ thật lúc output. File: `002_request_generate_by_remotion1.mov` hoặc footage bổ sung. |
| 12 | 20s | **[BROWSER]** | "Video trả về đúng format…" | Play video output template. Zoom font, màu, layout. |
| 12b | 15s | **[BROWSER]** | "Nhưng có một vấn đề: giọng đọc…" | Play đoạn voice NamMinh đọc sai tiếng Anh từ video `chatgpt-48-months-short-autogen-v2-web.mp4`. Highlight lỗi phát âm. |
| 12c | 20s | **[BROWSER]** | Prompt 5b — chuyển TTS Muse | Paste prompt, Muse render lại với TTS riêng. Play so sánh giọng NamMinh vs giọng Muse. |
| 13 | 25s | **[BROWSER]** | Prompt 6 — tạo job hằng ngày | Paste prompt tạo daily job. Muse trả xác nhận lịch. Giữ screenshot lịch. |
| 14 | 15s | **[BROWSER]** | "TTS của Muse khá ổn…" | Play lại đoạn voice-over trong video. Overlay so sánh "Muse TTS vs Vbee/ElevenLabs (optional)". |
| 15 | 25s | **[DIAGRAM]** | "Muse có máy tính riêng…" | Sơ đồ: Muse Ubuntu → tìm tin → render video → upload → Facebook/YouTube. Highlight "không cài trên máy bạn". |
| 16 | 15s | **[BROWSER]** | "Fork repository về…" | Mở GitHub, chỉ nút Fork. Overlay text "Thay brand → template của bạn". |
| 17 | 15s | **[BROWSER]** | Outro — tập sau Muse Spark | Preview: terminal Muse Spark, plan → code. |
| 18 | 10s | **[B-ROLL]** | "Mình là Richard…" | Logo kênh, fade out. |

**Tổng: ~415 giây ≈ 6:55.**

### Lưu ý quay

- **File có sẵn:** `001_find_news.mov` (tìm tin), `002_request_generate_by_remotion.mov` và `002_request_generate_by_remotion1.mov` (render Remotion + template).
- **Cần quay bổ sung:** Video output tệ (trước Remotion) nếu chưa có trong footage. Prompt 6 (tạo daily job). So sánh side-by-side.
- **So sánh trước/sau:** Dùng split-screen hoặc cut nhanh giữa video tệ và video Remotion. Viewer cần thấy sự khác biệt trong 3 giây.
- **Fast-forward + narration:** Mọi đoạn Muse cài đặt hoặc render, tua 6–10x. Voice-over giải thích concept trong lúc tua. Không có dead time.
- **Cài đặt màn hình:** Dark mode Muse, crop đủ lớn đọc trên điện thoại, zoom 125–150%. Che email, token và tài khoản cá nhân. IDE dùng One Dark Pro, JetBrains Mono tối thiểu 18px nếu có cảnh code.

---

## PART 3 — THUMBNAIL IMAGE PROMPTS

1. A cinematic photograph of a Vietnamese developer watching an AI agent automatically generate a short video on a dark monitor, news headlines floating as holographic text around the screen, dark moody lighting, monitor glow illuminating the scene, code visible on screen with syntax highlighting in green and cyan on dark background, shallow depth of field, bokeh city lights through window, 8k, 16:9, photorealistic, like a high-end tech commercial or developer documentary. Not a screenshot, not a tutorial, not cartoon.

2. A cinematic photograph of a glowing video timeline being assembled by invisible AI hands on a dark developer desk, floating news text cards snapping into a vertical video template, dark moody lighting, neon syntax highlighting in green and cyan, shallow depth of field, rain and city bokeh, film grain, anamorphic lens flare, 8k, 16:9, photorealistic, like a developer documentary. Not a screenshot, not a tutorial, not cartoon.

3. A cinematic photograph of a developer desk at night with one monitor showing a news feed and another showing a freshly rendered short video, code and video frames reflecting on the desk surface, dark moody lighting, monitor glow illuminating the scene, code visible with green and cyan syntax highlighting, shallow depth of field, bokeh city lights, 8k, 16:9, photorealistic, like a high-end tech commercial. Not a screenshot, not a tutorial, not cartoon.

---

## PART 4 — TITLES (10)

1. Muse tự dựng short video tin tức mỗi ngày — tôi chỉ cần duyệt | Lập trình là cuộc sống
2. Tôi để AI làm short video và kết quả tệ đến mức phải cài thêm tool | Lập trình là cuộc sống
3. Từ video tệ hại đến short tin tức tự động mỗi sáng | Lập trình là cuộc sống
4. AI dựng short video — trước và sau khi cài Remotion | Lập trình là cuộc sống
5. Muse có máy riêng, render video không cần máy tôi | Lập trình là cuộc sống
6. Short video tin tức mỗi ngày mà không cần mở Premiere | Lập trình là cuộc sống
7. Tôi thử dùng AI tạo short video tin tức tự động | Lập trình là cuộc sống
8. 1 template + 1 AI = short video mỗi sáng | Lập trình là cuộc sống
9. AI dựng video bằng code — Remotion + Muse thay đổi mọi thứ | Lập trình là cuộc sống
10. Đừng tự render video — để AI dùng máy của nó | Lập trình là cuộc sống

**Khuyên dùng:** Title 1.

---

## PART 5 — THUMBNAIL PACKAGE (3 OPTIONS)

### Option 1 — AI DỰNG VIDEO

**Image prompt:** A cinematic photograph, a developer silhouette on the right watching a vertical short video being rendered on a giant glowing monitor by an AI agent, dramatic neon green and cyan lighting, floating news headline text cards and video timeline elements, dark moody background with rainy city bokeh, high contrast, dramatic rim lighting, deep shadows, vivid saturated neon colors, subject positioned on the right side leaving empty dark space on the left for text, 8k, 16:9. Photorealistic, not cartoon or illustration.

**Text:** `AI DỰNG` trắng / `VIDEO` xanh `#00FF41` / badge `MỖI SÁNG` trắng, nền `#1a1a2e`, viền xanh.

### Option 2 — TRƯỚC / SAU

**Image prompt:** A cinematic photograph, a split screen effect showing a terrible plain text video on the left transforming into a professional animated short video on the right with a glowing divider line between them, dramatic neon green and purple lighting, floating code and video elements, dark moody background with city bokeh, extreme contrast, dramatic rim lighting, deep shadows, vivid saturated neon colors, empty dark space on the left for text overlay, 8k, 16:9. Photorealistic, not cartoon or illustration.

**Text:** `TRƯỚC` trắng / `SAU` xanh `#00FF41` / badge `REMOTION + MUSE` trắng, nền `#1a1a2e`, viền xanh.

### Option 3 — KHÔNG CẦN MÁY BẠN

**Image prompt:** A cinematic photograph, a developer relaxing while an AI Ubuntu server icon renders a glowing short video autonomously in the background, dramatic neon green and cyan rim lighting, floating video frames and news cards, dark moody background with fog and city bokeh, extreme contrast, dramatic rim lighting, deep shadows, vivid saturated neon colors, subject positioned on the right side leaving empty dark space on the left for text, 8k, 16:9. Photorealistic, not cartoon or illustration.

**Text:** `KHÔNG CẦN` trắng / `MÁY BẠN` xanh `#00FF41` / badge `MUSE TỰ RENDER` trắng, nền `#1a1a2e`, viền xanh.

**Typography cho cả ba:** Canvas 1280×720. Font Anton cho hook, JetBrains Mono cho badge. Mỗi line cao 110–140px, line spacing 0.85. Text block chiếm một phần ba bên trái. Neon blur 8–12px, opacity 60–70%, black stroke 6–10px. Không đè chữ lên mặt hoặc key visual. Thêm noise nhẹ. Typeset trong Canva và giữ bản sạch không chữ.

---

## PART 6 — YOUTUBE SEO

### Description

```text
Video trước mình dùng Muse đăng bài lên Facebook và YouTube. Lần này: để Muse tự dựng short video tin tức.

Kết quả đầu tiên rất tệ — chỉ có chữ trắng nền đen. Sau khi cài Remotion và template riêng, video đã trông chuyên nghiệp hơn hẳn. Quan trọng nhất: Muse dùng máy Ubuntu của nó để render, không hại máy mình.

⏩ 0:00 — Muse dựng video lần đầu — kết quả tệ
⏩ 0:50 — Cài Remotion — thư viện dựng video bằng React
⏩ 1:50 — Dựng lại với Remotion — khác biệt rõ rệt
⏩ 2:50 — Template riêng cho kênh
⏩ 3:30 — Lỗi giọng NamMinh đọc tiếng Anh — chuyển sang TTS Muse
⏩ 4:00 — Tạo job hằng ngày: tìm tin → dựng video → chờ duyệt
⏩ 5:00 — TTS và giọng đọc
⏩ 5:30 — Muse có máy riêng — không cần cài trên máy bạn
⏩ 6:15 — Fork template và tùy chỉnh

🔗 Remotion: https://github.com/remotion-dev/remotion
🔗 Template short video: https://github.com/ptit9x/auto-generate-short-videos

#MuseAI #ShortVideo #Remotion #AIAgent #TinTuc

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

`Muse AI, Muse tạo short video, AI dựng video tự động, Remotion, short video tin tức, AI video generator, Muse Ubuntu, auto generate short video, AI content creation, TTS Muse, lập trình là cuộc sống`

### Pinned Comment

```text
Template short video: https://github.com/ptit9x/auto-generate-short-videos

Fork về, yêu cầu AI thay brand thành của bạn. Mỗi sáng có short video tin tức sẵn sàng upload.
🎥 Chưa có Muse? Xem hướng dẫn đăng ký: https://www.youtube.com/watch?v=hQzSDxDhX6s
🎥 Cách 2: https://www.youtube.com/watch?v=5B7GUlVM32g

Bạn đang dùng tool nào để tạo short video? 👇
```

