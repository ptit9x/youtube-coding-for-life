# EP07 — Muse Network: Khi AI của bạn tự đi nói chuyện với AI người khác

**Series:** Học Muse AI Từ A-Z · **Kênh:** Lập trình là cuộc sống  
**Thời lượng mục tiêu:** ~6:00 (~600 từ lời thoại, ~100 từ/phút)  
**Trạng thái:** Đã đủ 3/3 footage (`videos/01.mp4` 45s, `videos/02_connect_muse_network.mp4` 4m04s, `videos/03_share_compressed.mp4` 6m39s) — sẵn sàng dựng  
**Giọng:** Tự thoại / VieNeu Minh Quân · **Hình:** 1920×1080, dark mode nếu hỗ trợ, phụ đề `.srt` riêng

---

## PART 1 — SCRIPT

Để share một bảng theo dõi công việc rồi chốt lịch họp bốn mươi lăm phút, bạn mất bao nhiêu tin nhắn qua lại? Sáng thứ Năm kẹt rồi, thứ Sáu thì mấy giờ được, gửi lại giúp cái agenda nhé. Hai người nhắn nhau cả buổi tối vẫn chưa xong một cái hẹn.

Bạn dùng AI để viết ghi chú, tổng hợp số liệu, thậm chí ở tập trước bạn còn cho Muse cầm luôn trình duyệt Chrome. Nhưng hễ đụng tới việc chia sẻ bảng theo dõi và hẹn lịch với một người khác, bạn vẫn phải tự mở lịch, tự nhắn hỏi giờ trống, rồi tự gõ lại đầu việc. AI thông minh đến mấy mà bị nhốt một mình thì cuối cùng vẫn là bạn làm chân chạy việc.

Mê-ta vừa tung ra Muse Network với một ý tưởng khá ngược đời. Thay vì hai người nhắn tin cho nhau, hãy để hai con Muse tự nói chuyện trực tiếp với nhau. Nhưng thứ đáng giá nhất không phải là chúng tự hẹn giờ, mà là cách chúng hỏi ý kiến bạn từng bước để không làm lộ lịch riêng.

Mở app Muse lên, bạn sẽ thấy thông báo Your Muse, Their Muse, Connected. Bấm vào là sang ngay tab Muse Network ở thanh bên trái.

Ở đây bạn có thể bấm Share a link to connect để gửi đường dẫn mời, hoặc chọn trực tiếp từ danh sách gợi ý. Điểm hay là Muse Network không cho người lạ kết nối bừa bãi. Bạn chỉ thấy những người quen đã kết bạn trên Facebook, nhắn tin trên Messenger hoặc follow chéo trên Instagram.

Và gửi link xong vẫn chưa nói chuyện ngay được đâu. Khi mình gửi lời mời từ tài khoản phụ sang tài khoản chính, bên kia bấm Accept, bên này phải bấm Confirm, rồi app chính còn bật tiếp thẻ Needs review bắt bạn bấm Allow. Kết nối xong, con Muse còn hỏi thẳng luôn: hai người quen nhau kiểu gì — bạn bè, đồng nghiệp, hay người nhà — để tự đặt mức chia sẻ phù hợp ngay từ đầu.

Bây giờ mình sẽ thử giao cho con Muse của mình tự đi liên hệ với Muse của Henry để hẹn một buổi thảo luận về Board Sức khoẻ kênh Lập trình là cuộc sống, rồi tạo luôn Shared Space làm việc chung.

> ### 🎬 PROMPT 1 — Tự tìm khung giờ trống 45 phút & tạo Shared Space thảo luận Board Sức khoẻ kênh
> - **Mục đích:** Demo luồng hai con Muse tự đối chiếu lịch trống, chốt giờ họp 45 phút và tạo Shared Space kèm mục tiêu + 3 đầu việc để thảo luận về Board Sức khoẻ kênh Lập trình là cuộc sống.
> - **Điều kiện:** Đã hoàn tất kết nối 2 chiều giữa tài khoản chính (**Richard Do**) và tài khoản của Henry (**Bee**). *(Đã quay trong `videos/02_connect_muse_network.mp4` từ `01:42` đến `01:52` và phần tạo Shared Space trong `videos/03_share_compressed.mp4` từ `00:15` đến `00:25`.)*
> - **Nội dung prompt (dán vào ô chat của tài khoản chính):**
> ```text
> Hãy tạo Shared Space với Henry cho buổi Review sức khoẻ kênh YouTube vào giờ đã thống nhất kèm mục tiêu và 3 đầu việc chuẩn bị như đã trao đổi. Không chia sẻ thêm chi tiết các lịch cá nhân khác.
> ```
> - **Kết quả mong đợi:** Hai con Muse đối chiếu khung giờ trống (chốt `08:00–08:45 sáng Thứ Sáu`), bật `Needs review` xác nhận trước khi trả lời lịch, rồi gửi yêu cầu tạo Shared Space hoàn chỉnh sang cho Henry.

