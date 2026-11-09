# EP02 — Điều Khiển Muse Từ Điện Thoại: 1 Phone, 2 Kênh Remote

> **Trạng thái:** ✅ Đã đăng
> **Ngày đăng:** 2026-11-09
> **Title đã dùng:** 1 điện thoại điều khiển Muse bằng 2 kênh | Lập trình là cuộc sống
> **URL:** https://www.youtube.com/watch?v=A4654WEvdIY
> **Kênh:** [@laptrinhlacuocsong](https://youtube.com/@laptrinhlacuocsong)
> **Thumbnail:** thumbnail-muse-with-text.jpg

---

## PART 1 — SCRIPT

AI agent mất ý nghĩa nếu nó chỉ làm việc khi bạn ngồi trước laptop.

Mình dùng Muse mỗi ngày. Nhưng không phải lúc nào cũng ngồi trước Mac. Vấn đề là làm sao giao việc cho Muse khi mình đang ở chỗ khác, chỉ có điện thoại.

Câu trả lời: hai kênh. Kênh 1 là Muse App trên điện thoại. Kênh 2 là WhatsApp. Cùng một chiếc phone, hai đường vào Muse.

📊 **[DIAGRAM — `assets/diagram-remote-2-channels.html`]**
> Animated diagram: Điện thoại ở giữa, bên trái nối với Muse App → Mac A (Tài khoản A), bên phải nối với WhatsApp → Mac B (Tài khoản B). Data dots chạy theo đường nối, thể hiện 2 task chạy song song.

Nhưng trước hết, cần setup một lần trên Mac.

### PHẦN 1 — SETUP TRÊN MAC

📹 **Video:** `01_setup_app.mov` (1:59)

Mình mở Muse App trên Mac và cấu hình account. Bước này chỉ làm một lần. Sau khi setup xong, mọi thứ remote được từ điện thoại hoặc WhatsApp mà không cần chạm vào Mac nữa.

Setup gồm: đăng nhập tài khoản, kết nối các tool cần thiết, và đảm bảo Muse có quyền truy cập đúng. Không có gì phức tạp, nhưng phải làm đúng ngay từ đầu.

Xong. Mac đóng vai trò nền. Từ giờ mình chỉ cần điện thoại.

### PHẦN 2 — REMOTE QUA MUSE APP TRÊN ĐIỆN THOẠI

📹 **Video:** `02_remote_by_app_mobile_muse_trimmed.mp4` (0:59)

Mở Muse App trên iPhone. Giao một task thật.

#### 🎬 PROMPT 1 — Giao task qua Muse App

> **Mục đích:** Tạo một task có đầu ra rõ ràng, giao từ điện thoại.
> **Conversation:** Mới trên Muse mobile app.
> **Prompt:**
> ```text
> Theo dõi tin mới về Muse Spark trong hôm nay.
> Ưu tiên nguồn chính thức của Meta.
> Lập plan trước, chưa bắt đầu tìm.
> Kết quả cuối gồm 5 ý chính, link nguồn và một draft Facebook.
> Không publish hoặc gửi draft cho bất kỳ ai.
> ```
> **Kết quả mong đợi:** Muse trả plan và chờ duyệt.

Muse trả plan. Mình kiểm tra phạm vi và nhấn approve.

Muse bắt đầu chạy. Mình khóa điện thoại và rời app.

Task không chạy trên chiếc điện thoại trong túi. Muse dùng môi trường riêng của nó. Tắt màn hình không làm mất task. Điện thoại chỉ là remote control, không phải worker.

Đây là điểm quan trọng nhất: phone gửi lệnh, server Muse chạy task. Hai thứ hoàn toàn tách biệt.

### PHẦN 3 — REMOTE QUA WHATSAPP

📹 **Video:** `03_remote_by_what_apps.mov` (3:26)

Muse App là kênh chính. Nhưng có một kênh thứ hai: WhatsApp.

Mình mở WhatsApp trên điện thoại, gửi tin nhắn cho Muse. Task khác hoàn toàn.

#### 🎬 PROMPT 2 — Giao task qua WhatsApp

> **Mục đích:** Giao task bằng kênh khác, chứng minh hai đường vào cùng một Muse.
> **Conversation:** Chat mới với Muse trên WhatsApp.
> **Prompt:**
> ```text
> Tổng hợp changelog của Muse App tuần này.
> Liệt kê tính năng mới, bug fix và breaking change nếu có.
> Lập plan trước, chưa bắt đầu.
> ```
> **Kết quả mong đợi:** Muse trả plan và chờ duyệt.

WhatsApp tiện ở chỗ: bạn không cần mở app riêng. Ai cũng có WhatsApp trên điện thoại. Nhắn một câu, Muse nhận và chạy.

Nhưng WhatsApp có giới hạn. Màn hình chat không phù hợp để review chi tiết. Một link sai trông vẫn rất ngoan khi nằm giữa sáu dòng chữ.

#### 🎬 PROMPT 3 — Kiểm tra tiến độ trên WhatsApp

> **Mục đích:** Xác nhận task chạy đúng và context được giữ.
> **Conversation:** Tiếp tục chat WhatsApp với Muse.
> **Prompt:**
> ```text
> Cho tôi trạng thái task changelog đang chạy.
> Nếu đã xong, gửi bản tóm tắt để tôi review.
> ```
> **Kết quả mong đợi:** Muse trả đúng tiến độ task changelog.

Nên quy tắc của mình là: dùng điện thoại hoặc WhatsApp để giao việc và theo dõi. Review kỹ thì quay về màn hình lớn.

Approve nhanh rất tiện. Approve nhầm còn nhanh hơn. Khi bạn chuyển qua lại giữa Muse App và WhatsApp, nhầm ngữ cảnh là chuyện có thể xảy ra. Luôn kiểm tra mình đang ở conversation nào trước khi nhấn approve.

### OUTRO

Điều đáng giá nhất không phải điều khiển AI từ xa. Đó là biến một chiếc điện thoại thành remote cho mọi workflow, bằng cách chia kênh.

Muse App cho task chính. WhatsApp cho task nhanh. Ngoài ra, nếu bạn dùng Telegram, cũng có thể kết nối qua custom skill — mình sẽ nói thêm ở video khác. Điện thoại là remote, máy tính là nơi review. Quyền cuối cùng vẫn thuộc về mình.

Prompt nằm trong phần mô tả. Comment setup bạn đang dùng để remote Muse.

Tập sau, mình dùng Muse để dựng short video tin tức mỗi ngày. Mình là Richard. Lập trình là cuộc sống.

---

## PART 2 — SHOT LIST / SCREEN RECORDING GUIDE

**Tổng thời lượng mục tiêu: 6:00–7:00 (360–420 giây).**

| # | Video source | Thời lượng | Loại | Narration | Post-production |
|---|---|---:|---|---|---|
| 1 | — | 12s | **[TEXT SLIDE]** | "AI agent mất ý nghĩa…" | Hook text + background music |
| 2 | `diagram-remote-2-channels.html` | 12s | **[DIAGRAM]** | "Hai kênh: Muse App và WhatsApp…" | Animated diagram: Phone → Muse App → Mac A / Phone → WhatsApp → Mac B |
| 3 | `01_setup_app.mov` | 30s | **[MAC SCREEN]** | "Mình mở Muse App trên Mac…" | Tua nhanh phần loading 6-8x, text overlay "SETUP MỘT LẦN" |
| 4 | `01_setup_app.mov` | 40s | **[MAC SCREEN]** | "Setup gồm: đăng nhập…" | Highlight các bước setup, zoom vào phần quan trọng |
| 5 | — | 10s | **[DIAGRAM]** | "Mac đóng vai trò nền…" | Diagram: Phone → Muse Server ← Mac |
| 6 | `02_remote…trimmed.mp4` | 25s | **[MOBILE]** | "Mở Muse App trên iPhone…" | Paste Prompt 1, thấy Muse trả plan |
| 7 | `02_remote…trimmed.mp4` | 20s | **[MOBILE]** | "Muse trả plan…" | Scroll plan, approve |
| 8 | `02_remote…trimmed.mp4` | 14s | **[MOBILE]** | "Muse bắt đầu chạy…" | Khóa màn hình, text "PHONE = REMOTE" |
| 9 | — | 12s | **[DIAGRAM]** | "Phone gửi lệnh, server chạy…" | Diagram: Phone → Server → Task running |
| 10 | `03_remote…apps.mov` | 30s | **[MOBILE]** | "Mở WhatsApp trên điện thoại…" | Paste Prompt 2, Muse nhận task |
| 11 | `03_remote…apps.mov` | 25s | **[MOBILE]** | "WhatsApp tiện ở chỗ…" | Muse trả plan, chờ duyệt |
| 12 | `03_remote…apps.mov` | 30s | **[MOBILE]** | "Nhưng WhatsApp có giới hạn…" | Zoom text nhỏ, overlay "TRACK ≠ REVIEW" |
| 13 | `03_remote…apps.mov` | 40s | **[MOBILE]** | "Kiểm tra tiến độ…" | Prompt 3, xem kết quả, highlight context |
| 14 | `03_remote…apps.mov` | 40s | **[MOBILE]** | "Approve nhanh rất tiện…" | Cảnh báo nhầm ngữ cảnh, text overlay |
| 15 | — | 15s | **[DIAGRAM]** | "Muse App cho task chính…" | Recap: Phone → 2 kênh (Muse App + WhatsApp) → Muse Server |
| 16 | — | 15s | **[TEXT SLIDE]** | Outro + preview EP03 | CTA + EP03 teaser |

**Tổng: ~358 giây ≈ 6:00.** Có thể kéo dài bằng cách giữ footage lâu hơn ở shot 2-3, 9-13.

### Phân bổ footage

| Video | Tổng footage | Dùng trong shots | Thời gian sử dụng |
|---|---|---|---|
| `01_setup_app.mov` (1:59) | 119s | #3, #4 | ~70s (tua nhanh phần còn lại) |
| `02_remote…trimmed.mp4` (0:59) | 59s | #6, #7, #8 | ~59s (dùng hết) |
| `03_remote…apps.mov` (3:26) | 206s | #10, #11, #12, #13, #14 | ~165s (chọn lọc) |
| Diagram/Slide (post-production) | — | #1, #2, #5, #9, #15, #16 | ~76s |

---

## PART 3 — THUMBNAIL IMAGE PROMPTS

1. A cinematic photograph of a Vietnamese developer holding one smartphone that connects to two glowing Mac laptops on separate desks, dark moody lighting, monitor glow illuminating the scene, code visible on screens with syntax highlighting in green and cyan on dark background, shallow depth of field, bokeh city lights through window, 8k, 16:9, photorealistic, like a high-end tech commercial or developer documentary. Not a screenshot, not a tutorial, not cartoon.
2. A cinematic photograph of a smartphone screen split between a messaging app and an AI agent app controlling two different workstations in a dark room, dark moody lighting, neon syntax highlighting in green and cyan, shallow depth of field, rain and city bokeh, film grain, 8k, 16:9, photorealistic, like a developer documentary. Not a screenshot, not a tutorial, not cartoon.
3. A cinematic photograph of one phone in the foreground with two luminous AI task threads flowing to two separate Mac laptops on a dark developer desk, dark moody lighting, monitor glow illuminating the scene, code visible with green and cyan syntax highlighting, shallow depth of field, bokeh city lights, 8k, 16:9, photorealistic, like a high-end tech commercial. Not a screenshot, not a tutorial, not cartoon.

---

## PART 4 — TITLES (10)

1. 1 điện thoại điều khiển Muse bằng 2 kênh | Lập trình là cuộc sống
2. Tôi remote Muse từ điện thoại thế nào? | Lập trình là cuộc sống
3. Muse App + WhatsApp = remote mọi task | Lập trình là cuộc sống
4. Giao việc Muse mà không cần ngồi trước Mac | Lập trình là cuộc sống
5. Tôi thử quản lý AI agent từ 1 chiếc điện thoại | Lập trình là cuộc sống
6. Chia kênh — cách remote Muse từ xa | Lập trình là cuộc sống
7. AI chạy trên server, mình đứng ở quán cafe | Lập trình là cuộc sống
8. Điện thoại không phải nơi review — nhưng là remote tốt nhất | Lập trình là cuộc sống
9. Setup 1 lần, remote Muse mãi mãi | Lập trình là cuộc sống
10. 2 kênh, 1 phone — setup remote Muse thật | Lập trình là cuộc sống

**Khuyên dùng:** Title 1.

---

## PART 5 — THUMBNAIL PACKAGE

### Option 1 — 1 PHONE / 2 KÊNH

**Image prompt:** A cinematic photograph, a developer hand holding one smartphone with two glowing AI task threads extending to two Mac laptops in a dark room, dramatic neon green and cyan lighting, exaggerated code and floating task cards, dark city bokeh, extreme contrast, subject on the right leaving dark space on the left for text, 8k, 16:9. Photorealistic, not cartoon or illustration.

**Text:** `1 PHONE` trắng / `2 KÊNH` xanh `#00FF41`.

### Option 2 — REMOTE / MỌI TASK

**Image prompt:** A cinematic photograph, a smartphone in the foreground as a glowing remote controller with two Mac workstations illuminated in the dark background, dramatic neon green and purple rim lighting, floating task status indicators, deep shadows, empty dark space on the left, 8k, 16:9. Photorealistic, not cartoon or illustration.

**Text:** `REMOTE` trắng / `MỌI TASK` xanh `#00FF41`.

### Option 3 — CHIA KÊNH

**Image prompt:** A cinematic photograph, one phone screen split between a messaging app icon and an AI app icon with two separate light beams connecting to two Macs across a dark developer desk, dramatic neon green and cyan lighting, floating code elements, extreme contrast, key visuals on the right leaving text space on the left, 8k, 16:9. Photorealistic, not cartoon or illustration.

**Text:** `CHIA KÊNH` trắng / `REMOTE MUSE` xanh `#00FF41` / badge `MUSE APP + WHATSAPP` trắng.

**Typography chung:** Canvas 1280×720. Anton cho hook, JetBrains Mono cho badge. Mỗi line cao 110–140px, spacing 0.85. Text chiếm một phần ba bên trái. Neon blur 10px, opacity 65%, black stroke 8px. Typeset bằng Canva và lưu bản sạch không chữ.

---

## PART 6 — YOUTUBE SEO

### Description

```text
Setup Muse một lần trên Mac, rồi remote mọi thứ từ điện thoại. Hai kênh: Muse App và WhatsApp. Cùng một phone, hai đường vào Muse.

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

⏩ 0:00 — Vì sao cần remote Muse
⏩ 0:12 — Setup Muse App trên Mac (một lần)
⏩ 1:22 — Remote qua Muse App trên iPhone
⏩ 2:21 — Remote qua WhatsApp
⏩ 4:10 — Track ≠ Review: khi nào dùng phone, khi nào dùng Mac
⏩ 5:15 — Cẩn thận nhầm ngữ cảnh
⏩ 5:45 — Recap: Phone là remote, Mac là nơi review

#MuseAI #AIAgent #RemoteWork
```

### Tags

`Muse AI mobile, Muse remote phone, Muse WhatsApp, Muse Telegram, AI agent remote, điều khiển AI từ điện thoại, Muse Mac setup, remote AI workflow, Muse Messenger, lập trình là cuộc sống`

### Pinned Comment

```text
Setup: Muse App trên Mac (một lần) → remote qua Muse App hoặc WhatsApp trên điện thoại.
💡 Telegram cũng kết nối được qua custom skill — comment nếu muốn mình làm tutorial riêng!
🎥 Chưa có Muse? Xem hướng dẫn đăng ký: https://www.youtube.com/watch?v=hQzSDxDhX6s
🎥 Cách 2: https://www.youtube.com/watch?v=5B7GUlVM32g

Bạn đang remote Muse bằng cách nào? 👇
```
