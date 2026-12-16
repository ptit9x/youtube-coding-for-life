# Nguồn tin tức — EP01: Con bug 440 triệu đô (Knight Capital, 01/08/2012)

> Đã verify 16/12/2026 qua đọc trực tiếp SEC press release và Wikipedia. Dán link nguồn này vào **description video** khi đăng.

## Nguồn chính thống (dùng làm chuẩn số liệu)

| Nguồn | Link | Xác nhận điều gì |
|---|---|---|
| **SEC Press Release 2013-222** (16/10/2013) — vụ kiện chính thức đầu tiên theo Market Access Rule | https://www.sec.gov/newsroom/press-releases/2013-222 | 45 phút sau giờ mở cửa; 212 đơn hàng khách → hơn 4 triệu orders; giao dịch hơn 397 triệu cổ phiếu; lỗ **hơn 460 triệu đô** (số SEC); code defective từ 2005 (đoạn code bị di chuyển trong router); flag RLP kích hoạt nhầm; **97 email cảnh báo tự động trước giờ mở cửa, không ai xử lý**; phạt 12 triệu đô |
| **SEC Administrative Order (34-70694, PDF)** — văn bản đầy đủ của order | https://www.sec.gov/files/litigation/admin/2013/34-70694.pdf | Chi tiết kỹ thuật SMARS, Power Peg, RLP; chuỗi sự kiện đầy đủ — nguồn sâu nhất, cite khi bị hỏi |
| **Wikipedia — Knight Capital Group** | https://en.wikipedia.org/wiki/Knight_Capital_Group | SMARS; technician quên copy code RLP lên 1/8 server; Power Peg dừng khi "đếm đủ" nhưng code báo hoàn thành đã bị đổi sau khi deprecated → gửi orders vô hạn; 154 cổ phiếu; giá Wizzard Software $3.50 → $14.76; **pre-tax loss $440 triệu** (số công ty); cổ phiếu rơi >70%; 05/08/2012 gọi vốn ~400 triệu đô cứu viện (Jefferies dẫn đầu, mua 125 triệu); thỏa thuận bán cho Getco tháng 12/2012, hoàn tất 07/2013 thành KCG Holdings; công ty thành lập 1995 |

## Nguồn báo chí đương thời

| Nguồn | Link / cách tìm | Dùng cho |
|---|---|---|
| **NYT DealBook (02/08/2012)** — "Knight Capital Says Trading Glitch Cost It $440 Million" | https://dealbook.nytimes.com/2012/08/02/knight-capital-says-trading-mishap-cost-it-440-million | Nguồn gốc con số 440 triệu mà script dùng |
| Reuters (01/08/2012) — "Error by Knight Capital rips through stock market" | Bản gốc archived; tìm theo tên trên reuters.com, dùng bản archive nếu chết | Bối cảnh ngày xảy ra, thị trường hỗn loạn |
| Reuters — "Knight trading loss shows cracks in equity markets" | https://www.reuters.com/article/business/knight-trading-loss-shows-cracks-in-equity-markets-idUSBRE87203X | Xác nhận "440 triệu trong 45 phút" |
| Reuters — "Knight's future in balance after trading disaster" | https://www.reuters.com/article/business/knights-future-in-balance-after-trading-disaster-idUSDEE8710KG | Cảnh suýt phá sản |
| AP (05/08/2012) — "Cost of glitch for Knight Capital: $440 million" (Rexrode & Gogoi) | Tìm theo tên | Số 440 triệu đô |
| CNBC (05/08/2012) — "Knight Close to Deal to Raise $400 Million From Investors" | Tìm theo tên | Cảnh cứu viện 400 triệu đô |
| WSJ (08/08/2012) — "Loyalty, Profit Drive Knight Rescue" | Tìm theo tên | Chi tiết thương vụ cứu |

## Case study kỹ thuật (dùng để xây dựng diễn giải, không dùng làm nguồn số)

