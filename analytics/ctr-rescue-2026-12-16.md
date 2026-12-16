# Cứu CTR — title + thumbnail mới cho 4 long đang chết (16/12/2026)

Nguyên tắc áp dụng (rút từ data kênh): pattern thắng = **con số cụ thể + "miễn phí/giá rẻ/chính chủ" + lợi ích tức thời**; pattern thua = title mô tả trung tính kiểu "công nghệ X làm việc Y". CTR là nút thắt — cùng chủ đề, chỉ khác cách trình bày là lệch 5–10 lần (nghịch lý Zod).

**Quy trình A/B:** sửa cả title + thumbnail cùng lúc trong Studio → chờ 7–14 ngày → so impressions CTR trước/sau trong YouTube Studio (Analytics → Reach). Nếu CTR mới < 2% sau 2 tuần, thử option thumbnail kế tiếp.

---

# ✅ CHỐT — bản final để gen (chốt 16/12/2026)

Workflow: gen ảnh base bằng prompt dưới đây trong **Nano Banana 2 / Flow, x4 resolution, 16:9** → typeset chữ bằng Canva theo text spec → check bản thu nhỏ 320×180 → upload trong Studio.

**Quy tắc chữ trên thumbnail (áp dụng cho mọi option, kể cả fallback bên dưới):** tối đa 2 dòng · đúng 1 từ/cụm chủ đạo cỡ lớn nhất · badge nếu có ≤ 2 từ · tổng ≤ 6 từ. Test cuối cùng: thu nhỏ còn 320×180, nhìn trong 2 giây phải hiểu thông điệp.

## 1. Muse EP03 — chốt Option B "TÔI CHỈ DUYỆT"

**Title final (79 ký tự):**
> AI tự làm video YouTube thay tôi — mỗi sáng 1 short, tôi chỉ bấm Duyệt

**Prompt gen (dán vào Flow):**
```
A cinematic photograph, a developer's finger hovering over a large glowing green approve button on a dark monitor screen in a dark room, behind the button a grid of finished video thumbnails auto-generating in rows, subtle video frames and code text floating in the dark background, dramatic rim lighting in neon green, high contrast, deep shadows, vivid saturated neon colors, key visual positioned on the right side of the frame leaving empty dark space on the left third for text, 8k, 16:9, photorealistic, not cartoon or illustration.
```

**Text spec (Canva):** dòng 1 `AI LÀM 90%` (WHITE) · dòng 2 `TÔI CHỈ DUYỆT` (NEON GREEN `#00FF41` — chữ lớn nhất). Không badge.

## 2. 9Router EP02 — chốt Option A "MIỄN PHÍ trên terminal"

**Title final (67 ký tự — title cũ hứa "học" gây retention 18%, title mới khớp nội dung demo setup):**
> Claude Code MIỄN PHÍ qua 9Router — 5 phút setup, chưa trả đồng nào

**Prompt gen (dán vào Flow):**
```
A cinematic photograph, a dark terminal window glowing with a green success checkmark message as the hero element on the right side of the frame, a mechanical keyboard with green backlight in the foreground bokeh, a credit card lying face down at the desk edge, dark moody room, monitor glow illuminating the scene, neon green and cyan light on the desk, shallow depth of field, bokeh city lights through window, 8k, 16:9, photorealistic, high-end tech commercial style, empty dark space on the left third of the frame for text, not cartoon or illustration.
```

**Text spec (Canva):** dòng 1 `CLAUDE CODE` (WHITE, cỡ ~60% dòng 2) · dòng 2 `MIỄN PHÍ` (NEON GREEN, chữ lớn nhất — chữ chủ đạo duy nhất). Không badge — thông tin "không cần thẻ" để title nói thay.

## 3. Xóa Code Thừa EP02 — chốt Option A "50 đỏ vs 6 xanh"

**Title final (68 ký tự):**
> Đừng viết validate bằng if-else nữa — Zod thay 50 dòng trong 6 dòng

