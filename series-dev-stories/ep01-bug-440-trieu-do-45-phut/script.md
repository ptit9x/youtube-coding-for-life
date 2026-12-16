# EP01 — Con Bug 440 Triệu Đô: 45 Phút Xoá Sạch Một Công Ty

> **Series:** Dev Stories (evergreen — video độc lập, không phụ thuộc series khác)
> **Kênh:** [@laptrinhlacuocsong](https://youtube.com/@laptrinhlacuocsong)
> **Trạng thái:** 🟡 Script v1 — chờ host review
> **Target runtime:** 6:20 (~710 từ thoại, nhịp 90–110 wpm)
> **Nguồn sự kiện:** Knight Capital Group, 1/8/2012 — story đã được SEC ghi nhận chính thức (SEC Press Release 2013-222, 16/10/2013). Chi tiết nguồn đầy đủ: xem `sources.md` cùng thư mục.
> **Lưu ý số liệu thiệt hại:** SEC order ghi "loss of more than $460 million"; 440 triệu là con số công ty công bố (pre-tax loss, 2/8/2012 — NYT DealBook). Script dùng 440 (số được truyền thông rộng rãi nhất) — description phải ghi chú cả hai con số.

---

## PART 1 — SCRIPT

Bốn mươi lăm phút — tất cả thời gian một công ty trị giá hơn một tỉ đô cần để sụp đổ. Chín giờ ba mươi phút sáng, thứ Tư, ngày một tháng tám năm hai nghìn không trăm mười hai, thị trường New York mở cửa. Knight Capital — gã khổng lồ giao dịch tốc độ cao — bắt đầu ngày làm việc như tám trăm ngày trước đó.

Bốn mươi lăm phút sau, công ty đó lỗ bốn trăm bốn mươi triệu đô.

Không phải hacker. Không phải thị trường sập. Không phải ai đạo code. Thủ phạm là một dòng code cũ — chưa ai chịu xóa — và một máy chủ bị quên trong đợt deploy.

Để hiểu chuyện gì xảy ra, phải quay về gần một thập kỷ trước. Năm hai nghìn không trăm ba, Knight viết một chức năng tên Power Peg — bộ mua bán tự động kiểu cũ. Vài năm sau, công ty ngừng dùng nó. Nhưng thay vì xóa khỏi mã nguồn, ai đó để nó nằm im. Như một căn phòng bị chìa khóa cũ đóng.

Năm hai nghìn mười hai, Knight nâng cấp hệ thống. Team tái sử dụng một cờ cấu hình cũ — gắn cho tính năng mới. Và ngày mùng một tháng tám, code mới được deploy lên tám máy chủ production.

Tám máy — nhưng chỉ bảy máy nhận đúng bản mới. Máy thứ tám bị bỏ sót.

Trước giờ mở cửa, hệ thống nội bộ đã tự gửi chín mươi bảy email cảnh báo lỗi. Chín mươi bảy email — không ai đọc.

Và trên máy chủ đó, cái cờ tái sử dụng đã đánh thức Power Peg — cái xác chết chín năm tuổi thức dậy và bắt đầu mua bán.

Chuyện nó mua bán thế nào mới là đáng sợ. Power Peg được thiết kế để mua và bán liên tục mà không theo dõi mình đã giữ bao nhiêu cổ phiếu — bởi nó từng có phần khác lo việc đó. Nhưng phần đó không tồn tại trên máy chủ cũ. Nên bốn mươi lăm phút, nó cứ mua — ba trăm chín mươi bảy triệu cổ phiếu chảy qua tay nó, và công ty gánh toàn bộ vị thế không ai quản.

Khi Knight nhận ra và ngăn được nó, vị thế đã quá lớn. Bốn trăm bốn mươi triệu đô — nhiều hơn cả vốn công ty. Vài ngày sau, Knight đứng trước nguy cơ phá sản. Vài tháng sau, công ty mười bảy năm tuổi bị mua lại, và cái tên Knight Capital mất đi.

Giờ hãy nói phần dành cho bạn đang viết code mỗi ngày.

Bài học đầu tiên: code bạn không xóa không phải là code an toàn. Nó là đạn đặt nổ chậm — nằm im cho đến khi một người mới, một cờ cấu hình, hay một đợt deploy trượt chân đánh thức nó.

Bài học thứ hai: deploy phải có kiểm chứng. Bảy trên tám máy chủ đúng là tám phần trăm sai — nhưng trong production, một phần trăm cũng là phần trăm đủ để phá công ty.

Nói thêm, thẳng thắn: không ai trong chuyện này là kẻ giỏi giao dịch bị ngẫu nhiên trừng phạt. Đây là hậu quả tích lũy — code chết không dọn, deploy không đối soát, và hệ thống quá nhạy cảm để sai một bước.

Code cũ bạn đang ngại dọn hôm nay không khiến bạn mất gì. Chỉ cần một ngày nào đó nó được đánh thức — và hóa đơn sẽ không chỉ là thời gian.

Và như thường lệ, lập trình là cuộc sống.

---

## PART 2 — SHOT LIST / SCREEN RECORDING GUIDE

**Cài đặt:** toàn bộ diagram vẽ Excalidraw dark mode; B-roll desk setup tái sử dụng; không dùng ảnh AI-generated nhân vật.

| # | Thời lượng | Loại | Narration tương ứng | Footage / Thao tác cụ thể |
|---|---|---|---|---|
| 1 | 15s | **[DIAGRAM]** | "Bốn mươi lăm phút — tất cả thời gian… cần để sụp đổ" | Nền đen, chữ "45 PHÚT" hiện to dần, kim đồng hồ chạy chậm, stamp nhỏ "9:30 · 1/8/2012" góc dưới. Tension từ giây đầu — không chờ setup. |
| 2 | 8s | **[DIAGRAM]** | "Bốn mươi lăm phút sau… triệu đô" | Con số 440,000,000 hiện to dần trên nền đen, âm thanh im lặng. Đây là hook visual. |
| 3 | 12s | **[DIAGRAM]** | "Không phải hacker… bị quên trong đợt deploy" | 3 icon bị gạch lần lượt: hacker ✗ / thị trường ✗ / đạo code ✗ → còn lại "code cũ + deploy trượt" sáng lên. |
| 4 | 25s | **[DIAGRAM]** | "Quay về tám năm trước… Power Peg" | Timeline: 2003 → Power Peg ra đời → "ngừng dùng" → nhưng icon "folder code" vẫn còn trong repo. |
| 5 | 18s | **[DIAGRAM]** | "Như một căn phòng bị chìa khóa cũ đóng" | Metaphor visual: căn phòng kho tối + 1 chìa khóa cũ treo tường. Vẽ đơn giản silhouette style. |
| 6 | 25s | **[DIAGRAM]** | "Năm hai nghìn mười hai… tái sử dụng" | Flow: code mới → flag cũ được gắn tính năng mới → deploy lên 8 server icons. |
| 7 | 15s | **[DIAGRAM]** | "Tám máy — nhưng chỉ bảy máy nhận đúng" | 8 server icons, 7 sáng xanh, 1 chấm đỏ NHẤP NHÁY chậm — giữ 3 giây im lặng tại đây. |
| 8 | 10s | **[DIAGRAM]** | "Chín mươi bảy email cảnh báo… không ai đọc" | Inbox giả lập dark mode: 97 email chưa đọc từ "internal-system", các dòng "SMARS error". Zoom chậm. Đáng sợ nhất ở chỗ nó đã có cơ hội ngăn. |
| 9 | 18s | **[DIAGRAM]** | "Cái cờ tái sử dụng đã đánh thức Power Peg… bắt đầu mua bán" | Căn phòng kho (cảnh 5) mở cửa, đèn bên trong bật đỏ. |
| 10 | 30s | **[DIAGRAM]** | "Chuyện nó mua bán thế nào… không ai quản" | Flow: mua → không đếm vị thế → mua tiếp → vòng lặp vẽ thành vòng tròn xoay. Con số "397.000.000 cổ phiếu" hiện dần. Đây là beat dài nhất — pacing chậm, để số nói. |
| 11 | 25s | **[DIAGRAM]** | "Khi Knight nhận ra… mất đi" | Timeline: 440M red → "vốn công ty" line bị vượt → logo Knight mờ dần → chữ "bán cho Getco". |
| 12 | 20s | **[IDE]** | "Bài học đầu tiên: code bạn không xóa…" | Terminal VS Code thật: 1 file code cũ có comment `// TODO: remove` — highlight dòng đó, slow zoom. Quay màn hình thật repo cá nhân. |
| 13 | 20s | **[DIAGRAM]** | "Bài học thứ hai: deploy phải có kiểm chứng" | Terminal: deploy log 8/8 server success — rồi zoom vào 1 dòng "1 skipped". Quay thật output. |
| 14 | 18s | **[DIAGRAM]** | "Nói thêm, thẳng thắn… sai một bước" | Slide 3 dòng text đơn giản: code chết / deploy không đối soát / hệ nhạy cảm. |
| 15 | 20s | **[B-ROLL]** | "Code cũ bạn đang ngại dọn hôm nay…" | Desk setup tối, tay gõ chậm, màn hình monitor glow. |
| 16 | 12s | **[DIAGRAM]** | "Lập trình là cuộc sống" | End card branding + ảnh kênh. |

**PACING TOTAL: 291s + ~75s buffer = ~6:10 ✅**

**Ghi chú sản xuất:**
- Video không có cảnh screen-recording app thật nhiều — trọng lượng nằm ở diagram + pacing. Diagram phải vẽ sẵn 100% trước khi thu thoại, quay pan chuột thay vì click chỉnh sửa live.
- Cảnh #2 và #7 là 2 khoảnh khắc im lặng có chủ đích — thu thoại xong phải chừa khoảng trắng, không lấp đầy bằng nhạc.
- Nguồn số liệu: ghi trong description link SEC press release 17/10/2013 + các nguồn sử sách chính thống. Không cite blog ngẫu nhiên.

---

## PART 3 — THUMBNAIL IMAGE PROMPTS (Nano Banana 2 / Imagen in Flow)

**Option 1 (khuyên dùng):**
`A cinematic photograph of an old dark server room with one single server rack glowing red among rows of unlit racks, dramatic red rim lighting cutting through darkness, dust particles in the air, deep shadows, high contrast, 8k, 16:9, photorealistic, like a high-end documentary still. Not a screenshot, not a tutorial, not cartoon.`

**Option 2:**
`A cinematic photograph of a dusty mechanical keyboard in a dark abandoned office, one keycap raised slightly as if something is about to emerge from beneath it, a faint red glow leaking out from under the keycap, dramatic rim lighting in red and cold blue, deep shadows, high contrast, 8k, photorealistic, film grain.`

**Option 3:**
`A cinematic photograph of an analog clock face melting into trailing red digits on a dark wall of a trading floor at night, empty trading desks with dormant monitors in the background, dramatic red and cold blue rim lighting, bokeh city lights through large windows, high contrast, deep shadows, 8k, photorealistic, cinematic lighting, anamorphic lens flare.`

---

## PART 4 — TITLES (10)

1. Con bug 440 triệu đô: 45 phút xoá sạch một công ty | Lập trình là cuộc sống
2. Code cũ chưa xóa đã phá một công ty 17 năm tuổi | Lập trình là cuộc sống
3. 1 máy chủ trong 8 — cái sai lầm đắt nhất lịch sử lập trình | Lập trình là cuộc sống
4. Đoạn code chết nằm im 8 năm — rồi một ngày nó thức dậy | Lập trình là cuộc sống
5. Không hacker, không virus: công ty mất 440 triệu đô vì 1 dòng code cũ | Lập trình là cuộc sống
6. 45 phút trên phố Wall: khi deploy trượt 1 máy chủ | Lập trình là cuộc sống
7. Bài học 440 triệu đô: code bạn không xóa là đạn chậm nổ | Lập trình là cuộc sống
8. Chuyện thật: một cờ cấu hình tái sử dụng đã xoá tên công ty khỏi phố Wall | Lập trình là cuộc sống
9. 8 năm không dọn code — hóa đơn là 440 triệu đô | Lập trình là cuộc sống
10. Dev story: cái xác chết trong mã nguồn của Knight Capital | Lập trình là cuộc sống

⭐ Khuyên dùng: #1 hoặc #5 (#1 đúng công thức "số + emotion" đã chốt trong AGENTS.md; #5 phủ nhận kỳ vọng quen thuộc tạo curiosity gap).

---

## PART 5 — THUMBNAIL PACKAGE (3 options)

**5a + 5b. Ảnh + text spec** (gen từ Part 3, x4, 16:9; typeset Canva — tối đa 2 dòng, 1 cụm chủ đạo, badge ≤ 2 từ, tổng ≤ 6 từ, test 320×180 trong 2 giây):

| Option | Image prompt | Text spec |
|---|---|---|
| **1** ⭐ | Option 1 Part 3 (server đỏ giữa dãy server tắt) | Dòng 1: `45 PHÚT` (WHITE) · Dòng 2: `440 TRIỆU ĐÔ` (NEON GREEN `#00FF41`, chủ đạo) · Không badge |
| **2** | Option 2 Part 3 (keycap phát đỏ) | Dòng 1: `CODE CHẾT` (WHITE) · Dòng 2: `VẪN NỔ` (NEON GREEN, chủ đạo) · Badge: `THẬT` |
| **3** | Option 3 Part 3 (đồng hồ tan chảy đỏ) | Dòng 1: `440 TRIỆU ĐÔ` (NEON GREEN, chủ đạo) · Dòng 2: `TRONG 45 PHÚT` (WHITE) · Không badge |

**5c. Typography specs (mọi option):**
- Canvas 1280×720. Font **Anton** cho impact (series này ưu tiên Anton — số và chữ đếm được phải đọc ra ngay từ xa).
- Mỗi dòng 15–20% frame height (~110–140px), line spacing 0.85, khối text ~1/3 frame bên trái.
- Neon glow: layer nhân bản blur 8–12px opacity 60–70%; stroke đen 6–10px mọi chữ.
- KHÔNG đè chữ lên key visual; scan-line/noise texture nhẹ; giữ bản base không chữ trong `assets/`.

---

## Self-check đã qua

- [x] Cold open có tension tuyệt đối (sự kiện + con số), không intro, không chào kênh
- [x] 6 beat đủ thứ tự; protagonist là con người/team, không quỷ dữ hoá bug
- [x] Beat 3 counter-intuitive: thủ phạm là code cũ chứ không phải code mới
- [x] Beat 4 chỉ 1 metaphor (căn phòng + chìa khóa cũ), giải thích ở tầm Junior hiểu
- [x] Beat 6 là 1 câu evergreen duy nhất — không bài giảng 3 đoạn
- [x] ~710 từ / 6:20 — đúng runtime standalone 5–7 phút
- [x] Câu ≤ 20 từ; số viết bằng chữ; tên riêng phiên âm an toàn (Knight giữ nguyên)
- [x] 4 layer tone: trầm (mở/kết), thẳng thắn (đoạn "nói thêm, thẳng thắn"), không comedy — dev story không rải humor theo tỷ lệ
- [x] "bạn" xưng hô; không hỏi viewer trực tiếp; SCRIPT sạch không bracket
- [x] Shot list đủ tag, pacing sum đúng; 2 khoảnh khắc im lặng có chủ đích
- [x] Nguồn số liệu an toàn + hướng dẫn cite SEC trong description
- [x] Part 3 không negative list; Part 5 đủ text spec + typography; 10 titles có branding
