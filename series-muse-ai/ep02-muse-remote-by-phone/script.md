# EP02 — Điều Khiển Muse Từ Điện Thoại: 1 Chiếc Phone, 2 Máy Tính, 2 Tài Khoản

---

## PART 1 — SCRIPT

AI agent mất ý nghĩa nếu nó chỉ làm việc khi bạn ngồi trước laptop.

Mình có hai máy Mac, mỗi máy chạy một tài khoản Muse khác nhau. Nhưng chỉ có một chiếc điện thoại. Vấn đề là làm sao remote cả hai máy từ cùng một nơi.

Câu trả lời: hai kênh. Tài khoản Muse A mình dùng qua app Muse trên điện thoại. Tài khoản Muse B mình dùng qua WhatsApp. Cùng một chiếc phone, hai đường vào hai máy khác nhau.

Mình bắt đầu với máy A. Mở app Muse trên điện thoại, đăng nhập tài khoản A. Task rất thực tế: theo dõi một chủ đề, tóm tắt nguồn và chuẩn bị draft. Chưa gửi cho ai.

### 🎬 PROMPT 1 — Giao task cho máy A qua Muse App

> **Mục đích:** Tạo một task có đầu ra rõ ràng trên tài khoản A.
> **Conversation:** Mới trên Muse mobile app (tài khoản A).
> **Prompt:**
> ```text
> Theo dõi tin mới về Muse Spark trong hôm nay.
> Ưu tiên nguồn chính thức của Meta.
> Lập plan trước, chưa bắt đầu tìm.
> Kết quả cuối gồm 5 ý chính, link nguồn và một draft Facebook.
> Không publish hoặc gửi draft cho bất kỳ ai.
> ```
> **Kết quả mong đợi:** Muse trả plan và chờ duyệt.

Plan có ba bước: tìm nguồn, lọc thay đổi đáng chú ý, rồi viết draft. Mình kiểm tra lại phạm vi và nhấn approve.

Muse bắt đầu chạy. Mình khóa điện thoại và rời app.

Task không chạy trên chiếc điện thoại trong túi. Muse dùng môi trường riêng của nó và giữ conversation trên tài khoản A. Tắt màn hình không làm mất task.

Bây giờ mình chuyển sang máy B. Không mở app Muse, mà mở WhatsApp. Tài khoản Muse B đã liên kết với WhatsApp từ trước.

### 🎬 PROMPT 2 — Giao task cho máy B qua WhatsApp

> **Mục đích:** Giao task cho tài khoản B bằng kênh khác trên cùng điện thoại.
> **Conversation:** Chat mới với Muse trên WhatsApp (tài khoản B).
> **Prompt:**
> ```text
> Tổng hợp changelog của Muse App tuần này.
> Liệt kê tính năng mới, bug fix và breaking change nếu có.
> Lập plan trước, chưa bắt đầu.
> ```
> **Kết quả mong đợi:** Muse B trả plan và chờ duyệt.

Hai task, hai tài khoản, hai máy. Nhưng mình vẫn đứng ở cùng một chỗ với cùng một chiếc điện thoại.

Điểm quan trọng: Muse App và WhatsApp không biết nhau. Tài khoản A không thấy task của tài khoản B. Đây là hai workspace hoàn toàn tách biệt, chỉ chung một thiết bị điều khiển.

Mình quay lại Muse App để kiểm tra task đầu tiên.

### 🎬 PROMPT 3 — Kiểm tra tiến độ task A qua Muse App

> **Mục đích:** Xác nhận task A vẫn chạy và context được giữ.
> **Conversation:** Mở đúng conversation đã tạo ở Prompt 1 trên Muse App.
> **Prompt:**
> ```text
> Tóm tắt tiến độ hiện tại trong 3 dòng.
> Nêu rõ phần đã làm, phần chưa làm và hành động nào đang chờ tôi duyệt.
> Không thực hiện thêm hành động.
> ```
> **Kết quả mong đợi:** Muse A mô tả đúng task Muse Spark và trạng thái hiện tại.

Rồi mở WhatsApp kiểm tra task B.

### 🎬 PROMPT 4 — Kiểm tra tiến độ task B qua WhatsApp

