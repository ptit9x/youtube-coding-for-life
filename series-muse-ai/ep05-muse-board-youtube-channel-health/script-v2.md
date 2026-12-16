# EP05 — Không Dựng Website Nữa: Board Quản Trị Kênh YouTube Ngay Trong Muse

> **Trạng thái:** ✅ Đã đăng 2026-12-16 — https://www.youtube.com/watch?v=DZUEKKa7Y2M *(script v2 — bám footage đã quay 2026-12-14)*
> **Series:** Series Muse AI — AI Làm, Người Giữ Quyền Quyết Định
> **Kênh:** [@laptrinhlacuocsong](https://youtube.com/@laptrinhlacuocsong)
> **Target runtime:** ~10:00 (lời thoại 1.423 từ đã đếm, nhịp đọc tự nhiên ~145 từ/phút — đo lại trên bản thu thật, đừng ép theo số này)
> **Thumbnails v2 (`1280×720`):** [1. Hatch + Board trong Muse](file:///Users/richard/freelancer_videos/youtube-coding-for-life/series-muse-ai/ep05-muse-board-youtube-channel-health/assets/thumbnail-v2-hatch.jpg) ([base sạch](file:///Users/richard/freelancer_videos/youtube-coding-for-life/series-muse-ai/ep05-muse-board-youtube-channel-health/assets/thumbnail-v2-hatch-base.jpg)) · [2. Hatch + Nghịch lý CTR/Hiển thị](file:///Users/richard/freelancer_videos/youtube-coding-for-life/series-muse-ai/ep05-muse-board-youtube-channel-health/assets/thumbnail-v2-paradox.jpg) ([base sạch](file:///Users/richard/freelancer_videos/youtube-coding-for-life/series-muse-ai/ep05-muse-board-youtube-channel-health/assets/thumbnail-v2-paradox-base.jpg)) · [3. Board thật Clip 04 + Không dựng Web](file:///Users/richard/freelancer_videos/youtube-coding-for-life/series-muse-ai/ep05-muse-board-youtube-channel-health/assets/thumbnail-v2-real-board.jpg) ([base sạch](file:///Users/richard/freelancer_videos/youtube-coding-for-life/series-muse-ai/ep05-muse-board-youtube-channel-health/assets/thumbnail-v2-board-base.jpg)) · [4. Board thật Clip 04 + Nghịch lý CTR](file:///Users/richard/freelancer_videos/youtube-coding-for-life/series-muse-ai/ep05-muse-board-youtube-channel-health/assets/thumbnail-v2-real-board-paradox.jpg)
> **Trục chính:** Thay vì dựng một website dashboard (frontend + backend + database + deploy + hosting), board quản trị kênh sống ngay trong Muse: mô tả bằng prompt, dữ liệu tự cập nhật hằng tuần, xuất số cho AI nào phân tích cũng được.
> **Outcome:** Viewer hiểu cách giao một bản đặc tả 9 mục cho Muse để có board sức khoẻ kênh dùng thật, biết giới hạn của nó, và thấy một vòng lặp hoàn chỉnh: số thật → board → Export → AI phân tích → quyết định tuần tới.
> **Lưu ý số liệu:** Mọi con số trong lời thoại là FACT từ scan YouTube Studio 14/12/2026 và bản phân tích Gemini trong clip 05. Nếu đăng muộn hơn vài ngày, giữ nguyên khung hình có ngày scan trên màn hình để số không bị hiểu là số hiện tại.

---

## PART 1 — SCRIPT (lời thoại + chỉ dẫn dựng)

### 0. HOOK — Nghịch lý của kênh (0:00–0:35)

*[Hình: mở bằng khung board trong clip 04 — hàng số 92 subs / 56 giờ / 5.100 Shorts views, punch-in zoom. Chữ trên màn hình: “Impressions −14,7% · CTR 3,4% → 4,8%”.]*

Tuần này kênh của mình có một nghịch lý. Số lần YouTube hiển thị video giảm gần mười lăm phần trăm. Nhưng tỷ lệ bấm xem lại tăng liên tục, và người xem quay lại cũng tăng gần hai mươi phần trăm. Kênh đang khoẻ lên, hay đang bị thuật toán bóp phân phối? Mình không đoán. Mình để một chiếc board ngay trong Muse trả lời, bằng số thật.

### 1. VẤN ĐỀ — Vì sao không dựng website (0:35–1:40)

*[Hình: sơ đồ tối nền #0d1117, accent xanh lá #7ee787 — bên trái chồng việc dựng website: Frontend → Backend → Database → Đăng nhập → Deploy → Hosting; bên phải một ô duy nhất: “Prompt → Board trong Muse”.]*

Làm kênh một thời gian, ai cũng gặp cảnh này: số liệu nằm rải rác khắp YouTube Studio, tuần nào cũng mở bảy tám tab, nhìn xong vẫn không biết tuần sau quay gì. Cách của dân dev là tự dựng một website dashboard. Nhưng dựng xong mới là bắt đầu: còn database, còn đăng nhập, còn deploy, còn thuê host, còn bảo trì. Một công cụ chỉ mình mình dùng mà nuôi như một sản phẩm.

Nên mình đổi cách làm. Thay vì tạo một website, mình tạo một board ngay trên Muse. Hiểu đơn giản: đó là một màn hình ứng dụng sống trong Muse, mình mô tả bằng lời, Muse dựng giao diện, lưu dữ liệu, và mỗi tuần tự cập nhật số mới. Mình chỉ việc mở ra đọc và quyết định.

### 2. GIAO VIỆC — Bản đặc tả 9 mục (1:40–2:50) · Clip 01

*[Hình: clip 01, cắt bỏ đoạn lóe chat bản tin buổi sáng ở giây 4–8. Punch-in vào ô soạn prompt khi dán spec, tua nhanh đoạn cuộn, dừng ở nút gửi.]*

Đây là cách mình giao việc. Không gõ một câu chung chung kiểu “làm cho tôi cái dashboard”, mà dán vào một bản đặc tả chín mục: tổng quan kênh, hiệu suất từng video, phân tích chủ đề, sức khoẻ khán giả, biểu đồ tăng trưởng, bảng Kanban sản xuất, và một AI Advisor chốt ba việc ưu tiên mỗi tuần.

Hai câu trong bản đặc tả này quan trọng nhất. Một: cấm tuyệt đối bịa số liệu — trường nào chưa có dữ liệu thì để trống và ghi rõ là thiếu. Hai: AI phải tách bạch đâu là dữ liệu thực tế, đâu là nhận định của nó. Dashboard mà nhìn số giả thì thà không có dashboard còn hơn.

### 3. CÚ TWIST — Muse nhớ board cũ (2:50–3:50) · Clip 02

*[Hình: clip 02. Dừng khung ở đoạn Muse phản hồi rằng board đã có sẵn; khoanh/highlight câu đó.]*

Và đây là đoạn mình thích nhất. Mình bảo Muse tạo board mới. Nhưng nó không tạo trùng. Nó kiểm tra lại và nhận ra: board sức khoẻ kênh này đã chạy từ tháng trước, đang giữ mười chín mốc dữ liệu và ba trăm ba mươi lăm video đã quét. Tạo mới từ đầu là mất hết chuỗi số đó.

Thế là Muse tự nâng cấp ngay trên board cũ: giữ nguyên dữ liệu thật, giữ lịch quét số tự động mỗi sáng thứ Hai, chỉ bổ sung những mục còn thiếu trong bản đặc tả. Đây là điểm khác hẳn một công cụ dựng web: agent có trí nhớ về việc đang làm dở của mình, và nó bảo vệ dữ liệu cũ trước khi làm việc mới. Nhưng quyền quyết định vẫn là của mình — nó trình bày rõ sẽ giữ gì, thêm gì, rồi mới thực hiện.

### 4. BOARD XONG — Tour nhanh (3:50–5:30) · Clip 03 + cảnh bổ sung S1–S3

*[Hình: clip 03 đoạn board hoàn thành, rồi cắt sang 3 cảnh quay bổ sung: S1 bảng video Top/Underperforming, S2 phân tích chủ đề/format, S3 AI Advisor + Kanban. Mỗi cảnh dừng 3–4 giây ở điểm cần đọc.]*

Board nâng cấp xong, màn hình đầu tiên trả lời thẳng năm câu hỏi: kênh đang khoẻ hay suy giảm, video nào đang gánh team, khán giả quan tâm chủ đề gì, tuần tới quay gì, và ba việc ưu tiên là gì.

Xuống bảng video: mỗi video được phân loại Top, Normal hay Underperforming bằng cách so với mức trung vị của chính kênh, tách riêng video dài và Shorts — vì so Shorts với video dài là so táo với cam. Chủ đề cũng được tự phân loại vào tám nhóm, nhưng gắn nhãn rõ là suy luận của AI, sửa tay được.

Còn đây là Kanban sản xuất bảy cột, từ ý tưởng đến đã đăng. Nó bắt đầu trống trơn — Muse không tự bịa ý tưởng lấp đầy cho đẹp. Thẻ nào vào đây là do mình duyệt. Và mục AI Advisor phân tích trên số thật, gắn nhãn FACT, INFERENCE, PREDICTION cho từng nhận định, rồi chốt đúng ba hành động cho tuần tới.

### 5. SỐ THẬT — Đứng ở đâu trên đường bật kiếm tiền (5:30–6:30)

*[Hình: punch-in hàng KPI trên board; overlay thang mốc 100 → 250 → 500 → 1.000 subs.]*

Nói thẳng số thật của kênh mình lúc quay video này: chín mươi hai người đăng ký, năm mươi sáu giờ xem tính cho bật kiếm tiền, năm nghìn một trăm lượt xem Shorts trong chín mươi ngày. Mốc cuối là một nghìn sub và bốn nghìn giờ xem video dài — còn xa, mình không tô hồng.

Nhưng board giúp mình nhìn theo thang mốc gần: một trăm sub trước, rồi hai trăm năm mươi, năm trăm để mở tính năng fan-funding, cuối cùng mới một nghìn. Và nó tách rõ vai trò từng loại video: Shorts và video bắt trend để kéo người đăng ký mới; video dài thực chiến để kéo giờ xem, vì giờ xem Shorts không tính vào bốn nghìn giờ kia. Mỗi ý tưởng trên Kanban đều phải ghi rõ: kéo sub, hay kéo giờ xem.

### 6. EXPORT — Dữ liệu là của mình (6:30–7:30) · Clip 04

*[Hình: clip 04 nguyên trình tự: bấm thẻ board trong chat → board mở → nút Export → modal 4 lựa chọn → Copy Markdown. Blur email tài khoản scan trên dòng “Scan gần nhất”.]*

Board dùng được vài tuần thì mình cần thêm một thứ: lấy dữ liệu ra để đưa cho AI phân tích sâu. Thay vì mở code sửa website, mình nhắn cho Muse một câu: thêm nút Export. Và đây, nút Export nằm ngay cạnh nút quét số.

Bấm vào có bốn lựa chọn: tải JSON đầy đủ cho AI, copy bản tóm tắt Markdown dán thẳng vào một cuộc trò chuyện AI, và hai file CSV mở bằng Excel. File xuất ra kèm sẵn prompt phân tích và giải thích từng trường dữ liệu, trường nào thiếu thì giữ nguyên trống, và email tài khoản quét số đã bị loại bỏ trước khi file rời khỏi board.

### 7. GEMINI PHÂN TÍCH — Kiểm chứng chéo (7:30–9:00) · Clip 05 + cảnh bổ sung S4

*[Hình: clip 05, cắt ~6 giây đầu trang chủ Gemini, crop bỏ thanh tab/bookmark và popup thông báo. Tua nhanh đoạn Gemini suy nghĩ, punch-in 3 dòng: nhãn FACT/INFERENCE, vụ lệch số, câu kết luận được bôi đen. Nối sang S4 cuộn phần đề xuất còn lại.]*

Giờ là đoạn kiểm chứng. Mình dán bản Markdown đó vào Gemini — đúng vậy, AI của hãng khác. Board sống trong Muse, nhưng dữ liệu là của mình, mang đi đâu phân tích cũng được, không bị khoá trong một nền tảng.

Gemini mở đầu không phải bằng lời khen, mà bằng mục đánh giá chất lượng dữ liệu: trường nào đang trống, kết luận nào không được phép rút ra. Nó phân biệt rõ giờ xem bật kiếm tiền mười hai tháng với giờ xem Analytics hai mươi tám ngày — hai cửa sổ khác nhau, tuyệt đối không cộng gộp.

Thậm chí nó bắt được một lỗi thật trên board của mình: một video ghi hai mươi chín phẩy bảy giờ ở bảng Top, nhưng chỉ mười phẩy sáu giờ ở mục việc đang mở, vì mục đó còn lưu số cũ. AI soi ra chỗ lệch, mình là người quyết định sửa.

Và nó trả lời nghịch lý ở đầu video. Bằng chứng tăng trưởng: lượt xem hai mươi tám ngày tăng mười một phần trăm, CTR tăng liên tục từ ba phẩy bốn lên bốn phẩy tám phần trăm, người xem quay lại tăng mười chín phần trăm. Bằng chứng cảnh báo: số lần hiển thị giảm gần mười lăm phần trăm. Kết luận của nó, mình bôi đen ngay trên màn hình: kênh không suy giảm, nhưng đang chững đà phân phối tự nhiên. Tức là nội dung đang tốt lên, còn khâu được giới thiệu tới người mới thì đang yếu đi. Việc tuần tới vì thế không phải đổi chủ đề, mà là cải thiện cách video được đóng gói và dẫn người xem mới vào.

### 8. GIỚI HẠN + VẬN HÀNH TUẦN (9:00–9:40) · Cảnh bổ sung S5–S6

*[Hình: S5 bấm “Scan ngay”/lịch quét sáng thứ Hai, S6 board trong danh sách Space của Muse.]*

Nói rõ giới hạn để không thần thánh hoá: board trong Muse thay được website công cụ nội bộ cho một người dùng, không thay sản phẩm web cho khách hàng — không tên miền riêng, không đường link công khai. Số liệu hiện đồng bộ bằng lịch quét YouTube Studio mỗi sáng thứ Hai, chưa nối API chính thức, và board ghi rõ nguồn cùng lần quét cuối chứ không giả lập.

Đổi lại, mỗi tuần mình chỉ mở board, đọc ba việc ưu tiên, kéo thẻ Kanban, và quyết định quay gì. Không nhập số tay, không nuôi server.

### 9. OUTRO (9:40–10:10)

*[Hình: lướt nhanh lại board, rồi outro kênh text-only, nút Subscribe ở giữa.]*

Làm YouTube cũng như tối ưu một hệ thống: thứ gì không đo được thì không tối ưu được. AI không quay video thay bạn, nhưng nó dựng được chiếc bảng điều khiển — ngay trong Muse, không cần một website riêng — để mọi công sức bỏ ra đi đúng hướng.

Toàn bộ bản đặc tả chín mục mình ghim ở bình luận đầu tiên để bạn lấy dùng. Kênh của bạn đang kẹt ở khâu nào: không được hiển thị, hay hiển thị mà không ai bấm? Bình luận cho mình biết. Tập sau của series, mình cho Muse tự xin GPU miễn phí trên Google Colab để dựng Short. Mình là Richard. Lập trình là cuộc sống.

---

## PART 2 — BẢN ĐỒ DỰNG THEO 5 CLIP ĐÃ QUAY

| Đoạn | Clip nguồn | Dùng thế nào | Bắt buộc xử lý |
|---|---|---|---|
| 0 Hook | 04 | Lấy khung board + hàng KPI làm hình mở đầu (dùng lại ở đoạn 6 là bình thường, đây là flash-forward) | Punch-in hàng số; overlay chữ nghịch lý; blur email scan |
| 2 Giao việc | 01 (35s) | Dán spec 9 mục vào chat, gửi đi | **Cắt giây ~4–8** (lóe chat bản tin buổi sáng); punch-in ô soạn prompt; tua nhanh đoạn cuộn spec |
| 3 Cú twist | 02 (~45s) | Muse nhận ra board cũ, đề xuất nâng cấp giữ dữ liệu | Dừng khung + highlight câu “board đã có sẵn/giữ nguyên dữ liệu”. *Clip chưa soi từng khung (148MB/73MB vượt giới hạn kéo file) — kiểm tra lại timecode khi dựng* |
| 4 Board xong | 03 (~1:55) | Board nâng cấp hoàn thành, kiểm chứng số khớp scan | Tua nhanh 4–6x đoạn chờ build; dừng ở báo cáo kiểm chứng 92 subs/56 giờ. *Kiểm tra lại timecode khi dựng như clip 02* |
| 6 Export | 04 (29s) | Bấm thẻ board trong chat → board mở → Export → Copy Markdown | **Blur email tài khoản scan**; cân nhắc che tab Affiliate; punch-in modal Export |
| 7 Gemini | 05 (50s) | Dán Markdown, Gemini phân tích FACT/INFERENCE | **Cắt ~6s đầu** (trang chủ Nano Banana + thumbnail ảnh cá nhân); crop thanh tab/bookmark + popup thông báo (~giây 9–21); punch-in 3 dòng chính |

**Chuẩn hình chung:** khung nguồn 3024×1964 — crop 16:9, xuất 1920×1080/30fps. Muse app để light mode như footage gốc (tương phản giúp board dark nổi bật), không quay lại vì chuyện này. Tông đồ hoạ tự vẽ: nền `#0d1117`, accent xanh lá `#7ee787` — không dùng cyan/tím. Chữ trên màn hình đủ lớn đọc trên điện thoại; không để full-screen tường chữ quá 3 giây mà không zoom/highlight.

## PART 3 — CẢNH QUAY BỔ SUNG (6 cảnh, mỗi cảnh 20–40s, quay một lượt trên board thật)

- **S1 — Bảng video:** cuộn tới bảng Video Performance, lọc/sắp xếp để thấy rõ nhóm Top (xanh) và Underperforming (đỏ), dừng 3s ở một video mỗi nhóm.
- **S2 — Chủ đề/format:** mở mục phân tích chủ đề + Long vs Shorts, dừng ở biểu đồ/bảng chính.
- **S3 — Advisor + Kanban:** mở AI Advisor cho thấy nhãn FACT/INFERENCE/PREDICTION và 3 việc ưu tiên; chuyển sang Kanban kéo thử một thẻ sang cột kế tiếp.
- **S4 — Gemini phần kết (05b):** mở lại cuộc trò chuyện Gemini trong clip 05, cuộn chậm từ mục đề xuất tới hết, dừng 4s ở phần chốt hành động. Đây là cảnh quan trọng nhất còn thiếu.
- **S5 — Vận hành tuần:** bấm “Scan ngay” (hoặc mở lịch quét sáng thứ Hai) cho thấy board tự cập nhật, không nhập tay.
- **S6 — Board trong Muse:** quay danh sách Space/sidebar của Muse, bấm mở board từ đó — bằng chứng hình ảnh cho câu “board sống ngay trong Muse”.

Quay bổ sung xong đặt tên `06_board_tour.mov`, `07_gemini_ket_luan.mov`… nối tiếp số thứ tự hiện có. Trước khi quay: đóng tab thừa, tắt thông báo, kiểm tra không lộ email/token trên màn hình.

## PART 4 — TITLE, THUMBNAIL, DESCRIPTION

### Title (chọn 1, khuyên dùng #1)

1. Không dựng website nữa: tôi tạo Board quản trị kênh YouTube ngay trong Muse
2. Kênh bị giảm hiển thị 15% — tôi dùng Muse + Gemini soi số thật để tìm nguyên nhân
3. 1 bản đặc tả 9 mục, Muse dựng cả trung tâm quản trị kênh (không bịa số)
4. Đừng làm YouTube theo cảm tính: Board trong Muse tự cập nhật số mỗi tuần

### Thumbnail (đã render `1280×720` trong `assets/`)

- **Hướng 1 — AI 3D Linh vật Hatch chuẩn Muse (đồng bộ EP01–EP04):**
  - Phương án A (chính): [thumbnail-v2-hatch.jpg](file:///Users/richard/freelancer_videos/youtube-coding-for-life/series-muse-ai/ep05-muse-board-youtube-channel-health/assets/thumbnail-v2-hatch.jpg) — `KHÔNG DỰNG WEB` / `BOARD TRONG MUSE` / badge `SỐ THẬT · KHÔNG BỊA` (nền sạch: [thumbnail-v2-hatch-base.jpg](file:///Users/richard/freelancer_videos/youtube-coding-for-life/series-muse-ai/ep05-muse-board-youtube-channel-health/assets/thumbnail-v2-hatch-base.jpg)).
  - Phương án B (A/B test nghịch lý): [thumbnail-v2-paradox.jpg](file:///Users/richard/freelancer_videos/youtube-coding-for-life/series-muse-ai/ep05-muse-board-youtube-channel-health/assets/thumbnail-v2-paradox.jpg) — `CTR TĂNG` / `HIỂN THỊ GIẢM?!` / badge `AI SOI KÊNH THẬT` (nền sạch: [thumbnail-v2-paradox-base.jpg](file:///Users/richard/freelancer_videos/youtube-coding-for-life/series-muse-ai/ep05-muse-board-youtube-channel-health/assets/thumbnail-v2-paradox-base.jpg)).
- **Hướng 2 — Khung Board thật từ `videos/04.mov` (`92 subs / 56 giờ`, đã loại bỏ 100% email & tab Affiliate):**
  - Phương án A (chính): [thumbnail-v2-real-board.jpg](file:///Users/richard/freelancer_videos/youtube-coding-for-life/series-muse-ai/ep05-muse-board-youtube-channel-health/assets/thumbnail-v2-real-board.jpg) — `KHÔNG DỰNG WEB` / `BOARD TRONG MUSE` / badge `SỐ THẬT · KHÔNG BỊA` (nền sạch: [thumbnail-v2-board-base.jpg](file:///Users/richard/freelancer_videos/youtube-coding-for-life/series-muse-ai/ep05-muse-board-youtube-channel-health/assets/thumbnail-v2-board-base.jpg)).
  - Phương án B (A/B test nghịch lý): [thumbnail-v2-real-board-paradox.jpg](file:///Users/richard/freelancer_videos/youtube-coding-for-life/series-muse-ai/ep05-muse-board-youtube-channel-health/assets/thumbnail-v2-real-board-paradox.jpg) — `CTR TĂNG` / `HIỂN THỊ GIẢM?!` / badge `AI SOI KÊNH THẬT` kèm callout số thật `CTR 3,4% → 4,8% ▲ | Hiển thị −14,7% ▼`.

### Description (copy-paste, sửa mốc thời gian sau khi dựng xong)

```text
Số lần YouTube hiển thị video của kênh giảm gần 15%, nhưng CTR và người xem quay lại đều tăng. Kênh đang khoẻ lên hay đang bị bóp phân phối?

Thay vì tự dựng một website dashboard rồi nuôi frontend, backend, database và hosting, mình tạo một Board quản trị kênh ngay trong Muse: giao bản đặc tả 9 mục, Muse nâng cấp trên board cũ mà không mất dữ liệu, mỗi tuần tự quét số YouTube Studio, và xuất dữ liệu cho AI phân tích. Trong video mình còn dán bản export sang Gemini để kiểm chứng chéo — và nó bắt được một lỗi lệch số thật trên board.

✅ Trong video này:
• Cách viết bản đặc tả 9 mục để Muse dựng Board sức khoẻ kênh
• Vì sao board trong Muse thay được website công cụ nội bộ (và giới hạn của nó)
• Nguyên tắc cấm AI bịa số: trường thiếu để trống, tách FACT / INFERENCE
• Nút Export: JSON, Markdown, CSV — dữ liệu mang sang AI nào cũng phân tích được
• Đọc nghịch lý CTR tăng nhưng impressions giảm để quyết định việc tuần tới

⏱️ Nội dung video:
00:00 Nghịch lý: hiển thị giảm 15%, CTR lại tăng
00:35 Vì sao mình không dựng website dashboard
01:40 Giao bản đặc tả 9 mục cho Muse
02:50 Muse nhớ board cũ và tự nâng cấp
03:50 Tour Board: video, chủ đề, Kanban, AI Advisor
05:30 Số thật và thang mốc bật kiếm tiền
06:30 Nút Export — dữ liệu là của mình
07:30 Gemini phân tích và bắt lỗi lệch số
09:00 Giới hạn thật + vận hành mỗi tuần

📺 Series Muse AI — AI làm, người giữ quyền quyết định:
https://www.youtube.com/playlist?list=PL1S8nE2JiPOP37phVwiQgaF8TCrd4-xRy

Bản đặc tả 9 mục mình ghim ở bình luận đầu tiên.

Kênh của bạn đang kẹt ở khâu nào: không được hiển thị, hay hiển thị mà không ai bấm?

#MuseAI #YouTubeAnalytics #AIAgent #BatKiemTienYouTube #LapTrinhLaCuocSong
```

### Tags

```text
muse ai, muse board, board trong muse, dashboard kênh youtube, phân tích kênh youtube bằng ai, không dựng website, ai agent, gemini phân tích kênh, bật kiếm tiền youtube, 1000 sub 4000 giờ xem, tối ưu ctr youtube, impressions giảm, lập trình là cuộc sống
```

## PART 5 — CHECKLIST TRƯỚC KHI ĐĂNG

- [ ] Cắt đoạn lóe chat bản tin (clip 01), cắt trang chủ Gemini + ảnh cá nhân (clip 05), crop tab/bookmark/popup
- [ ] Blur email tài khoản scan (clip 04 + mọi cảnh board bổ sung), kiểm tra token/cookie không lộ ở khung nào
- [ ] Số trong lời thoại khớp khung hình có ngày scan 14/12; không còn số “2 view / 1.300 view / trăm sub” của script v1
- [ ] Mốc chapters trong description khớp bản dựng cuối
- [ ] Ghim bình luận chứa bản đặc tả 9 mục (Phụ lục dưới) ngay sau khi đăng
- [ ] Outro gọi đúng EP06 (Muse + Google Colab GPU); lưu ý tên folder `ep06-muse-chrome-extension-remote-tab` đang lệch `00-plan.md`
- [ ] Kiểm tra kênh đích trong Studio trước khi upload (tránh nhầm Saigon Sendoff)

---

## PHỤ LỤC — BẢN ĐẶC TẢ 9 MỤC ĐÃ DÁN TRONG CLIP 01 (để ghim bình luận)

```text
# Create a YouTube Channel Health Dashboard

Hãy tạo một workspace/board chuyên nghiệp để theo dõi, phân tích và tối ưu sức khỏe kênh YouTube "Lập trình là cuộc sống".

## 1. Channel Overview – Tổng quan kênh
KPI: Total Subscribers, Subscriber Growth (ngày/tuần/tháng), Total Views, Watch Time, Average View Duration, Impressions, CTR, Returning Viewers, Published Videos. Theo dõi xu hướng và so sánh với kỳ trước.

## 2. Video Performance – Hiệu suất video
Bảng mọi video: Title, Published Date, Category, Format (Shorts/Long-form), Views, Likes, Comments, CTR, Average View Duration, Watch Time, Subscribers Gained, Engagement Rate, Performance Status (Top Performer / Normal / Underperforming). Sắp xếp theo Views, CTR, Engagement, Watch Time, Subscriber Growth.

## 3. Content Strategy – Phân tích nội dung
8 nhóm chủ đề: AI Tools & AI Agents, Vibe Coding, AI-assisted Development, Developer Productivity, Programming Tutorials, GitHub Trending & Open Source, Software Engineering & Career, Technology Trends. Chủ đề nào kéo view, chủ đề nào kéo subscriber, format nào hiệu quả cho từng mục tiêu, chủ đề nào đang bão hòa.

## 4. Audience Health – Sức khỏe khán giả
New vs Returning Viewers, Subscriber vs Non-subscriber Views, Audience Retention, Traffic Sources, Search Terms, Suggested Videos, Demographics (nếu có).

## 5. Growth Tracking – Theo dõi tăng trưởng
Biểu đồ subscriber/views theo ngày, watch time theo tuần, tần suất đăng, so sánh giữa các tháng, Monthly Health Report.

## 6. Content Ideas & Production Pipeline
Kanban 7 cột: Ideas → Researching → Scripting → Production → Editing → Ready to Publish → Published. Mỗi thẻ: Topic, Category, Target Audience, Expected Value (kéo Sub hay kéo Watch Time), Priority, Reference Links, Status.

## 7. AI Channel Advisor
Phân tích dữ liệu, phát hiện video bất thường, đề xuất chủ đề tiếp theo, góp ý Title/Thumbnail/Hook, chốt đúng 3 hành động ưu tiên cho tuần tới. QUY TẮC: không tự bịa số liệu; tách bạch [Dữ liệu thực tế] và [Nhận định/Dự đoán của AI].

## 8. Design Requirements
Modern SaaS Analytics Dashboard, dark theme cho Tech/Developer Channel, KPI cards, biểu đồ và bảng sạch, màu phân biệt tăng trưởng/ổn định/suy giảm, 5 câu hỏi quan trọng nhất ở màn hình đầu tiên.

## 9. Data Integration
Ưu tiên YouTube Data API + Analytics API. Chưa có API credentials thì tạo schema, form nhập tay và import CSV từ YouTube Studio. Tuyệt đối không dùng dữ liệu giả.

## Final Goal
Mở board trả lời nhanh 5 câu hỏi: 1) Kênh đang khỏe hay suy giảm? 2) Video nào hiệu quả nhất? 3) Khán giả quan tâm nội dung gì? 4) Nên sản xuất video gì tiếp theo? 5) Tuần tới cần làm gì để tăng trưởng?
```
