# EP09 — Muse Tự Đăng Bài Binance Square Mỗi Ngày

> **Trạng thái:** 🟡 Đang viết kịch bản
> **Chủ đề:** Muse tự động tìm tin, viết bài, và đăng lên Binance Square
> **Kênh:** [@laptrinhlacuocsong](https://youtube.com/@laptrinhlacuocsong)
> **Target runtime:** ~6:00 (360s)
> **Outcome:** Viewer thấy Muse có thể tự tìm tin crypto, viết bài theo format Binance Square, tự vào trang đăng bài, và tạo lịch chạy hằng ngày — tất cả với nguyên tắc "AI làm, người duyệt".

---

## PART 1 — SCRIPT

Tập trước mình dùng Muse cài đặt và chạy Google Colab trên máy của nó. Hôm nay mình thử một việc mà nhiều anh em crypto quan tâm: tự đăng bài lên Binance Square.

Binance Square là nền tảng nội dung của Binance. Ai đăng bài đều đặn, có tương tác, thì được thưởng token. Vấn đề là viết bài mỗi ngày rất mệt. Nên mình giao cho Muse.

### 🎬 PROMPT 1 — Tìm tin crypto hot hôm nay

> **Mục đích:** Lấy tin nóng crypto trong ngày làm nguồn viết bài.
> **Conversation:** Mới.
> **Prompt:**
> ```text
> Tìm 5 tin crypto nóng nhất hôm nay. Ưu tiên nguồn chính thức:
> CoinDesk, The Block, Binance Blog. Tóm tắt mỗi tin trong 2 câu,
> ghi link nguồn. Đánh giá tin nào phù hợp nhất để viết bài
> Binance Square cho developer Việt.
> ```
> **Kết quả mong đợi:** Muse trả danh sách tin kèm đánh giá.

Muse trả về năm tin. Nó tự đánh giá tin nào phù hợp nhất cho đối tượng developer Việt. Mình chọn tin số hai vì nó liên quan đến công nghệ mới.

### 🎬 PROMPT 2 — Viết bài Binance Square

> **Mục đích:** Tạo bài viết theo format Binance Square.
> **Conversation:** Tiếp tục.
> **Prompt:**
> ```text
> Viết bài Binance Square từ tin số 2. Format:
> - Tiêu đề gây tò mò, tối đa 60 ký tự
> - Nội dung 200–300 từ, chia đoạn rõ ràng
> - Có 1 câu hỏi cuối để tăng tương tác
> - 5 hashtag phù hợp
> - Giọng văn chuyên nghiệp nhưng dễ hiểu
> Viết bằng tiếng Việt. Không copy nguyên tin, phải viết lại.
> ```
> **Kết quả mong đợi:** Bài viết hoàn chỉnh sẵn sàng dán vào Binance Square.

Kết quả khá ổn. Tiêu đề gây tò mò, nội dung chia đoạn rõ ràng, có câu hỏi cuối. Mình chỉ cần đọc lại và sửa vài chỗ là đăng được.

### 🎬 PROMPT 3 — Tự đăng bài lên Binance Square

> **Mục đích:** Muse tự vào Binance Square và đăng bài.
> **Conversation:** Tiếp tục.
> **Prompt:**
> ```text
> Mở trình duyệt, vào Binance Square.
> Đăng nhập bằng tài khoản đã lưu.
> Tạo bài mới, dán nội dung vừa viết.
> DỪNG LẠI trước khi bấm Publish. Chờ tôi duyệt.
> ```
> **Kết quả mong đợi:** Muse mở Binance Square, điền bài, dừng trước nút Publish.

Và đây là điểm quan trọng nhất: Muse DỪNG LẠI trước khi publish. Nó không tự ý đăng. Mình review lần cuối, sửa nếu cần, rồi mình tự bấm Publish hoặc ra lệnh cho nó bấm.

Đây là nguyên tắc mà mình luôn giữ: AI làm, người duyệt. Đặc biệt với nội dung công khai, không bao giờ để AI tự publish mà không qua mắt mình.

### 🎬 PROMPT 4 — Tạo lịch đăng bài hằng ngày

> **Mục đích:** Tự động hóa toàn bộ quy trình viết bài.
> **Conversation:** Tiếp tục.
> **Prompt:**
> ```text
> Tạo job chạy mỗi ngày lúc 8 giờ sáng.
> Bước 1: Tìm tin crypto hot nhất trong 24 giờ.
> Bước 2: Viết bài Binance Square theo format vừa rồi.
> Bước 3: Lưu bài viết và báo lại cho tôi review.
> Không tự đăng. Chờ tôi duyệt.
> ```
> **Kết quả mong đợi:** Muse tạo lịch chạy hằng ngày.

Vậy là mỗi sáng tám giờ, mình có một bài Binance Square sẵn sàng. Mình chỉ cần đọc, duyệt, bấm đăng. Tần suất đăng bài tăng mà mình không cần ngồi viết tay.

Nghĩ lại thì quy trình này áp dụng được cho bất kỳ nền tảng nội dung nào. LinkedIn, X, Medium — cứ có API hoặc giao diện web là Muse vào được. Thay đổi format trong prompt, giữ nguyên nguyên tắc: AI viết, người duyệt, người chịu trách nhiệm.

Tập sau mình sẽ tổng hợp tất cả những gì đang bắt Muse làm — để bạn thấy Token quý như thế nào.

Mình là Richard. Lập trình là cuộc sống.

---

## PART 2 — SHOT LIST / SCREEN RECORDING GUIDE

**Tổng thời lượng mục tiêu: ~6:00 (360s).**

**Cài đặt chung:** Dark mode toàn bộ; font ≥18px; ẩn bookmark bar; blur tài khoản Binance, email, session token. App Muse for Mac cài sẵn, đã đăng nhập Binance.

| # | Thời lượng | Loại | Narration tương ứng | Footage cụ thể | Ghi chú |
|---|---:|---|---|---|---|
| 1 | 12s | **[B-ROLL + TEXT]** | "Tập trước… nhiều anh em crypto quan tâm" | Hook: Montage Binance Square feed + Muse chat | Hook — tạo curiosity |
| 2 | 10s | **[DIAGRAM]** | "Binance Square là nền tảng nội dung…" | Sơ đồ: Viết bài → Tương tác → Thưởng token | Giải thích nhanh Binance Square |
| 3 | 35s | **[BROWSER]** | Prompt 1 — tìm tin crypto | Muse chat: paste prompt → kết quả 5 tin → highlight tin số 2 | Tua 4x đoạn chờ; voice-over giải thích cách Muse search web |
| 4 | 40s | **[BROWSER]** | Prompt 2 — viết bài | Paste prompt → Muse trả bài viết hoàn chỉnh → scroll xem format | Zoom tiêu đề + câu hỏi cuối bài |
| 5 | 55s | **[BROWSER]** | Prompt 3 — tự đăng bài | Muse mở browser → vào Binance Square → điền bài → DỪNG trước Publish | Cảnh quan trọng nhất — zoom nút Publish chưa bấm, giữ 3–4s |
| 6 | 15s | **[DIAGRAM]** | "AI làm, người duyệt" | Sơ đồ: Muse → Draft → Host Review → Publish | Overlay text "CHƯA BẤM — CHỜ DUYỆT" |
| 7 | 30s | **[BROWSER]** | Prompt 4 — tạo lịch hằng ngày | Paste prompt → Muse xác nhận job 8:00 sáng → screenshot lịch | Giữ screenshot lịch |
| 8 | 15s | **[DIAGRAM]** | "Áp dụng cho bất kỳ nền tảng nào" | Sơ đồ: Binance Square / LinkedIn / X / Medium → cùng workflow | Mở rộng use case |
| 9 | 15s | **[B-ROLL]** | Outro — tập sau tổng hợp | Preview: montage các tác vụ Muse → "Token quý như thế nào" → logo kênh | CTA + teaser EP10 |

**Tổng: ~227s narration + pauses + transitions + tua nhanh ≈ 6 phút.**

### Lưu ý quay

- **Blur TẤT CẢ thông tin nhạy cảm:** Tài khoản Binance, email, session token, cookie.
- **Binance Square:** Đăng nhập sẵn trước khi quay. Nếu cần 2FA, quay luôn bước đó (blur mã).
- **Cảnh 5 (DỪNG trước Publish):** Đây là cảnh quan trọng nhất — giữ 3–4 giây ở nút Publish, overlay text "CHƯA BẤM — CHỜ DUYỆT".
- **Tua đoạn chờ:** Muse chậm → tua 4–8x, narration voice-over trong lúc tua.
- Dark IDE theme, font ≥18px cho readability trên mobile.

---

## PART 3 — THUMBNAIL IMAGE PROMPTS

**Prompt 1 — "Tự Đăng Bài" (khuyên dùng):**

A cinematic photograph of floating holographic article cards being auto-published from a dark developer desk, each card has a Binance logo watermark, the developer watches from behind with arms crossed, dramatic neon orange and blue lighting, shallow depth of field, rain and city bokeh, 8k, 16:9, photorealistic, like a tech documentary. Not a screenshot, not cartoon.

**Prompt 2 — "AI Viết Bài":**

A cinematic photograph of a developer's hands hovering over a glowing keyboard with holographic Binance Square posts materializing above the screen, neon orange and cyan syntax highlighting reflecting on the desk, dark moody atmosphere with monitor glow, shallow depth of field, bokeh city lights through window, 8k, 16:9, photorealistic, like a high-end tech commercial. Not a screenshot, not cartoon.

**Prompt 3 — "Mỗi Sáng":**

A cinematic photograph of a coffee cup steaming on a dark desk at dawn, a monitor behind showing a queue of ready-to-publish articles with Binance branding, warm amber sunrise light mixing with cool monitor glow, shallow depth of field, 8k, 16:9, photorealistic, like a developer documentary. Not a screenshot, not cartoon.

---

## PART 4 — TITLES (10)

1. Muse tự viết bài Binance Square mỗi sáng — tôi chỉ cần duyệt | Lập trình là cuộc sống
2. AI tự đăng bài Binance Square hằng ngày — đây là cách tôi kiểm soát | Lập trình là cuộc sống
3. Tôi để AI viết bài crypto — nhưng KHÔNG cho nó tự publish | Lập trình là cuộc sống
4. Binance Square tự động: Muse tìm tin, viết bài, chờ tôi duyệt | Lập trình là cuộc sống
5. AI viết bài crypto mỗi ngày — nhưng nút Publish là của tôi | Lập trình là cuộc sống
6. Muse AI + Binance Square: viết bài tự động, publish thủ công | Lập trình là cuộc sống
7. Tự động hóa Binance Square bằng AI — nguyên tắc an toàn | Lập trình là cuộc sống
8. AI viết, người duyệt — cách tôi chạy Binance Square mỗi ngày | Lập trình là cuộc sống
9. Muse tìm tin, viết bài, mở Binance Square — DỪNG trước Publish | Lập trình là cuộc sống
10. Đăng bài Binance Square mỗi ngày mà không cần viết tay | Lập trình là cuộc sống

**Khuyên dùng:** Title 3 (curiosity gap + nguyên tắc an toàn) hoặc Title 5 (emotional hook — "nút Publish là của tôi"). A/B test Title 9 cho nhóm crypto-native.

---

## PART 5 — THUMBNAIL PACKAGE (3 OPTIONS)

### Option 1 — "TỰ ĐĂNG BÀI" (khuyên dùng — image Prompt 1)

**Text spec:**
- Line 1: **TỰ ĐĂNG** — `#FFFFFF` white
- Line 2: **BINANCE** — `#F0B90B` Binance yellow
- Line 3: **SQUARE** — `#F0B90B` Binance yellow
- Badge: **MỖI SÁNG** — `#00FF41` neon green, nền `#1a1a2e` viền neon

### Option 2 — "AI VIẾT NGƯỜI DUYỆT" (image Prompt 2)

**Text spec:**
- Line 1: **AI VIẾT** — `#00FF41` neon green
- Line 2: **NGƯỜI** — `#FFFFFF` white
- Line 3: **DUYỆT** — `#FF4444` neon red
- Badge: **BINANCE** — `#F0B90B` Binance yellow, nền `#1a1a2e` viền neon

### Option 3 — "KHÔNG TỰ PUBLISH" (image Prompt 3)

**Text spec:**
- Line 1: **AI VIẾT** — `#00FF41` neon green
- Line 2: **KHÔNG TỰ** — `#FFFFFF` white
- Line 3: **PUBLISH** — `#FF4444` neon red
- Badge: **BINANCE SQUARE** — `#F0B90B` Binance yellow, nền `#1a1a2e` viền neon

**Typography chung (cả 3 option):** Canvas 1280×720. Font **Anton** cho line 1–3, **JetBrains Mono** cho badge. Mỗi line cao 110–140px. Line spacing 0.85. Text block bên trái ~1/3 khung. Neon glow: duplicate layer, blur 10–12px, opacity 60–70% màu trùng chữ. Black outline 8px. KHÔNG đè text lên subject. Scan-line overlay nhẹ. Giữ bản text-free.

---

## PART 6 — YOUTUBE SEO

### Description

```text
Muse AI không chỉ chat hay tạo video. Hôm nay mình để Muse tự tìm tin crypto, viết bài Binance Square, mở trình duyệt dán bài, và tạo lịch chạy mỗi sáng.

Nguyên tắc quan trọng nhất: AI làm, người duyệt. Muse viết bài nhưng KHÔNG tự publish.

⏩ 0:00 — Binance Square là gì?
⏩ 0:20 — Muse tìm tin crypto hot
⏩ 0:55 — Viết bài theo format Binance Square
⏩ 1:35 — Muse tự đăng bài — DỪNG trước Publish
⏩ 2:30 — Nguyên tắc: AI làm, người duyệt
⏩ 2:45 — Tạo lịch đăng bài hằng ngày
⏩ 3:15 — Áp dụng cho LinkedIn, X, Medium
⏩ 3:30 — Outro

━━━━━━━━━━━━━━━━━━━━━━
🎁 NHẬN 1 TỶ TOKEN MUSE MIỄN PHÍ
━━━━━━━━━━━━━━━━━━━━━━
Check out Muse, your personal AI agent. Redeem my code in Settings within 48 hours of joining and we'll both get 1 billion Muse tokens.
👉 Code: 16NESL
👉 Đăng ký tại: https://muse.ai/join
⚠️ Bạn cần nhập mã trong vòng 48 giờ sau khi tạo tài khoản Muse!
🎥 Hướng dẫn đăng ký Muse: https://www.youtube.com/watch?v=hQzSDxDhX6s
🎥 Hướng dẫn đăng ký Muse (cách 2): https://www.youtube.com/watch?v=5B7GUlVM32g

━━━━━━━━━━━━━━━━━━━━━━
🔗 LINK HỮU ÍCH
━━━━━━━━━━━━━━━━━━━━━━
▸ Tải Muse App: https://ai.meta.com/muse/download/
▸ Binance Square: https://www.binance.com/en/square
▸ EP01 — Quản lý Facebook Page & YouTube: https://www.youtube.com/watch?v=D5NMKNz1Dmc
▸ EP02 — Điều khiển Muse từ điện thoại: https://www.youtube.com/watch?v=A4654WEvdIY
▸ EP05 — Tạo Board theo dõi kênh YouTube trên Muse: [link khi đăng]
▸ EP06 — Hướng dẫn dùng Muse Chrome Extension (Remote Current Tab): [link khi đăng]
▸ EP07 — Muse Network: Khi AI tự nói chuyện với AI: [link khi đăng]
▸ EP08 — Cài đặt Colab trên Muse: [link khi đăng]

#MuseAI #BinanceSquare #CryptoAI #LapTrinhLaCuocSong #AIMienPhi
```

### Tags (paste vào YouTube Studio)

```
Muse AI, Binance Square, AI tự đăng bài, Binance Square tự động, AI viết bài crypto, Muse Binance, AI content creator, tự động hóa nội dung, lập trình là cuộc sống, Muse AI agent, Meta Muse, AI miễn phí
```

### Hashtags (3 hiển thị trên tiêu đề)

```
#MuseAI #BinanceSquare #CryptoAI
```

### Pinned Comment (ghim lên đầu)

```
📌 Mã giới thiệu Muse: 16NESL
👉 Đăng ký: https://muse.ai/join
⏰ Nhập mã trong Cài đặt → Quy đổi mã lời mời, trong vòng 48 giờ → cả hai được 1 TỶ token!

Bạn sẽ để AI đăng bài cho nền tảng nào? Comment chia sẻ nhé 👇
```