**Prompt gen (dán vào Flow):**
```
A cinematic photograph, one wide monitor in a dark room split visually into two halves on the right side of the frame: the left half of the screen showing a long dense wall of red highlighted code, the right half of the screen showing six short glowing green lines of code, dramatic contrast between red and neon green screen glow, dark moody desk with a mechanical keyboard blurred in the foreground, monitor glow illuminating the scene, 8k, 16:9, photorealistic, high contrast, empty dark space on the left third of the frame for text, not cartoon or illustration.
```

**Text spec (Canva):** dòng 1 `50 DÒNG` (WHITE, gạch ngang đỏ đậm) · mũi tên `→` nhỏ · dòng 2 `6 DÒNG` (NEON GREEN, lớn gấp rưỡi dòng 1) · badge `ZOD` (nền `#1a1a2e`, viền neon).

## 4. Xóa Code Thừa EP04 — chốt Option A "lịch sai ngày"

**Title final (64 ký tự — đổi hook từ đếm dòng sang nỗi sợ bug chung cho mọi dev):**
> Code ngày tháng của bạn đang có bug — date-fns sửa trong 5 dòng

**Prompt gen (dán vào Flow):**
```
A cinematic photograph, a dark room monitor as the hero element on the right side of the frame showing a calendar widget with one date glitching into a wrong red number, a red warning triangle glowing at the screen edge, a few lines of clean green code below the calendar, dark moody desk setup with a mechanical keyboard, monitor glow illuminating the scene, neon green and red screen accents, shallow depth of field, bokeh city lights through window, 8k, 16:9, photorealistic, high contrast, empty dark space on the left third of the frame for text, not cartoon or illustration.
```

**Text spec (Canva):** dòng 1 `CODE NGÀY` (WHITE, cỡ ~60%) · dòng 2 `ĐANG SAI` (NEON GREEN, chữ chủ đạo — ngắn, đấm mạnh hơn "ĐANG CÓ BUG"). Badge duy nhất: `5 DÒNG` (NEON GREEN nền `#1a1a2e`, tối đa 2 từ — chi tiết "date-fns sửa thế nào" để title nói).

---

### Checklist sau khi gen + typeset

- [ ] Mỗi ảnh gen ở x4, 16:9; nếu output ra kiểu tutorial-screenshot → thêm `cinematic lighting, film grain, anamorphic lens flare` vào prompt gen lại.
- [ ] Giữ bản base không chữ trước khi typeset (tái sử dụng A/B sau này).
- [ ] Neon glow chữ: layer nhân bản, blur 8–12px, opacity 60–70%; stroke đen 6–10px.
- [ ] Test bản thu nhỏ 320×180: chữ vẫn đọc được, không đè lên key visual.
- [ ] Upload cả title + thumbnail cùng lúc trong Studio; ghi ngày sửa vào bảng ở cuối file này.

**Typography (áp dụng cho cả 4):** canvas 1280×720 · font Anton (impact) hoặc JetBrains Mono · mỗi dòng 15–20% chiều cao frame (~110–140px), line spacing 0.85, text chiếm ~1/3 frame bên trái · neon glow: layer nhân bản blur 8–12px opacity 60–70% + stroke đen 6–10px · KHÔNG đè text lên mặt/key visual · thêm scan-line/noise texture nhẹ · typeset bằng Canva, giữ bản không chữ để tái sử dụng. Check cả bản thu nhỏ 320×180.

---

## 1. Muse EP03 — "Muse tự dựng short video tin tức mỗi ngày" (CTR 1,3% · 2.001 impressions)

Chẩn đoán: title chỉ mô tả khả năng ("tự dựng"), không có kết quả đo được hay cái gai tò mò. Viewer không thấy mình được gì trong 10 giây.

### Title mới (5 options)

1. ⭐ **AI tự làm video YouTube thay tôi — mỗi sáng 1 short, tôi chỉ bấm Duyệt**
2. Pipeline video tự động: tin → script → voice → render → upload, không mở Premiere
3. Để AI chạy kênh YouTube: 1 template, mỗi ngày 1 video mới, không đụng tay
4. Muse tự quay, tự dựng, tự đăng video — tôi duyệt trong 30 giây
5. Tự động hóa YouTube bằng AI: tin tức thành video hoàn chỉnh mỗi sáng