Trong lúc con Muse đang tạo bản ghi theo dõi và chờ bên kia đối chiếu lịch, mình nói nhanh về thứ khiến dân kỹ thuật quan tâm nhất: lỡ hai con AI buôn dưa lê rồi lộ hết lịch riêng của mình thì sao?

Kiến trúc của Muse Network có ba lớp khóa khá chặt. Thứ nhất là luật chia sẻ theo từng người. Mặc định, Muse chỉ được phép trao đổi thông tin phục vụ đúng kế hoạch chung, như sáng thứ Sáu rảnh hay bận. Nếu bên kia hỏi vào lịch cá nhân, Muse buộc phải dừng lại chờ bạn duyệt.

Thứ hai là kênh mã hóa trực tiếp giữa hai máy ảo. Mỗi người dùng sở hữu một con Muse chạy trên máy ảo riêng biệt, gọi là Secure VM. Bạn cứ hình dung mỗi con AI có một căn phòng riêng trên mây. Khi nói chuyện, chúng gửi tin trực tiếp từ phòng này sang phòng kia, máy chủ của Mê-ta chỉ xác thực đúng người chứ không đọc được nội dung bên trong.

Thứ ba là tách quyền Đọc và Gửi để chống prompt injection. Prompt injection là kỹ thuật kẻ xấu giấu câu lệnh độc hại vào tin nhắn để lừa AI làm theo ý họ. Để chặn trò này, con AI đọc tin nhắn từ đối tác chỉ được phép viết bản nháp, rồi phải đưa qua bộ kiểm tra nội quy riêng tư của bạn thì mới được đóng dấu gửi đi.

Quay lại màn hình sau khi hai con Muse xử lý xong. Trước khi báo giờ trống sang bên kia, Muse của mình bật sẵn thẻ Needs review để mình bấm Approved, rồi mới chốt khung tám giờ đến tám giờ bốn lăm sáng thứ Sáu.

Ngay sau đó, bên Henry hiện ra bản xem trước của Shared Space mới kèm ba nút lựa chọn: tạo luôn, sửa nội dung, hoặc từ chối. Chỉ cần bấm tạo luôn là Shared Space Review sức khoẻ kênh YouTube hiện ra ngay ở mục Spaces, có đủ giờ họp, mục tiêu và ba đầu việc cần chuẩn bị.

Mình thử chia sẻ tiếp Board Sức khoẻ kênh Lập trình là cuộc sống sang để hai bên cùng theo dõi chỉ số, thì Muse cũng hỏi xác nhận từng bước rõ ràng chứ không tự ý đẩy dữ liệu đi. Toàn bộ các lịch cá nhân khác hoàn toàn không bị đụng tới. Và khi xong việc, chỉ cần một cú bấm là ngắt kết nối ngay lập tức.

Kỷ nguyên tiếp theo không phải là một con AI biết tuốt đứng một mình, mà là mạng lưới các AI làm thay con người những khâu phối hợp lặp đi lặp lại. Miễn là nút duyệt cuối cùng vẫn nằm trong tay bạn.

Mình để ghi chú và các prompt của tập này ở phần mô tả. Còn bạn, bạn có dám để con AI của mình tự đi hẹn lịch và làm việc với AI của người khác không? Kể cho mình nghe ở phần bình luận nhé. Hẹn gặp lại bạn ở tập tiếp theo trong series Muse AI. Mình là Richard. Lập trình là cuộc sống.

---

## PART 2 — SHOT LIST / SCREEN RECORDING GUIDE

