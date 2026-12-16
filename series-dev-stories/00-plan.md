# SERIES DEV STORIES — Kể chuyện những con bug đắt giá nhất lịch sử

## Định vị series

Lane evergreen "Dev stories" trong AGENTS.md — kể lại các sự cố code thật, có số liệu thật, bài học vượt thời hạn video tool. Mỗi video đứng độc lập hoàn toàn (khán giả kênh 95% người mới — xem theo search/recommend, không theo series), 5–7 phút, nhịp 1 video/tháng làm đối trọng với content tool nhanh lỗi thời.

- **Kênh:** [@laptrinhlacuocsong](https://youtube.com/@laptrinhlacuocsong)
- **Sản xuất:** Host tự quay B-roll/diagram + tự thoại. Diagram vẽ Excalidraw dark mode. Không dùng footage AI.

## Nguyên tắc viết

- Sự thật là bất di bất dịch: dùng số liệu đã được sử sách chính thống xác nhận; số viết bằng chữ; nếu nguồn chênh lệch thì dùng khoảng ("khoảng bốn trăm triệu đô") và ghi nguồn trong description.
- Protagonist là con người (dev, team, công ty) — không nhân cách hoá bug thành quỷ dữ.
- Mỗi video kết bằng một câu evergreen duy nhất, không bài giảng ba đoạn.
- Không cần cross-link series tool; có thể nhắc đúng 1 lần nếu phục vụ bài học.

## Kho ý tưởng (đề xuất, theo mức độ chắc chắn số liệu)

| # | Chuyện | Sự cố chính | Trạng thái |
|---|---|---|---|
| EP01 | Knight Capital 2012 — con bug 440 triệu đô trong 45 phút | Code chết + flag tái sử dụng + deploy trượt 1/8 máy chủ | ✅ Script xong (`ep01-bug-440-trieu-do-45-phut/`) |
| EP02 | Ariane 5 1996 — 50 giây sau khi bay là nổ, nguyên nhân 1 dòng code cũ của Ariane 4 | Overflow khi convert 64-bit float sang 16-bit int | Chưa viết |
| EP03 | Mars Climate Orbiter 1999 — 125 triệu đô bay nhầm vì 2 đội dùng 2 đơn vị đo | Pound-force vs newton | Chưa viết |
| EP04 | Heartbleed 2014 — lỗi nhỏ nhất, hậu quả lớn nhất | Buffer over-read trong OpenSSL heartbeat | Chưa viết |
| EP05 | Therac-25 1985–87 — race condition lấy mạng người | Trả mỗi 4 ngày, thăm dò | Chưa viết |
| EP06 | Zillow 2021 — công ty nhà đất tự viết thuật toán mua nhà, thua lỗ >500 triệu đô, CEO rời ghế | Mô hình định giá iBuying lỗi thời sau COVID | Chưa viết |

## Chuẩn thư mục

```text
series-dev-stories/
├── 00-plan.md
└── ep01-bug-440-trieu-do-45-phut/
    ├── script.md
    ├── sources.md   ← bắt buộc mỗi tập: bảng claim ↔ nguồn, verified trước khi quay
    ├── assets/
    └── code/
```

## Kênh YouTube tham khảo — học cách kể chuyện (lập 16/12/2026)

> Mục đích: học **cấu trúc kể + nhịp dựng + cách giữ người xem**, KHÔNG học nội dung và tuyệt đối không copy visual của ai. Xem 2–3 video mỗi kênh, ghi chú 3 điều: giọng mở đầu 15 giây đầu, cách chuyển cảnh giữa các beat, cách xử lý kết.

### Nhóm 1 — cùng chủ đề (bug/thảm hoạ kỹ thuật) — học cấu trúc beat

| Kênh | Link | Tại sao tham khảo |
|---|---|---|
| **Bright Sun Films** | https://www.youtube.com/@BrightSunFilms | Series *Bankrupt* / *Cancelled* kể sự sụp đổ công ty đúng công thức 6 beat: mở bằng khoảnh khắc suy vong → quay ngược nguyên nhân → leo thang → kết cú lừa. Kinh điển của thể loại "công ty chết vì quyết định kỹ thuật" |
| **MagnatesMedia** | https://www.youtube.com/@MagnatesMedia | "Crazy but true" business stories dựng kiểu điện ảnh. Học được: cách nhét số liệu vào câu chuyện để số tự kể chuyện, không phải đọc bảng |
| **Fern** | https://www.youtube.com/@fern_hq | Deep dive cinematic, pacing chậm có chủ đích — gần với layer "trầm tĩnh" của kênh nhất trong nhóm này |

### Nhóm 2 — cùng khán giả (dev) — học góc nhìn + ngôn ngữ

| Kênh | Link | Tại sao tham khảo |
|---|---|---|
| **Low Level** | https://www.youtube.com/@LowLevelTV | Dev storytelling cho developer: security stories, code disasters. Khán giả giống hệt target — học cách đặt vấn đề cho dev không bị thấy "giảng bài" |
| **The Primeagen** | https://www.youtube.com/@ThePrimeagen | Không phải storytelling thuần, nhưng giọng "senior kể chuyện" tự nhiên nhất YouTube — tham khảo cách dùng humor đúng liều |

### Lưu ý khi học

- 4 kênh trên đều nói tiếng Anh — **kênh VN chưa ai làm đúng thể loại này** (đã search 16/12/2026: không có kênh Việt kể chuyện bug/thảm hoạ kỹ thuật dạng documentary). Đây vừa là cơ hội (khoảng trống thị trường), vừa nghĩa là phải tự dịch chất giọng "senior kể chuyện lúc ngồi cafe" theo chuẩn riêng của kênh, không có khuôn mẫu tiếng Việt để bắt chước.
- Không copy narration style của kênh nào — AGENTS.md đã có tone 4 layer riêng. Chỉ học **nhịp**: mỗi bao lâu có 1 thông tin mới, im lặng dùng ở đâu, số liệu xuất hiện khi nào.
- Kênh nghiên cứu hay: khi 1 video nào hay, ghi lại timestamp 4 beat chính vào `assets/note.md` của tập tương ứng.

## Nguồn khởi điểm cho các tập sau (verify link khi viết script)

| Tập | Tài liệu gốc chính thống | Nguồn phụ chất lượng |
|---|---|---|
| EP02 Ariane 5 | ESA Inquiry Board Report Flight 501 (1996) — tên chính thức "Ariane 5 Flight 501 Failure: Report by the Inquiry Board", tìm trên site ESA | Bài phân tích của Tony Hoare / các case study software engineering |
| EP03 Mars Climate Orbiter | "Mars Climate Orbiter Mishap Investigation Board Phase I Report" (10/11/1999, NASA) — có bản PDF công khai | NASA LLIS lessons-learned; coverage NASA/JPL thời đó |
| EP04 Heartbleed | OpenSSL advisory (14/04/2014); https://heartbleed.com — trang chính thức của Codenomicon | Whitepaper Codenomicon "The Heartbleed Bug"; blog Cloudflare về keys bị leak |
| EP05 Therac-25 | Nancy Leveson — "An Investigation of the Therac-25 Accidents" (IEEE Computer, 07/1993), bản PDF tại https://sunnyday.mit.edu/papers/therac.pdf | Bài của Analog Devices case study / SAFE design principles |
| EP06 Zillow | Zillow Group Q3 2021 shareholder letter (11/2021) — công bố đóng bộ phận iBuying; earnings call cùng kỳ | Coverage Reuters/WSJ 11/2021; bài phân tích HouseFresh / business press |

> Quy ước: khi viết script tập nào, tạo `sources.md` trong thư mục tập đó theo mẫu của EP01 — đọc trực tiếp tài liệu gốc, từng claim trong script phải trỏ về nguồn cụ thể.