> **Mục đích:** Xác nhận task B cũng chạy song song, context riêng biệt.
> **Conversation:** Tiếp tục chat WhatsApp với Muse B.
> **Prompt:**
> ```text
> Cho tôi trạng thái task changelog đang chạy.
> Nếu đã xong, gửi bản tóm tắt để tôi review.
> ```
> **Kết quả mong đợi:** Muse B trả đúng tiến độ task changelog, không lẫn với task Muse Spark của tài khoản A.

Hai kết quả, hai ngữ cảnh, không lẫn vào nhau.

WhatsApp tiện, nhưng màn hình nhỏ không phù hợp để review mọi thứ. Một link sai trông vẫn rất ngoan khi nằm giữa sáu dòng chữ.

Mình dùng điện thoại để giao việc và theo dõi. Review kỹ thì quay về màn hình lớn.

Draft của task A đã xong. Mình mở Mac A, đối chiếu với nguồn. Một ý diễn giải rộng hơn nội dung gốc. Mình quay lại điện thoại, yêu cầu sửa đúng phần đó.

### 🎬 PROMPT 5 — Sửa có phạm vi trên Muse App

> **Mục đích:** Chứng minh context được giữ và giới hạn thay đổi.
> **Conversation:** Tiếp tục conversation task A trên Muse App.
> **Prompt:**
> ```text
> Sửa riêng ý thứ 3 để bám sát nguồn chính thức.
> Không thay tiêu đề, các ý còn lại hoặc CTA.
> Trả lại đoạn trước và sau khi sửa để tôi so sánh.
> ```
> **Kết quả mong đợi:** Muse A chỉ thay đúng đoạn được yêu cầu.

Approve nhanh rất tiện. Approve nhầm còn nhanh hơn. Đặc biệt khi bạn đang chuyển qua lại giữa hai tài khoản trên cùng một điện thoại, nhầm ngữ cảnh là chuyện có thể xảy ra.

Mình mở lại Mac A, đối chiếu bản sửa với nguồn, rồi lưu draft. Sang Mac B kiểm tra changelog. Không có publish trong tập này.

Điều đáng giá nhất không phải điều khiển AI từ xa. Đó là một chiếc điện thoại trở thành remote cho mọi workstation mình có, bằng cách chia kênh.

Muse App cho tài khoản chính. WhatsApp cho tài khoản còn lại. Điện thoại là remote, máy tính là nơi review. Quyền cuối cùng vẫn thuộc về mình.

Prompt nằm trong phần mô tả. Comment setup bạn đang dùng để remote Muse.

Tập sau, mình dùng Muse Spark build một app nhỏ và kiểm tra xem "vibe coding" có thật sự tiết kiệm thời gian. Mình là Richard. Lập trình là cuộc sống.

---

## PART 2 — SHOT LIST / SCREEN RECORDING GUIDE

**Tổng thời lượng mục tiêu: 7:30 (450 giây).**