⭐ Option 1: có "AI" + kết quả cụ thể (mỗi sáng 1 short) + twist quyền kiểm soát ("tôi chỉ bấm Duyệt") — đúng định vị series "AI làm, người giữ quyền quyết định".

### Thumbnail

**Option A — "TỰ ĐỘNG MỖI SÁNG" (timeline tự chạy):**
- Image prompt: `A cinematic photograph of a dark room desk setup with a monitor showing a video editing timeline auto-rendering with a glowing progress bar, a second small screen showing a news feed, coffee cup steaming beside a mechanical keyboard, dark moody lighting, monitor glow illuminating the scene, neon green and cyan accents on the screens, shallow depth of field, bokeh city lights through window, 8k, photorealistic, like a high-end tech commercial.`
- Text spec: dòng 1 `AI TỰ LÀM` (trắng), dòng 2 `VIDEO YOUTUBE` (trắng), badge nhỏ `MỖI SÁNG 1 SHORT` (neon green viền, nền `#1a1a2e`).

**Option B — "NGƯỜI CHỈ DUYỆT" (nút duyệt to):**
- Image prompt: `A cinematic photograph of a developer's finger hovering over a large glowing green approve button on a dark screen, behind it a grid of finished video thumbnails auto-generating, dramatic rim lighting in neon green, code and video frames floating subtly in the dark background, high contrast, deep shadows, vivid neon colors, subject on the right leaving dark empty space on the left, 8k, 16:9, photorealistic.`
- Text spec: dòng 1 `AI LÀM 90%` (trắng), dòng 2 `TÔI CHỈ DUYỆT` (NEON GREEN — shock word).

**Option C — bot kênh tự chạy (số):**
- Image prompt: `A cinematic macro photograph of a mechanical keyboard in a dark room, on the monitor a YouTube Studio dashboard with an upload progress bar at 100% glowing green, small floating frames of news articles transforming into video clips, cyan and green neon reflections on the keycaps, dark moody background, city bokeh through window, 8k, photorealistic.`
- Text spec: dòng 1 `MỖI SÁNG` (trắng), dòng 2 `1 VIDEO MỚI` (NEON GREEN), badge `0 ĐỤNG TAY` (neon viền).

---

## 2. 9Router EP02 — "Học Claude Code MIỄN PHÍ trước khi trả tiền cho Claude — qua 9Router" (CTR 1,6% · retention 18,1%)

Chẩn đoán: CTR yếu + retention 18% = **title hứa "học" nhưng video là demo config 3 phút** — sai lệch kỳ vọng ở cả hai đầu. Title mới phải hứa đúng cái video có: setup nhanh, dùng thử không tốn đồng nào.

### Title mới (5 options)

1. ⭐ **Claude Code miễn phí qua 9Router — setup 5 phút, dùng thử trước khi trả 20 đô/tháng**
2. Dùng thử Claude Code không cần thẻ: 3 bước gắn 9Router vào terminal
3. Chưa nên mua Claude Pro? Dùng Claude Code miễn phí theo cách này
4. 1 API key gọi mọi AI: cho Claude Code chạy free qua 9Router
5. Claude Code trả 0 đô — hướng dẫn gắn 9Router vào CLI từ A đến Z

⭐ Option 1: giữ hook search "Claude Code miễn phí", thêm con số cụ thể 2 đầu (5 phút / 20 đô/tháng) — hứa đúng và khớp nội dung, sửa luôn retention.

### Thumbnail

**Option A — "MIỄN PHÍ" trên terminal:**
- Image prompt: `A cinematic photograph of a dark terminal window glowing with a green success message, a price tag sticker of zero dollars on the monitor bezel, mechanical keyboard with green backlight, dark moody desk setup, monitor glow illuminating the scene, neon green and cyan code on screen, shallow depth of field, bokeh city lights, 8k, photorealistic, high-end tech commercial style.`
- Text spec: dòng 1 `CLAUDE CODE` (trắng), dòng 2 `MIỄN PHÍ` (NEON GREEN, chữ lớn nhất), badge `SETUP 5 PHÚT` (neon viền).

