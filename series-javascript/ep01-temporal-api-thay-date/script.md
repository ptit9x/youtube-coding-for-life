# EP01 — Date Của JavaScript Tệ Suốt 30 Năm — Temporal API Sửa Hết Như Thế Nào?

> **Trạng thái:** ✅ Đã đăng YouTube — 2026-11-30
> **YouTube:** https://www.youtube.com/watch?v=ZMkqydgHZ24
> **Thời lượng:** 3:45 (225s)
> **Tags:** `#javascript #laptrinh #webdev #temporal`
> **Thumbnail:** [thumbnail.jpg](file:///Users/richard/freelancer_videos/youtube-coding-for-life/series-javascript/ep01-temporal-api-thay-date/assets/thumbnail.jpg) (clean base: [thumbnail-base.jpg](file:///Users/richard/freelancer_videos/youtube-coding-for-life/series-javascript/ep01-temporal-api-thay-date/assets/thumbnail-base.jpg))

---

## PART 1 — SCRIPT

Nếu bạn từng mất cả buổi chiều vì một cái bug ngày tháng trong JavaScript, bạn không cô đơn. Date — cái API xử lý ngày giờ có sẵn trong ngôn ngữ — đã bị chê suốt ba mươi năm, và tệ nhất là nó tệ một cách âm thầm: code vẫn chạy, không báo lỗi, chỉ là kết quả sai.

Tin tốt là JavaScript cuối cùng đã có người thay thế chính thức: Temporal, vừa đạt Stage 4 và sẽ vào chuẩn ES2027, và đã chạy sẵn trên Chrome, Firefox, Edge. Video này mình bày ra ba cái bug kinh điển nhất của Date, rồi cho Temporal sửa từng cái ngay trên code thật.

Chương một: Date tự sửa chính nó. Bug đầu tiên: Date có thể bị sửa tại chỗ. Bạn truyền một biến Date vào hàm, hàm đó gọi setDate, và biến gốc của bạn đổi luôn — không một lời cảnh báo. Trong demo này, deadline đang là ngày ba mươi mốt tháng một. Hàm cộng thêm bảy ngày ân hạn chạy xong, deadline gốc đã nhảy thành ngày bảy tháng hai.

Cùng việc đó với Temporal thì khác hẳn: mọi object của Temporal đều bất biến. Cộng trừ xong là ra một object mới, object cũ nguyên vẹn. Deadline vẫn là ngày ba mươi mốt tháng một, còn kết quả cộng bảy ngày nằm ở một biến mới: ngày bảy tháng hai.

Chương hai: tháng từ không đến mười một, và cú cộng tháng thần thánh. Bug thứ hai là huyền thoại: trong Date, tháng chạy từ không đến mười một. Tháng một là số không. Chỉ cần quên một lần là lệch nguyên một tháng. Nhưng còn đau hơn là cộng tháng vào ngày cuối tháng: ngày ba mươi mốt tháng một cộng một tháng, Date trả về ngày ba tháng ba — tháng hai bốc hơi, vì tháng hai không có ngày ba mươi mốt nên nó tràn sang tháng sau.

Temporal thì tháng tính từ một như người bình thường, và cộng tháng tự kẹp về ngày cuối tháng: ba mươi mốt tháng một cộng một tháng ra hai mươi tám tháng hai. Muốn nó báo lỗi thay vì tự kẹp cũng được — bạn là người quyết định, không phải thư viện đoán mò.

Chương ba: cùng một chuỗi ngày, mỗi trình duyệt hiểu một kiểu. Bug thứ ba: đưa cho Date một chuỗi ngày không đúng chuẩn ISO, mỗi trình duyệt hiểu một kiểu — nơi thì giờ địa phương, nơi thì UTC, nơi thì NaN. Cùng một code, chạy Chrome đúng, mở Safari sai. Temporal thì nghiêm: đúng định dạng mới nhận, sai là ném lỗi ngay tại chỗ. Thà lỗi to rõ ràng còn hơn sai âm thầm.

Chương bốn: Temporal không phải một class — nó là sáu kiểu dữ liệu. Thay đổi lớn nhất của Temporal là tư duy: thay vì một class Date ôm hết mọi thứ, nó tách thành từng kiểu cho từng việc. Ngày sinh nhật, ngày lễ — chỉ cần ngày, không giờ, không múi giờ: PlainDate. Giờ mở cửa hàng ngày: PlainTime. Ngày giờ trên form nhập liệu, chưa gắn múi giờ: PlainDateTime. Họp với người ở nước khác, cần múi giờ rõ ràng: ZonedDateTime. Thời điểm tuyệt đối để lưu log server: Instant. Và khoảng thời gian: Duration. Chọn đúng kiểu từ đầu là đã tránh được nửa số bug.

Chương năm: đếm ngày và đổi múi giờ — hai việc làm mỗi ngày. Hai việc dev làm hàng ngày: đếm còn bao nhiêu ngày, và đổi giờ họp sang múi giờ khác. Với Temporal, cả hai đều đọc như văn xuôi. Từ ngày hai mươi chín tháng mười một đến Giáng sinh là hai mươi sáu ngày — một dòng until. Cuộc họp chín giờ sáng giờ Hà Nội, đổi qua giờ New York là hai mươi mốt giờ tối hôm trước — ZonedDateTime tự lo phần múi giờ. Và khi gặp giờ tiết kiệm ánh sáng, cái khoảng hai giờ ba mươi sáng xảy ra hai lần hoặc không tồn tại, ZonedDateTime bắt bạn chọn cách xử lý rõ ràng, thay vì tự bịa một đáp án như Date.

Chương sáu: câu hỏi thực tế — bỏ thư viện ngày tháng được chưa? Câu hỏi thực tế: từ mai bỏ hết Moment, Day.js, date-fns được chưa? Câu trả lời thật: dự án mới, chạy trên Chrome, Firefox, Edge hoặc Node bản mới — dùng Temporal luôn được. Còn sản phẩm phải phục vụ người dùng Safari trên iPhone thì chưa: Safari mới có Temporal ở bản Technology Preview, bạn hoặc chờ, hoặc gắn polyfill chính chủ.

Nhưng hướng đi đã rõ: Temporal là chuẩn của ngôn ngữ, còn thư viện ngày tháng từ nay chỉ còn là giải pháp tạm. Date thì vẫn nằm đó, vì web không bao giờ xoá API cũ — nhưng code mới của bạn không còn lý do gì để khổ với nó nữa. Bạn còn đang dùng thư viện ngày tháng nào, hay vẫn sống chung với Date? Comment cho mình biết. Nếu nhiều bạn cần, video tới mình làm tiếp phần Temporal nâng cao. Đăng ký kênh Lập trình là cuộc sống để không lỡ video sau. Hẹn gặp lại.

---

## PART 2 — CHAPTERS & METADATA YOUTUBE

### Chapters

| Thời gian | Chương |
|---|---|
| 00:00 | Mở đầu — vì sao Date tệ suốt 30 năm |
| 00:29 | Chương 1: Date tự sửa chính nó |
| 01:00 | Chương 2: Tháng 0–11 và cú cộng tháng tràn |
| 01:33 | Chương 3: Parse chuỗi ngày — mỗi trình duyệt một kiểu |
| 01:55 | Chương 4: Sáu kiểu dữ liệu của Temporal |
| 02:24 | Chương 5: Đếm ngày và đổi múi giờ |
| 02:55 | Chương 6: Bỏ Moment, Day.js, date-fns được chưa? |

### Mô tả đã đăng YouTube

```text
Date của JavaScript đã bị chê suốt 30 năm: tháng tính từ 0, cộng một tháng vào ngày 31 thì tràn sang tháng sau, truyền object vào hàm là biến gốc bị sửa luôn mà không một lời cảnh báo. Temporal — API ngày giờ mới đạt TC39 Stage 4, dự kiến vào chuẩn ES2027 — sửa từng lỗi đó, và video này bày hết trên code thật.

Nội dung:
00:00 Mở đầu — vì sao Date tệ suốt 30 năm
00:29 Chương 1: Date tự sửa chính nó
01:00 Chương 2: Tháng 0–11 và cú cộng tháng tràn
01:33 Chương 3: Parse chuỗi ngày — mỗi trình duyệt một kiểu
01:55 Chương 4: Sáu kiểu dữ liệu của Temporal
02:24 Chương 5: Đếm ngày và đổi múi giờ
02:55 Chương 6: Bỏ Moment, Day.js, date-fns được chưa?

Mọi demo trong video đều được chạy thật bằng Node trước khi quay để kiểm chứng từng kết quả: deadline bị sửa thành ngày 7, 31/1 cộng 1 tháng thành 3/3 với Date nhưng thành 28/2 với Temporal, 29/11 đến Giáng sinh là 26 ngày, 9h sáng Hà Nội là 21h tối hôm trước ở New York.

Tài liệu tham khảo:
- TC39 Proposal Temporal: https://tc39.es/proposal-temporal/
- MDN — Temporal: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal
- TC39 — Finished Proposals: https://github.com/tc39/proposals/blob/main/finished-proposals.md

#javascript #laptrinh #webdev #temporal
```

---

## PART 3 — REFRESH CTR: THUMBNAIL, TITLE, DESCRIPTION & TAGS (v2 — 2026-12-14)

- **Thumbnail v2 (đã render 1280×720):** [thumbnail-v2.jpg](file:///Users/richard/freelancer_videos/youtube-coding-for-life/series-javascript/ep01-temporal-api-thay-date/assets/thumbnail-v2.jpg)
- **Ảnh nền sạch (không chữ):** [thumbnail-v2-base.jpg](file:///Users/richard/freelancer_videos/youtube-coding-for-life/series-javascript/ep01-temporal-api-thay-date/assets/thumbnail-v2-base.jpg)

### Titles (chọn #1 làm chính, #2–#3 để A/B test YouTube Studio)

1. **(Khuyên dùng — 63 ký tự):** `Tạm biệt new Date()! JavaScript đã có Temporal API — xem khác cỡ nào`
2. **(A/B Test — 64 ký tự):** `31/1 cộng 1 tháng = 3/3?! Vì sao JS phải thay new Date() bằng Temporal`
3. **(A/B Test — 65 ký tự):** `JavaScript chính thức thay thế Date sau 30 năm: Temporal API trong 4 phút`
4. `Đừng dùng new Date() nữa? Temporal API sửa sạch 3 bug kinh điển của JS`
5. `Temporal API trong JavaScript: Bỏ Moment, Day.js, date-fns được chưa?`

### SEO Description (copy-paste thẳng vào YouTube Studio)

```text
Trong JavaScript, lấy ngày 31/1 cộng thêm 1 tháng bằng new Date() ra... ngày 3/3! Truyền Date vào hàm là biến gốc bị sửa luôn không một lời cảnh báo. Sau 30 năm, JavaScript cuối cùng đã có Temporal API (TC39 Stage 4, ES2027) — chạy sẵn trên Chrome, Firefox, Edge. Video này test từng bug trên Node thật và trả lời thẳng: bỏ Moment, Day.js, date-fns được chưa?

✅ Trong 4 phút video này bạn sẽ nắm trọn:
• 3 bug kinh điển của new Date() chạy thật trên Node: tự mutate biến gốc, tháng 0–11 & tràn ngày 31/1 → 3/3, parse chuỗi mỗi trình duyệt một kiểu
• 6 kiểu dữ liệu mới của Temporal: PlainDate, PlainTime, PlainDateTime, ZonedDateTime, Instant, Duration
• Đếm ngày bằng 1 dòng .until() và đổi múi giờ Hà Nội ↔ New York tự xử lý DST
• Thực tế hỗ trợ trình duyệt hiện tại (Chrome, Firefox, Edge, Safari) — dự án nào dùng ngay được, dự án nào cần polyfill?

⏱️ Nội dung video:
00:00 Mở đầu — vì sao Date tệ suốt 30 năm
00:29 Chương 1: Date tự sửa chính nó
01:00 Chương 2: Tháng 0–11 và cú cộng tháng tràn
01:33 Chương 3: Parse chuỗi ngày — mỗi trình duyệt một kiểu
01:55 Chương 4: Sáu kiểu dữ liệu của Temporal
02:24 Chương 5: Đếm ngày và đổi múi giờ
02:55 Chương 6: Bỏ Moment, Day.js, date-fns được chưa?

📺 Xem tiếp liên quan:
▸ Trong lúc chờ Safari hỗ trợ Temporal — dùng date-fns ngay hôm nay: https://www.youtube.com/watch?v=RBoA9nBZbf4
▸ Series "Xóa Code Thừa — Viết Ít, Làm Nhiều": https://www.youtube.com/playlist?list=PLKTnfAn_Wq6w

🔗 Tài liệu tham khảo chính thức:
• TC39 Proposal Temporal: https://tc39.es/proposal-temporal/
• MDN Temporal Docs: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal
• TC39 Finished Proposals: https://github.com/tc39/proposals/blob/main/finished-proposals.md

Dự án hiện tại bạn đang dùng Date thuần, Day.js hay date-fns? Comment bên dưới nhé!

#javascript #temporal #webdev #es2027 #frontend #laptrinh #laptrinhlacuocsong
```

### YouTube Tags (copy-paste)

```text
temporal api javascript, javascript temporal, thay thế date javascript, new date javascript bug, javascript es2027, tc39 temporal, xử lý ngày giờ javascript, temporal vs dayjs, temporal vs date-fns, học javascript nâng cao, kiến thức javascript, frontend developer, web development, nodejs temporal, lập trình web, mẹo javascript, lập trình là cuộc sống
```