| Nguồn | Link | Giá trị |
|---|---|---|
| Doug Seven — "Knightmare: A DevOps Cautionary Tale" (17/04/2014) | https://dougseven.com/2014/04/17/knightmare-a-devops-cautionary-tale | Bài được cite rộng nhất trong giới DevOps; xác nhận Power Peg viết năm 2003 và chi tiết deploy 8 server (máy sót nằm ở NYMEX). **Lưu ý:** đây là bài phân tích cá nhân — số và mốc 2003 lấy từ đây phải ghi rõ là "theo bài phân tích của Doug Seven" nếu nhắc trong video |
| Henrico Dolfing — "The $440 Million Software Error at Knight Capital" | https://www.henricodolfing.ch/en/case-study-4-the-440-million-software-error-at-knight-capital | Tổng hợp timeline rõ ràng, tốt để đối chiếu |
| specbranch — "The Knight Capital Disaster" | https://specbranch.com/posts/knight-capital | Diễn giải kỹ thuật ngắn gọn |

## Bảng đối chiếu claim script ↔ nguồn

| Claim trong script | Nguồn xác nhận | Ghi chú |
|---|---|---|
| 01/08/2012, 45 phút đầu sau giờ mở cửa | ✅ SEC press release | |
| Lỗ ~440 triệu đô | ⚠️ Wikipedia/AP: pre-tax loss $440M; **SEC order ghi "more than $460M"** | Script dùng 440 (số công ty công bố, được AP dùng làm tiêu đề). Ghi chú trong description: "SEC order ghi hơn 460 triệu; 440 là con số công ty báo cáo". Nếu muốn dùng số SEC: sửa 2 chỗ trong script |
| 212 đơn hàng → 4 triệu+ executions, 397 triệu cổ phiếu | ✅ SEC press release | Script đã sửa (16/12/2026): bỏ câu "gần bốn tỷ đô" (không có nguồn), thay bằng "ba trăm chín mươi bảy triệu cổ phiếu" ✅ |
| 97 email cảnh báo trước giờ mở cửa, không ai đọc | ✅ SEC press release | Đã thêm vào script + shot list cảnh #8 (16/12/2026) ✅ |
| Power Peg viết 2003 | ⚠️ Chỉ có trong bài Doug Seven (secondary) | Script giữ được nhưng nếu lo thì đổi thành "năm hai nghìn không trăm lẻ" → hoặc bỏ năm, nói "từ đầu những năm hai nghìn" |
| Code defective từ 2005, Power Peg "không dùng nhưng để lại trong router" | ✅ SEC press release (đúng ý: "Although this function was not meant to be used, Knight left it in the router") | Script diễn giải "ngừng dùng nhưng không xóa" — khớp |
| Flag RLP tái sử dụng kích hoạt Power Peg | ✅ Wikipedia + SEC | |
| Deploy 8 server, trượt 1 | ✅ Wikipedia + Doug Seven | |
| Power Peg gửi orders vô hạn vì không bao giờ được ghi "hoàn thành" | ✅ Wikipedia | Script nói "không theo dõi vị thế" — khớp tinh thần, có thể chỉnh thành "không bao giờ ghi nhận hoàn thành" cho sát SEC/Wikipedia hơn |
| 97 email cảnh báo trước giờ mở cửa, không ai đọc | ✅ SEC press release | Đã thêm vào script (16/12/2026) ✅ |
| Công ty 17 năm tuổi (thành lập 1995) bị mua lại bởi Getco | ✅ Wikipedia | |
| Cổ phiếu rơi >70%, gọi vốn 400 triệu đô cứu viện | ✅ Wikipedia | Script chưa dùng — có thể thêm nếu muốn |
| Phạt 12 triệu đô, vụ kiện đầu tiên theo Market Access Rule | ✅ SEC press release | Chưa dùng trong script — thêm vào beat "hậu quả" nếu muốn |

## Việc còn thiếu trước khi đăng

- [x] Sửa câu "gần bốn tỷ đô" trong script → đã đổi thành "397 triệu cổ phiếu" (SEC xác nhận) — 16/12/2026
- [x] Thêm chi tiết 97 email cảnh báo vào script — 16/12/2026
- [ ] Chốt số thiệt hại dùng trong title/description (script dùng 440 — số công ty công bố; description phải ghi chú "SEC order ghi hơn 460 triệu")
- [ ] Test lại 3 link SEC/Wikipedia trước ngày đăng
- [ ] Test link sống của các bài Reuters/AP/WSJ (bản archive nếu bản gốc chết)