**Option B — 0 ĐỒ với thẻ bị chặn:**
- Image prompt: `A cinematic photograph of a credit card lying face down next to a glowing monitor in a dark room, on screen a working AI coding assistant terminal session, a bold zero with neon green glow floating as a hologram above the card, dramatic rim lighting, deep shadows, high contrast, 8k, 16:9, photorealistic.`
- Text spec: dòng 1 `CLAUDE CODE` (trắng), dòng 2 `0 ĐÔ/THÁNG` (NEON GREEN), badge `KHÔNG CẦN THẺ` (neon viền).

**Option C — 1 key cho mọi AI:**
- Image prompt: `A cinematic photograph of a single glowing API key shaped like a physical key floating above a dark desk, five small monitor silhouettes around it each showing a different AI logo glow in green cyan and purple, dark moody background, neon reflections on the desk, dramatic rim lighting, city bokeh through window, 8k, photorealistic.`
- Text spec: dòng 1 `1 API KEY` (trắng), dòng 2 `MỌI MODEL AI` (trắng), badge `FREE` (NEON GREEN nền `#1a1a2e`).

---

## 3. Xóa Code Thừa EP02 — "Xóa 50 dòng if-else validate bằng 6 dòng Zod" (CTR 1,2–1,5%)

Chẩn đoán: Short cùng chủ đề 848 views +3 subs → chủ đề sống, trình bày bản dài chết. Title hiện tại nằm trong 10 kết quả search y hệt nhau về Zod; thumbnail nhiều khả năng là code screenshot trơn = vô hình ở 320×180.

### Title mới (5 options)

1. ⭐ **Đừng viết validate bằng if-else nữa — Zod thay 50 dòng trong 6 dòng**
2. 50 dòng if-else → 6 dòng Zod: ít code hơn, bug ít hơn, tặng kèm TypeScript type
3. Cách dev giỏi validate dữ liệu — 6 dòng Zod thay 50 dòng if-else
4. Validate form không cần if-else, và type TypeScript được tặng kèm
5. Xóa 50 dòng if-else validate bằng 6 dòng Zod — và 4 lỗi người mới hay dính

⭐ Option 1: mở bằng mệnh lệnh cấm đoán ("Đừng... nữa") — tạo cảm giác viewer đang làm sai ngay lúc đọc title, đúng pattern title có tension.

### Thumbnail

**Option A — before/after (50 đỏ vs 6 xanh):**
- Image prompt: `A cinematic photograph of a wide monitor in a dark room split into two halves: left half showing a long dense wall of red highlighted code scrolling, right half showing six short glowing green lines of code, dramatic contrast between red and neon green screen glow, dark moody desk, mechanical keyboard in foreground bokeh, 8k, photorealistic, high-end tech commercial.`
- Text spec: dòng 1 `50 DÒNG` (trắng, gạch đỏ), mũi tên, dòng 2 `6 DÒNG` (NEON GREEN, lớn hơn). Badge `ZOD` (neon viền).

**Option A là khuyến nghị duy nhất cần làm trước** — đối chiếu trực quan before/after là thứ Short cùng chủ đề đang thắng.

**Option B — đập if-else:**
- Image prompt: `A cinematic macro photograph of a mechanical keyboard keycap shattering into neon red fragments in a dark room, behind it a monitor with clean green syntax-highlighted code, dramatic rim lighting in green and red, deep shadows, high contrast, floating code text subtly in background, 8k, 16:9, photorealistic.`
- Text spec: dòng 1 `ĐỪNG VIẾT` (trắng), dòng 2 `IF-ELSE` (gạch đỏ đậm), dòng 3 badge `DÙNG ZOD` (NEON GREEN).

**Option C — type miễn phí:**
- Image prompt: `A cinematic photograph of a dark IDE screen showing a small green Zod schema block with a glowing TypeScript type inferred beside it, a golden gift box glow subtly in the corner of the screen, dark room with monitor glow, neon green and purple accents, shallow depth of field, bokeh city lights, 8k, photorealistic.`
- Text spec: dòng 1 `6 DÒNG ZOD` (NEON GREEN), dòng 2 `TYPE TẶNG KÈM` (trắng), badge `-44 DÒNG` (neon viền).

