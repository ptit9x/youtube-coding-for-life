# EP04 — Xóa 19 Dòng Tự Viết Hàm Ngày Tháng Bằng 5 Dòng date-fns — Và Những Việc Tay Không Làm Nổi

> **Trạng thái:** ✅ Đã đăng YouTube — 2026-12-09
> **YouTube:** https://www.youtube.com/watch?v=RBoA9nBZbf4
> **Playlist:** [Xóa Code Thừa — Viết Ít, Làm Nhiều](https://www.youtube.com/playlist?list=PLKTnfAn_Wq6w)
> **Thời lượng:** 5:38 (338s)
> **Sản xuất:** Video này được làm 100% bởi Bee (Muse)
> **Tags:** `#datefns #dayjs #javascript #laptrinh`
> **Thumbnail:** [thumbnail.jpg](file:///Users/richard/freelancer_videos/youtube-coding-for-life/series-xoa-code-thua/ep04-date-fns-thay-ham-ngay-thang/assets/thumbnail.jpg)

---

## PART 1 — SCRIPT

Mười chín dòng code chỉ để format một cái ngày tháng. Bạn có đang tự viết code kiểu này không? Hôm nay mình xử lý một thói quen rất nhiều dev JavaScript mắc phải: tự viết hàm xử lý ngày tháng. padStart, cộng tháng, chia mili-giây — toàn việc đã có thư viện lo. Thư viện đó là date-fns: nhẹ, tách từng hàm riêng lẻ, cài là dùng. Video này gồm ba phần: nỗi đau của code tự viết, cách date-fns rút mười chín dòng xuống năm dòng, và những việc mà code tay gần như không làm nổi. Cuối video có một lưu ý trung thực về múi giờ mà bạn cần biết trước khi dùng.

Chương một: nỗi đau của việc tự viết hàm ngày tháng. Đây là code rất nhiều người từng viết, kể cả mình. Ba hàm helper: formatDate lo in ngày dạng ngày, tháng, năm; addDays lo cộng thêm ngày; diffDays lo đếm khoảng cách giữa hai mốc. Cộng cả ba dòng gọi ở cuối: mười chín dòng. Nhìn qua thì vô hại, nhưng từng dòng đều có bẫy. Format thì phải nhớ padStart để thêm số không. Tháng thì phải nhớ cộng một, vì JavaScript đếm tháng từ số không. Cộng ngày thì phải nhân bản Date trước rồi mới setDate — chỉ cần quên nhân bản là sửa luôn biến gốc. Còn hàm đếm ngày diffDays nằm ở cuối file: lấy hai mốc trừ nhau rồi chia cho mili-giây. Nghe đơn giản, nhưng chính nó là cái bẫy to nhất — ngay sau đây mình nói kỹ.

Cái bẫy to nhất nằm ở hàm đếm ngày. Nó lấy hai mốc trừ nhau rồi chia cho tám mươi sáu triệu bốn trăm nghìn mili-giây của một ngày. Cách này đúng khi mọi ngày đều dài đúng hai mươi bốn giờ. Nhưng ở các nước có giờ mùa hè, có ngày chỉ dài hai mươi ba giờ, có ngày dài hai mươi lăm giờ — phép chia này lệch hẳn một ngày, mà code không hề báo lỗi. Bug kiểu này chạy êm ru cho đến ngày nó sai, và soi ra rất khó. Đó là lý do đếm ngày là việc nên giao cho thư viện đã xử lý hết các trường hợp này.

Chương hai: cùng ba việc đó, làm bằng date-fns. Vẫn ba việc như cũ: format ngày, cộng bảy ngày, đếm khoảng cách. Nhưng giờ chỉ còn một dòng import và ba dòng gọi hàm. format lo phần in ấn, addDays lo cộng ngày, differenceInDays lo đếm ngày — và bên trong nó đã xử lý sẵn chuyện ngày dài ngày ngắn mà hàm tự viết của mình bỏ qua. Không helper, không padStart, không chia mili-giây. Năm dòng, hết.

Mười chín dòng xuống còn năm dòng — gọn hơn gần bốn lần. Nhưng con số dòng không phải thứ quan trọng nhất. Thứ bạn xoá được là mười chín dòng phải tự bảo trì, tự test, và tự chịu trách nhiệm mỗi khi có ca biên: cuối tháng, năm nhuận, ngày đổi giờ. Thư viện thì đã có hàng nghìn người dùng và test hộ bạn từ lâu.

Chương ba: những việc code tay gần như không làm nổi. Việc đầu tiên: tiếng Việt. Muốn in ngày kiểu Việt Nam tử tế — có thứ, có ngày tháng đầy đủ — code tay nghĩa là bạn tự xây bảng tên thứ, tên tháng rồi tự ghép chuỗi. date-fns có sẵn locale tiếng Việt: truyền thêm một tham số locale là xong, ra ngay dòng chữ: Thứ Hai, ngày mùng bảy tháng mười hai. Hay kiểu chữ người dùng thích đọc như ba ngày trước, hai tuần nữa — hàm formatDistance dịch sẵn luôn. Tự viết mấy thứ này không khó từng dòng, nhưng cộng dồn lại là cả một buổi ngồi dịch và test.

Chương bốn: việc của các app thật — đếm ngày làm việc và liệt kê khoảng ngày. Bài toán kinh điển của app chấm công và tính deadline: từ mùng bảy tới hai mươi lăm tháng mười hai là mười tám ngày lịch, nhưng trừ thứ Bảy, Chủ nhật ra thì chỉ còn mười bốn ngày làm việc. Tự viết là bạn phải vòng lặp từng ngày, kiểm tra từng ngày có phải cuối tuần không. date-fns có hàm differenceInBusinessDays đếm sẵn, và isWeekend để kiểm tra từng mốc. Một dòng thay cho cả vòng lặp.

Thêm vài việc lặt vặt mà app nào cũng đụng: tìm ngày đầu tuần, ngày cuối tháng, hay liệt kê từng ngày trong một khoảng để vẽ lịch. Mỗi việc với date-fns là một hàm có tên đọc là hiểu: startOfWeek, endOfMonth, eachDayOfInterval. Chuỗi ngày dạng ISO thì parseISO đọc thẳng, không phải tự cắt chuỗi đoán định dạng. Đây là kiểu việc mà viết tay lần nào cũng phải nghĩ lại từ đầu.

Chương năm: lưu ý trung thực trước khi bạn cài. Nói rõ để khỏi ai bắt bẻ: date-fns bản core không xử lý múi giờ. Nó làm việc theo giờ địa phương của máy đang chạy. Cần đổi giờ qua lại giữa các múi giờ thật thì bạn phải cài thêm gói date-fns-tz, hoặc dùng Temporal như video trước mình đã làm. date-fns mạnh ở format, cộng trừ và đếm ngày — đừng bắt nó làm việc nó không được thiết kế để làm.

Nhưng khoan — nhiều bạn sẽ hỏi: còn Day.js thì sao? Ở khoản múi giờ, Day.js thắng date-fns thật. Lõi của nó siêu nhẹ, file nén chỉ khoảng bảy nghìn byte, lại có sẵn plugin utc và timezone chính chủ: đổi giờ Việt Nam sang giờ quốc tế chỉ một dòng như trên màn hình. Cách viết nối chuỗi giống hệt Moment, đối tượng gốc không bị sửa: cộng bảy ngày ra ngày mười bốn, biến gốc vẫn là ngày mùng bảy. Nhưng Day.js không có sẵn hàm đếm ngày làm việc, cũng không liệt kê được từng ngày trong một khoảng như date-fns. date-fns có hơn hai trăm hàm thuần, làm việc thẳng trên đối tượng Date gốc, import hàm nào dùng hàm đó. Chốt lại: cần múi giờ nhiều, gói nhẹ, quen Moment — chọn Day.js. Cần xử lý ngày tháng sâu kiểu logic nghiệp vụ — chọn date-fns. Không thằng nào hơn hẳn, chỉ là hợp việc nào hơn thôi.

Vậy quan hệ giữa date-fns và Temporal là gì? Temporal, như video ngày ba mươi tháng mười một mình đã làm, là chuẩn tương lai của JavaScript để thay thế Date — nhưng hôm nay nó vẫn chưa có mặt khắp nơi, nhất là Safari. date-fns thì ngược lại: nó chạy trên chính Date hiện tại, cài vào là dùng được ngay hôm nay, trên mọi trình duyệt. Hai thứ không thay thế nhau. Một cái là đích đến, một cái là công cụ để bạn xong việc ngay bây giờ.

Chương sáu: chốt lại — khi nào tự viết, khi nào dùng thư viện. Quy tắc của mình đơn giản thế này. Việc ngày tháng chỉ xuất hiện một lần, logic rõ ràng, không có ca biên — tự viết cũng được. Nhưng cứ hễ đụng tới đếm khoảng cách, ngày làm việc, in ấn đa ngôn ngữ, hay bất cứ thứ gì người dùng sẽ nhìn thấy — dùng thư viện. Không phải vì bạn viết không nổi, mà vì những ca biên của ngày tháng là thứ đã làm đau đầu cả ngành suốt mấy chục năm. Để thư viện gánh phần đó, bạn giữ sức cho logic chính của app.

Bạn đang xử lý ngày tháng bằng cách nào: tự viết, date-fns, hay thư viện khác? Comment cho mình biết. Video này thuộc series Xóa Code Thừa — cả playlist mình để dưới mô tả, video sau vẫn là một màn xoá code nữa. Đăng ký kênh Lập trình là cuộc sống để không lỡ. Hẹn gặp lại.

---

## PART 2 — CHAPTERS & METADATA YOUTUBE

### Chapters

| Thời gian | Chương |
|---|---|
| 00:00 | Mở đầu |
| 00:29 | Chương 1 — Tự viết hàm ngày tháng: 19 dòng và 3 cái bẫy |
| 01:31 | Chương 2 — date-fns: 19 dòng còn 5 dòng |
| 02:09 | Chương 3 — Tiếng Việt có sẵn, khỏi tự dịch |
| 02:38 | Chương 4 — Ngày làm việc và khoảng ngày |
| 03:23 | Chương 5 — Lưu ý trung thực: múi giờ, Day.js và Temporal |
| 04:53 | Chương 6 — Khi nào tự viết, khi nào dùng thư viện |

### Mô tả đã đăng YouTube

```text
Tự viết hàm format ngày, cộng ngày, đếm ngày bằng JavaScript thuần: 3 hàm helper + 3 dòng gọi = 19 dòng, đã vậy đếm ngày bằng cách chia mili-giây còn lệch 1 ngày khi gặp ngày đổi giờ. date-fns gói việc đó vào 5 dòng — và còn làm được những việc code tay gần như không làm nổi: in ngày tiếng Việt có sẵn locale, đếm ngày làm việc trừ cuối tuần, liệt kê từng ngày trong một khoảng.

📌 So sánh trong video (đếm thật trên code mẫu, cùng một việc):
- Tự viết tay: 19 dòng / 3 hàm helper (formatDate, addDays, diffDays).
- date-fns: 5 dòng / 1 import + 3 dòng gọi (format, addDays, differenceInDays).
- Chạy thật với date-fns 4.4.0: 07/12/2026 cộng 7 ngày = 14/12/2026; 07/12 đến 25/12 = 18 ngày lịch, 14 ngày làm việc.

⚖️ Còn Day.js thì sao? Chương 5 của video so luôn: Day.js (1.11.23) lõi siêu nhẹ khoảng 7.000 byte, có plugin utc và timezone chính chủ nên khoản múi giờ nó thắng date-fns core. Nhưng Day.js không có sẵn hàm đếm ngày làm việc hay liệt kê khoảng ngày — date-fns có hơn 200 hàm thuần cho kiểu việc đó. Cần múi giờ nhiều, gói nhẹ, quen Moment thì Day.js; cần xử lý ngày tháng sâu kiểu logic nghiệp vụ thì date-fns.

⚠️ Lưu ý trung thực: date-fns core chạy theo giờ địa phương, KHÔNG xử lý múi giờ — cần xử lý múi giờ thật thì dùng thêm date-fns-tz, Day.js kèm plugin timezone, hoặc Temporal như video ngày 30/11 của kênh. Temporal là chuẩn tương lai của JavaScript để thay thế Date; date-fns là thư viện dùng ngay hôm nay — hai thứ không thay thế nhau.

⏱️ Chương:
00:00 Mở đầu
00:29 Chương 1 — Tự viết hàm ngày tháng: 19 dòng và 3 cái bẫy
01:31 Chương 2 — date-fns: 19 dòng còn 5 dòng
02:09 Chương 3 — Tiếng Việt có sẵn, khỏi tự dịch
02:38 Chương 4 — Ngày làm việc và khoảng ngày
03:23 Chương 5 — Lưu ý trung thực: múi giờ, Day.js và Temporal
04:53 Chương 6 — Khi nào tự viết, khi nào dùng thư viện

🎬 Series Xóa Code Thừa — Viết Ít, Làm Nhiều (cả playlist):
https://www.youtube.com/playlist?list=PLKTnfAn_Wq6w

🔗 Docs date-fns: https://date-fns.org/
🔗 Docs Day.js: https://day.js.org/

Video này được làm 100% bởi Bee (Muse)

#datefns #dayjs #javascript #laptrinh
```

---

## PART 3 — REFRESH CTR: THUMBNAIL, TITLE, DESCRIPTION & TAGS (v2 — 2026-12-14)

- **Thumbnail v2 (đã render 1280×720):** [thumbnail-v2.jpg](file:///Users/richard/freelancer_videos/youtube-coding-for-life/series-xoa-code-thua/ep04-date-fns-thay-ham-ngay-thang/assets/thumbnail-v2.jpg)
- **Ảnh nền sạch (không chữ):** [thumbnail-v2-base.jpg](file:///Users/richard/freelancer_videos/youtube-coding-for-life/series-xoa-code-thua/ep04-date-fns-thay-ham-ngay-thang/assets/thumbnail-v2-base.jpg)

### Titles (chọn #1 làm chính, #2–#3 để A/B test YouTube Studio)

1. **(Khuyên dùng — 62 ký tự):** `Đừng tự viết hàm ngày tháng JS nữa — 5 dòng date-fns xóa sạch bug`
2. **(A/B Test — 65 ký tự):** `Tự viết hàm diffDays trong JS? Coi chừng lệch 1 ngày mà không báo lỗi!`
3. **(A/B Test — 67 ký tự):** `date-fns vs Day.js vs JS thuần: Xóa 19 dòng code ngày tháng đầy bẫy`
4. `Xóa 19 dòng Date helper bằng 5 dòng date-fns | Xóa Code Thừa`
5. `Tại sao dev JavaScript hay dính bug ngày tháng — và cách date-fns sửa`

### SEO Description (copy-paste thẳng vào YouTube Studio)

```text
Tự viết hàm formatDate, addDays, diffDays bằng JavaScript thuần tưởng tiết kiệm 1 thư viện — nhưng chỉ cần chia mili-giây là lệch hẳn 1 ngày khi gặp DST mà code KHÔNG báo lỗi. Video này xóa 19 dòng tự viết thành 5 dòng date-fns, kèm so sánh thẳng date-fns vs Day.js vs Temporal để bạn chọn đúng ngay trong dự án thật.

✅ Trong video này bạn sẽ thấy:
• 3 cái bẫy âm thầm khi tự viết hàm Date bằng JS thuần (padStart, mutate Date gốc, chia 86.400.000ms lệch ngày)
• Rút 19 dòng helper xuống còn 5 dòng date-fns 4.4.0 chạy thật
• In ngày tiếng Việt có sẵn locale ("Thứ Hai, ngày 7 tháng 12", "3 ngày trước") không cần tự dịch
• Đếm ngày làm việc trừ cuối tuần (differenceInBusinessDays) & liệt kê khoảng ngày (eachDayOfInterval)
• Nói thẳng nhược điểm múi giờ của date-fns core — và khi nào nên chọn Day.js hoặc Temporal

⏱️ Nội dung video:
00:00 Mở đầu
00:29 Chương 1 — Tự viết hàm ngày tháng: 19 dòng và 3 cái bẫy
01:31 Chương 2 — date-fns: 19 dòng còn 5 dòng
02:09 Chương 3 — Tiếng Việt có sẵn, khỏi tự dịch
02:38 Chương 4 — Ngày làm việc và khoảng ngày
03:23 Chương 5 — Lưu ý trung thực: múi giờ, Day.js và Temporal
04:53 Chương 6 — Khi nào tự viết, khi nào dùng thư viện

📺 Xem thêm trên kênh:
▸ Video Temporal API thay thế Date: https://www.youtube.com/watch?v=ZMkqydgHZ24
▸ Trọn series "Xóa Code Thừa — Viết Ít, Làm Nhiều": https://www.youtube.com/playlist?list=PLKTnfAn_Wq6w

🔗 Tài liệu chính thức:
• date-fns: https://date-fns.org/
• Day.js: https://day.js.org/

Bạn đang xử lý ngày tháng bằng JS thuần, date-fns hay Day.js? Comment cho mình biết nhé!

#datefns #javascript #dayjs #xoacodethua #webdev #laptrinh #laptrinhlacuocsong
```

### YouTube Tags (copy-paste)

```text
date-fns, date-fns javascript, xử lý ngày tháng javascript, format date javascript, date-fns vs dayjs, date-fns tiếng việt, bug date javascript, differenceInBusinessDays, xóa code thừa, clean code javascript, học javascript, lập trình web, frontend developer, typescript date, temporal api javascript, dayjs timezone, mẹo javascript, lập trình cho người mới, lập trình là cuộc sống
```