| # | Thời lượng | Loại | Narration | Footage cụ thể |
|---|---:|---|---|---|
| 1 | 15s | **[B-ROLL]** | "AI agent mất ý nghĩa…" | Mac hiện nút Allow, host rời bàn, điện thoại rung. |
| 2 | 22s | **[DIAGRAM]** | "Hai máy Mac… hai kênh" | Diagram: Phone → Muse App → Mac A (tài khoản A); Phone → WhatsApp → Mac B (tài khoản B). |
| 3 | 28s | **[MOBILE]** | "Mình bắt đầu với máy A…" | Mở Muse App trên điện thoại, đăng nhập tài khoản A, tạo conversation, paste Prompt 1. |
| 4 | 30s | **[MOBILE]** | "Plan có ba bước…" | Scroll plan, highlight scope và nút approve. |
| 5 | 20s | **[MOBILE + B-ROLL]** | "Muse bắt đầu chạy…" | Khóa màn hình, bỏ điện thoại vào túi; processing tua 8x. |
| 6 | 18s | **[DIAGRAM]** | "Task không chạy trên điện thoại…" | Phone chỉ là remote; task chạy trên Muse environment (tài khoản A). |
| 7 | 30s | **[MOBILE]** | "Bây giờ chuyển sang máy B…" | Trên cùng điện thoại, mở WhatsApp, gửi Prompt 2 cho Muse B. |
| 8 | 22s | **[DIAGRAM]** | "Hai task, hai tài khoản…" | Split diagram: Muse App (task A running) + WhatsApp (task B running), cùng 1 phone icon ở giữa. |
| 9 | 30s | **[MOBILE]** | "Mình quay lại Muse App…" | Mở Muse App, vào conversation cũ, nhập Prompt 3, thấy tiến độ task A. |
| 10 | 25s | **[MOBILE]** | "Rồi mở WhatsApp…" | Chuyển sang WhatsApp, nhập Prompt 4, thấy tiến độ task B riêng biệt. |
| 11 | 22s | **[MOBILE]** | "WhatsApp tiện…" | Zoom link nguồn trên màn hình nhỏ; overlay "TRACK ≠ REVIEW". |
| 12 | 35s | **[BROWSER]** | "Draft task A đã xong…" | Mac A mở nguồn chính thức cạnh draft, highlight chỗ diễn giải rộng. |
| 13 | 28s | **[MOBILE]** | "Mình quay lại điện thoại…" | Mở Muse App, paste Prompt 5, Muse A trả before/after. |
| 14 | 25s | **[DIAGRAM]** | "Approve nhanh…" | Cảnh báo nhầm ngữ cảnh khi chuyển giữa 2 tài khoản; human checkpoint. |
| 15 | 35s | **[BROWSER]** | "Mình mở lại Mac A…" | Đối chiếu nguồn trên Mac A, lưu draft. Chuyển sang Mac B kiểm tra changelog. |
| 16 | 25s | **[B-ROLL]** | "Điều đáng giá nhất…" | Đi bộ với điện thoại, 2 Mac ở 2 bàn, cả hai task hoàn tất. |
| 17 | 20s | **[DIAGRAM]** | "Muse App cho tài khoản chính…" | Recap diagram: Phone (remote) → 2 kênh → 2 Mac. |
| 18 | 10s | **[BROWSER]** | Outro | Preview EP03: terminal, Muse Spark plan và app chạy. |

**Tổng: ~450 giây = 7:30.**

**Lưu ý quay:** Dùng 2 tài khoản Muse thật — tài khoản A đăng nhập Muse App trên điện thoại, tài khoản B liên kết WhatsApp. Che số điện thoại, email, avatar và notification riêng. Giữ thời gian chờ thật tối đa ba giây rồi tua 6–10x. Khi chuyển giữa Muse App và WhatsApp trên điện thoại, quay rõ cử chỉ swipe để viewer thấy đây là cùng 1 device. Nếu tính năng WhatsApp chưa có trên account, không giả lập; quay màn hình trạng thái thật và nói rõ giới hạn rollout.

---

## PART 3 — THUMBNAIL IMAGE PROMPTS

1. A cinematic photograph of a Vietnamese developer holding one smartphone that connects to two glowing Mac laptops on separate desks, dark moody lighting, monitor glow illuminating the scene, code visible on screens with syntax highlighting in green and cyan on dark background, shallow depth of field, bokeh city lights through window, 8k, 16:9, photorealistic, like a high-end tech commercial or developer documentary. Not a screenshot, not a tutorial, not cartoon.
2. A cinematic photograph of a smartphone screen split between a messaging app and an AI agent app controlling two different workstations in a dark room, dark moody lighting, neon syntax highlighting in green and cyan, shallow depth of field, rain and city bokeh, film grain, 8k, 16:9, photorealistic, like a developer documentary. Not a screenshot, not a tutorial, not cartoon.
3. A cinematic photograph of one phone in the foreground with two luminous AI task threads flowing to two separate Mac laptops on a dark developer desk, dark moody lighting, monitor glow illuminating the scene, code visible with green and cyan syntax highlighting, shallow depth of field, bokeh city lights, 8k, 16:9, photorealistic, like a high-end tech commercial. Not a screenshot, not a tutorial, not cartoon.

---

## PART 4 — TITLES (10)