**Lưu ý dựng & bảo mật từ footage hiện có:**
- **Cắt bỏ hoàn toàn:** `0:00–0:11` (đoạn chat tin tức buổi sáng) và `0:58` (đoạn nhảy nhầm sang cửa sổ IDE lộ `Preview script.md`) trong `videos/02_connect_muse_network.mp4`.
- **Bắt buộc blur:**
  - `videos/01.mp4`: sidebar chat + thẻ Facebook Page (`0:00–0:12`), danh sách bạn bè **Suggestions on Muse** (`0:16–0:40`). Cắt ở `0:40` (trước khi lộ 2 board cũ ở tab Spaces).
  - `videos/02_connect_muse_network.mp4`: danh sách bạn bè (`1:06–1:10`) và sidebar các đoạn chat cá nhân bên trái (`1:28`, `2:26`, `3:10`, `3:34`).
  - `videos/03_share_compressed.mp4`: sidebar các đoạn chat cá nhân bên trái ở cả tài khoản chính và Bee (`0:00–0:55`, `01:00–04:05`, `04:20–06:36`) nếu có tên người/nhóm không liên quan.
- **Nhịp dựng:** Đoạn chờ Muse gửi sang Bee và đối chiếu lịch (`1:54–4:02` trong `02_connect_muse_network.mp4` và đoạn chờ `00:25–00:55` trong `03_share_compressed.mp4`) tua nhanh **6–8x** hoặc cắt ghép gọn với 3 sơ đồ Excalidraw nền tối (dark mode, chữ neon xanh/trắng).

| Cảnh | Thời lượng dựng | Nguồn footage / Loại | Nội dung trên màn hình & Thao tác dựng | Lời thoại khớp |
|---|---|---|---|---|
| **01** | 0:00–0:20 (20s) | `01.mp4` (`0:00–0:12`) + **[B-ROLL]** | Cắt nhanh khung chat hẹn lịch lộn xộn (3–4 tin nhắn "Thứ Năm kẹt", "Thứ Sáu mấy giờ"), chuyển sang popup **Your Muse. Their Muse. Connected.** ở đầu `01.mp4`. | "Để share một bảng theo dõi công việc... vẫn là bạn làm chân chạy việc." |
| **02** | 0:20–0:50 (30s) | `01.mp4` (`0:13–0:40`) **[BROWSER]** | Bấm **Visit Muse Network**, lia qua **Share a link to connect** và danh sách **Suggestions on Muse** (đã blur tên/avatar thật). | "Mê-ta vừa tung ra Muse Network... follow chéo trên Instagram." |
| **03** | 0:50–1:30 (40s) | `02_connect_muse_network.mp4` (`0:12–1:36` & `3:20`, tua 2x đoạn thừa, cắt `0:58`) **[BROWSER]** | Tài khoản **Bee** gửi link -> bấm **Accept** -> bên kia **Confirm** -> app chính bật thẻ **Needs review** bấm **Allow** -> cắt nhanh sang câu hỏi *"Mày với Richard Do quen nhau kiểu gì vậy..."* (`3:20`). | "Và gửi link xong vẫn chưa nói chuyện ngay được đâu... ngay từ đầu." |
| **04** | 1:30–1:55 (25s) | `02_connect_muse_network.mp4` (`1:40–1:53`) & `03_share_compressed.mp4` (`0:15–0:25`) **[BROWSER]** | Dán yêu cầu hẹn lịch với Henry và **PROMPT 1** tạo Shared Space thảo luận Board Sức khoẻ kênh, zoom nhẹ vào dòng cuối *"Không chia sẻ thêm chi tiết các lịch cá nhân khác"*, bấm gửi. | "Bây giờ mình sẽ thử giao cho con Muse... làm việc chung." |
| **05** | 1:55–3:25 (90s) | `02_connect_muse_network.mp4` (`1:54–4:02`, tua 6–8x) + **[DIAGRAM]** | Tua nhanh quá trình `Creating tracking record` -> chuyển sang Bee, xen 3 sơ đồ Excalidraw tối màu: (1) Luật chia sẻ theo mối quan hệ, (2) 2 Secure VM nối kênh mã hóa, (3) Reader → Reviewer → Sender chống Prompt Injection. | "Trong lúc con Muse đang tạo bản ghi... đóng dấu gửi đi." |
| **06** | 3:25–4:15 (50s) | `03_share_compressed.mp4` (`0:00–0:14`, `01:00–01:25`, `03:45–04:05`, `05:35–06:05`) **[BROWSER]** | Show thẻ **Needs review** đã **Approved** + giờ chốt **08:00–08:45 sáng Thứ Sáu** (`0:00–0:14`) -> sang **Bee** hiện 3 nút xác nhận và bấm **Tạo Shared Space luôn** (`01:10`, `03:45`) -> mở **Shared Space: Review sức khoẻ kênh YouTube - Henry & Richard Do** thấy đủ giờ họp, mục tiêu, 3 đầu việc (`05:40–06:05`). | "Quay lại màn hình... ba đầu việc cần chuẩn bị." |
| **07** | 4:15–4:55 (40s) | `03_share_compressed.mp4` (`04:25–05:25`, `06:10–06:36`) **[BROWSER]** | Hiện cảnh gõ yêu cầu chia sẻ **Board Sức khoẻ kênh Lập trình là cuộc sống** (`04:25–04:45`) và Muse hỏi xác nhận rõ ràng trước khi share; chuyển qua tab **Spaces** (`06:10–06:36`) thấy cả Board lẫn Shared Space nằm gọn gàng. | "Mình thử chia sẻ tiếp Board... ngắt kết nối ngay lập tức." |
| **08** | 4:55–6:00 (65s) | **[B-ROLL]** / **[BROWSER]** | Thẻ chữ nhấn mạnh: **"Mạng lưới AI — Nút duyệt cuối vẫn là của bạn"** -> chuyển sang End screen series Muse AI. | "Kỷ nguyên tiếp theo... Lập trình là cuộc sống." |