---

## 4. Xóa Code Thừa EP04 — "Xóa 19 dòng tự viết hàm ngày tháng bằng 5 dòng date-fns..." (CTR ~0% · 286 impressions)

Chẩn đoán: 286 impressions / 0 click = thumbnail-title tổ hợp **không ai hiểu đang bán gì** ở kích thước nhỏ. Chữ "19 dòng / 5 dòng" nhỏ, "date-fns" là từ khóa search yếu. Cần bán bằng cái gai phổ quát: **bug ngày tháng mọi dev từng dính** (nối chéo Temporal EP01 của series-javascript).

### Title mới (5 options)

1. ⭐ **Code ngày tháng của bạn đang có bug mà bạn chưa biết — date-fns sửa trong 5 dòng**
2. Đừng tự viết hàm ngày tháng nữa — date-fns làm trong 5 dòng, không sợ DST
3. Bug ngày tháng kinh điển của JavaScript — 5 dòng date-fns sửa hết
4. 19 dòng tự viết → 5 dòng date-fns: và 3 cái bẫy bạn tránh được
5. date-fns: xóa 19 dòng helper tự chế, tránh luôn bẫy tháng 0–11 của JS

⭐ Option 1: fear + curiosity áp dụng cho 100% dev (ai cũng viết hàm ngày tháng), không cần biết date-fns là gì trước khi click.

### Thumbnail

**Option A — lịch sai ngày (khuyến nghị):**
- Image prompt: `A cinematic photograph of a dark room monitor showing a calendar widget with a date glitching from 31 to a wrong number in red, beside it clean green code lines, a red warning badge glowing on the screen edge, dark moody desk setup, monitor glow illuminating a mechanical keyboard, neon green and red accents, shallow depth of field, bokeh city lights through window, 8k, photorealistic.`
- Text spec: dòng 1 `CODE NGÀY` (trắng), dòng 2 `ĐANG SAI` (đỏ đậm hoặc trắng gạch đỏ), badge `SỬA 5 DÒNG` (NEON GREEN viền).

**Option B — DST flip:**
- Image prompt: `A cinematic macro photograph of a clock face melting backwards on a dark screen showing code, hour digits glowing red shifting by one, green correct code below, dramatic neon lighting in green and red, deep shadows, high contrast, dark moody room, 8k, 16:9, photorealistic.`
- Text spec: dòng 1 `BUG Dst` (trắng, chữ DST viết hoa `DST`), dòng 2 `1 NGÀY LỆCH` (NEON GREEN), badge `DATE-FNS` (neon viền).

**Option C — đốt code cũ:**
- Image prompt: `A cinematic photograph of a monitor in a dark room showing old code being deleted with a glowing flame effect at the cursor, fresh green lines appearing below, dramatic orange and green rim lighting on the desk, deep shadows, high contrast, shallow depth of field, 8k, photorealistic.`
- Text spec: dòng 1 `ĐỪNG TỰ VIẾT` (trắng), dòng 2 `HÀM NGÀY` (trắng), badge `DATE-FNS 5 DÒNG` (NEON GREEN nền `#1a1a2e`).

---

## Thứ tự làm (đề xuất)

1. **date-fns EP04 trước** — đang tệ nhất (~0%), không có gì để mất.
2. **Muse EP03** — 2.001 impressions/tháng vẫn đang cháy tiền impressions; sửa được là views tăng ngay không cần quay gì.
3. **Zod EP02** — Option A before/after.
4. **9Router EP02** — sửa title khớp nội dung (sửa luôn retention), thumbnail Option A.

Sau khi sửa cả 4: cập nhật tiêu đề đã đăng trong `00-overview.md` + `00-plan.md` tương ứng, và ghi ngày sửa vào bảng dưới đây để đối chiếu CTR sau 14 ngày.

| Video | Ngày sửa | CTR trước | CTR sau (fill sau 14 ngày) |
|---|---|---|---|
| date-fns EP04 | | ~0% | |
| Muse EP03 | | 1,3% | |
| Zod EP02 | | 1,2–1,5% | |
| 9Router EP02 | | 1,6% | |