1. 1 điện thoại điều khiển 2 máy tính bằng Muse | Lập trình là cuộc sống
2. Tôi remote 2 Mac từ 1 chiếc phone thế nào? | Lập trình là cuộc sống
3. 2 tài khoản Muse, 2 kênh, 1 điện thoại | Lập trình là cuộc sống
4. Muse App + WhatsApp = remote mọi workstation | Lập trình là cuộc sống
5. Giao việc 2 máy tính mà không rời ghế cafe | Lập trình là cuộc sống
6. Tôi thử quản lý 2 AI agent từ 1 chiếc điện thoại | Lập trình là cuộc sống
7. Chia kênh — cách remote nhiều Muse cùng lúc | Lập trình là cuộc sống
8. AI chạy trên 2 máy, mình đứng ở giữa | Lập trình là cuộc sống
9. Điện thoại không phải nơi review — nhưng là remote tốt nhất | Lập trình là cuộc sống
10. 2 Mac, 2 Muse, 1 phone — setup remote thật | Lập trình là cuộc sống

**Khuyên dùng:** Title 1.

---

## PART 5 — THUMBNAIL PACKAGE

### Option 1 — 1 PHONE / 2 MÁY

**Image prompt:** A cinematic photograph, a developer hand holding one smartphone with two glowing AI task threads extending to two Mac laptops in a dark room, dramatic neon green and cyan lighting, exaggerated code and floating task cards, dark city bokeh, extreme contrast, subject on the right leaving dark space on the left for text, 8k, 16:9. Photorealistic, not cartoon or illustration.

**Text:** `1 PHONE` trắng / `2 MÁY` xanh `#00FF41`.

### Option 2 — REMOTE / MỌI MÁY

**Image prompt:** A cinematic photograph, a smartphone in the foreground as a glowing remote controller with two Mac workstations illuminated in the dark background, dramatic neon green and purple rim lighting, floating task status indicators, deep shadows, empty dark space on the left, 8k, 16:9. Photorealistic, not cartoon or illustration.

**Text:** `REMOTE` trắng / `MỌI MÁY` xanh `#00FF41`.

### Option 3 — CHIA KÊNH

**Image prompt:** A cinematic photograph, one phone screen split between a messaging app icon and an AI app icon with two separate light beams connecting to two Macs across a dark developer desk, dramatic neon green and cyan lighting, floating code elements, extreme contrast, key visuals on the right leaving text space on the left, 8k, 16:9. Photorealistic, not cartoon or illustration.

**Text:** `CHIA KÊNH` trắng / `REMOTE 2 MAC` xanh `#00FF41` / badge `MUSE APP + WHATSAPP` trắng.

**Typography chung:** Canvas 1280×720. Anton cho hook, JetBrains Mono cho badge. Mỗi line cao 110–140px, spacing 0.85. Text chiếm một phần ba bên trái. Neon blur 10px, opacity 65%, black stroke 8px. Typeset bằng Canva và lưu bản sạch không chữ.

---

## PART 6 — YOUTUBE SEO

### Description

```text
Mình có 2 Mac, 2 tài khoản Muse, nhưng chỉ 1 điện thoại. Cách chia kênh: Muse App cho tài khoản A, WhatsApp cho tài khoản B. Một chiếc phone remote cả hai máy.

⏩ 0:00 — Vì sao 1 phone cần remote 2 máy
⏩ 0:37 — Setup: 2 tài khoản, 2 kênh
⏩ 1:07 — Giao task A qua Muse App
⏩ 1:55 — Giao task B qua WhatsApp
⏩ 2:45 — Kiểm tra tiến độ cả hai task
⏩ 3:42 — Vì sao không nên review trên màn hình nhỏ
⏩ 4:29 — Sửa draft trên Muse App
⏩ 5:22 — Cẩn thận nhầm ngữ cảnh
⏩ 5:57 — Kiểm chứng trên cả hai Mac
⏩ 6:52 — Điện thoại là remote, máy tính là nơi review

#MuseAI #AIAgent #RemoteWork
```

### Tags

`Muse AI mobile, Muse remote phone, Muse WhatsApp, AI agent remote, 2 tài khoản Muse, điều khiển AI từ điện thoại, Muse Mac, multi workstation AI, AI workflow, lập trình là cuộc sống`

### Pinned Comment

```text
Setup: Muse App trên phone → tài khoản A (Mac A). WhatsApp trên phone → tài khoản B (Mac B). Một chiếc điện thoại, hai đường vào.

Bạn đang remote Muse bằng cách nào? 👇
```