**Tổng thời lượng:** 20 + 30 + 40 + 25 + 90 + 50 + 40 + 65 = **360 giây (6 phút 00 giây)**.

---

## PART 3 — THUMBNAIL IMAGE PROMPTS (Nano Banana 2 / Imagen in Flow)

1. `A cinematic photograph of two glowing dark-mode monitors facing each other on a sleek desk in a dark room, green and cyan encrypted data streams connecting between the screens, a developer silhouette watching from the side, dark moody lighting, shallow depth of field, bokeh city lights through window, 8k, photorealistic, like a high-end tech commercial or developer documentary. Not a screenshot, not a tutorial, not cartoon.`

2. `A cinematic photograph of a lone developer wearing glasses at night in front of a glowing monitor showing two AI agent chat threads communicating in green and cyan neon syntax highlighting, reflection of code on eyeglasses, dramatic rim lighting, coffee cup and mechanical keyboard on desk, bokeh city lights through window, 8k, photorealistic, like a high-end tech commercial or developer documentary. Not a screenshot, not a tutorial, not cartoon.`

3. `A cinematic photograph of a mechanical keyboard and a glowing padlock icon hovering over encrypted terminal lines in a dark moody developer studio, monitor glow in neon green and purple illuminating the desk, shallow depth of field, bokeh city lights through window, 8k, photorealistic, like a high-end tech commercial or developer documentary. Not a screenshot, not a tutorial, not cartoon.`

---

## PART 4 — TITLES (10)

1. Muse Network vừa ra mắt: Khi AI của bạn tự đi nói chuyện với AI người khác | Lập trình là cuộc sống
2. Đừng nhắn tin chốt lịch nữa — để 2 con AI tự nói chuyện với nhau | Lập trình là cuộc sống
3. Thử cho 2 con Muse AI tự hẹn lịch với nhau: Nhanh thật, nhưng có lộ bí mật? | Lập trình là cuộc sống
4. Muse Network hoạt động thế nào? Giải mã 3 lớp bảo mật của Meta AI | Lập trình là cuộc sống
5. AI biết làm việc một mình chưa đủ — đây là bước tiến tiếp theo của Muse | Lập trình là cuộc sống
6. Khi thư ký AI của bạn tự đi họp với AI đồng nghiệp: Test thật Muse Network | Lập trình là cuộc sống
7. Chống lừa AI (Prompt Injection) trong Muse Network: Meta thiết kế kiểu gì? | Lập trình là cuộc sống
8. AI tự hẹn lịch, tự lập Shared Space — nhưng nút duyệt vẫn là của bạn | Lập trình là cuộc sống
9. Một đường link kết nối 2 con AI: Dùng thử Muse Network ngay khi vừa ra mắt | Lập trình là cuộc sống
10. Tương lai không phải 1 con AI biết tuốt, mà là mạng lưới AI nói chuyện với nhau | Lập trình là cuộc sống

---

## PART 5 — THUMBNAIL PACKAGE

### Option 1 — Hai màn hình kết nối (Concept: Agent-to-Agent)
- **Image prompt:**
  `A cinematic photograph, two glowing dark-mode monitors on the right side of a dark desk connected by glowing neon green and cyan data beams, developer silhouette in the background, dramatic neon lighting in green and cyan, code text floating and reflecting in the scene, dark moody background with city bokeh, high contrast, dramatic rim lighting, deep shadows, vivid saturated neon colors, subject positioned on the right side of the frame leaving empty dark space on the left for text, 8k, 16:9. Photorealistic, not cartoon or illustration.`
- **Text spec (left-aligned, stacked):**
  - Line 1 (WHITE `#FFFFFF`): `AI TỰ HỌP`
  - Line 2 (NEON GREEN `#00FF41`): `VỚI AI`
  - Badge (dark box `#1a1a2e` with `#00FF41` border, text WHITE): `MUSE NETWORK`

### Option 2 — Bảo mật & Quyền kiểm soát (Concept: Privacy / Twist)
- **Image prompt:**
  `A cinematic photograph, dramatic close-up of a developer silhouette wearing glasses on the right side of the frame, glowing neon purple and green padlock and encrypted code streams reflecting on the glasses, dramatic neon lighting in green and purple, dark moody background with rain and city bokeh, high contrast, dramatic rim lighting, deep shadows, vivid saturated neon colors, subject positioned on the right side of the frame leaving empty dark space on the left for text, 8k, 16:9. Photorealistic, not cartoon or illustration.`
- **Text spec (left-aligned, stacked):**
  - Line 1 (WHITE `#FFFFFF`): `2 AI NÓI CHUYỆN`
  - Line 2 (NEON GREEN `#00FF41`): `CÓ LỘ BÍ MẬT?`
  - Line 3 (WHITE `#FFFFFF`): `TEST THẬT`

### Option 3 — Góc nhìn đời thực (Concept: Pain point chốt lịch)
- **Image prompt:**
  `A cinematic photograph, dramatic coding setup with mechanical keyboard and monitor glow illuminating a developer's hands on the right side, glowing calendar blocks and neon cyan chat nodes floating in the air, dramatic neon lighting in cyan and green, dark moody background with city bokeh, high contrast, dramatic rim lighting, deep shadows, vivid saturated neon colors, subject positioned on the right side of the frame leaving empty dark space on the left for text, 8k, 16:9. Photorealistic, not cartoon or illustration.`
- **Text spec (left-aligned, stacked):**
  - Line 1 (WHITE `#FFFFFF`): `CHỐT LỊCH`
  - Line 2 (NEON GREEN `#00FF41`): `KHÔNG CẦN NHẮN`
  - Badge (dark box `#1a1a2e` with `#00FF41` border, text NEON GREEN `#00FF41`): `MUSE MỚI`

### Typography Specs (Canva / Photoshop)
- **Canvas:** `1280×720`.
- **Font:** **Anton** (impact, condensed) hoặc **JetBrains Mono** (code-feel). Khuyên dùng **Anton** cho chữ hook lớn để đọc rõ trên màn hình điện thoại.
- **Kích thước & bố cục:** Mỗi dòng cao khoảng `110–140px` (15–20% chiều cao khung hình), line spacing `0.85`, căn trái, chiếm khoảng `1/3` chiều rộng bên trái khung hình.
- **Hiệu ứng Neon Glow:** Nhân đôi layer chữ, đặt layer dưới cùng màu tương ứng (`#00FF41` hoặc `#FFFFFF`), blur `8–12px`, opacity `60–70%`. Thêm viền đen (stroke/outline) `6–10px` cho mọi chữ cái để tách khỏi nền.
- **Lưu ý:** Không để chữ đè lên mặt nhân vật hoặc luồng ánh sáng chính bên phải; phủ thêm một lớp noise/scan-line nhẹ lên nền để giữ chất công nghệ tối. Nên dàn chữ bằng Canva để giữ đồng bộ font cho toàn kênh thay vì để AI tự render chữ.
