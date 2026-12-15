# EP01 — 9Router: Gom ChatGPT, Claude, GLM Về 1 Endpoint Duy Nhất — Dùng Model Free Thoải Mái

> **Trạng thái:** ✅ Đã đăng YouTube — 2026-12-05
> **YouTube:** https://www.youtube.com/watch?v=yPxLX17fzfA
> **Playlist:** [AI Miễn Phí](https://www.youtube.com/playlist?list=PLKniGwl6vJ6I)
> **Thời lượng:** 6:58 (418s)
> **Tags:** `#9Router #LapTrinh #AI #CodeTips`
> **Thumbnail:** [thumbnail-published.jpg](file:///Users/richard/freelancer_videos/youtube-coding-for-life/series-9router/ep01-cai-dat-va-su-dung/thumbnails/thumbnail-published.jpg)
> **Ghi chú:** Đây là bản transcript + metadata khớp 100% với video đã đăng trên YouTube. Bản nháp kịch bản ban đầu được giữ nguyên tại [script.md](file:///Users/richard/freelancer_videos/youtube-coding-for-life/series-9router/ep01-cai-dat-va-su-dung/script.md).

---

## PART 1 — SCRIPT (BẢN ĐÃ ĐĂNG)

ChatGPT, Claude, GLM — thay nhau báo lỗi 429 hết quota. Gom hết về một cổng duy nhất: 9Router.

Đây là một AI gateway chạy ngay trên máy của bạn. Nó đứng giữa công cụ code và các nhà cung cấp AI, rồi đưa ra đúng một endpoint theo chuẩn OpenAI. Nghĩa là dù bên dưới bạn nối bao nhiêu provider, công cụ của bạn chỉ cần trỏ về một địa chỉ duy nhất.

Cài đặt chỉ cần một lệnh. Máy có sẵn Node.js thì chạy: npm install -g 9router. Tải xong, gõ 9router để khởi động. Server chạy ở cổng 20128, mở trình duyệt vào localhost:20128 là thấy dashboard. Lần đầu mở localhost có thể báo lỗi kết nối — đừng hoảng, server cần vài giây để khởi động, tải lại trang là vào được. Đăng nhập bằng mật khẩu mặc định mà dự án công bố công khai trong tài liệu của họ. Mặc định 9Router mở cổng ra toàn bộ mạng nội bộ, còn mật khẩu dashboard lại là mật khẩu mặc định ai cũng biết. Nên khi chạy thật, hãy thêm cờ host 127.0.0.1 để chỉ máy của bạn truy cập được, và đổi mật khẩu dashboard ngay trong lần đăng nhập đầu tiên.

Xong bước này là tới phần vui: nối provider. Cách nối thứ nhất là bằng API key, ví dụ với OpenRouter. Lên trang OpenRouter, tạo một API key mới — nhớ đặt hạn mức chi tiêu cho key, để có sự cố cũng không cháy túi. Quay lại 9Router, vào mục Nhà cung cấp, chọn OpenRouter, dán key vào và lưu. Vậy là xong: toàn bộ model trên OpenRouter giờ đi qua 9Router, và mọi công cụ của bạn chỉ cần dùng một key duy nhất của 9Router thay vì key của từng provider.

Cách nối thứ hai dành cho một trường hợp rất hay gặp: bạn có gói ChatGPT subscription trả phí hằng tháng, nhưng không có API key — mà mua thêm API key riêng thì lại tốn thêm một khoản nữa. 9Router xử lý bằng cách cho bạn đăng nhập thẳng bằng tài khoản ChatGPT: bấm Connect, đăng nhập và cấp quyền qua OAuth. Xong bước này, tài khoản subscription của bạn hoạt động gần như một tài khoản API key: các công cụ code cứ gọi qua 9Router, còn quota thì trừ vào gói subscription bạn đã trả tiền sẵn — không phát sinh thêm phí API riêng. Nối xong, danh sách model Codex hiện ra khá dài. Mẹo nhỏ: tắt bớt những model bạn không dùng, để lúc chọn model trong công cụ code khỏi rối. Trang Thống kê ngay bên cạnh cho thấy kết nối đã hoạt động.

Đây là những gì mình đã kết nối, đa phần là tài khoản Free.

Nối nhiều provider rồi thì dùng sao cho khéo? Câu trả lời là Combo. Một combo gom nhiều model thành một cái tên duy nhất, và 9Router có bốn chiến lược chia việc: Fallback — model chính sập thì tự nhảy sang model dự phòng; Round Robin — chia đều luân phiên; Smart Router — tự chọn model theo độ khó của việc; và Fusion — gộp nhiều model cùng lúc. Ở đây mình tạo combo tên free-router, toàn model miễn phí: Muse Spark bản 1.2 và 1.3 của OpenCode Free, DeepSeek V4.1 Flash và GLM 4.7 Flash của Ollama Cloud. Tạo xong, mình chuyển chiến lược sang Smart Router — nếu chỉ được chọn một chiến lược để dùng hằng ngày, mình chọn chính cái này: việc nhẹ nó tự đưa cho model rẻ và nhanh, việc khó mới đẩy lên model mạnh, mình khỏi phải ngồi chọn tay từng lần. Từ giờ trong công cụ code, mình chỉ chọn đúng một cái tên free-router — phần chọn model nào cho từng tác vụ, 9Router tự lo.

Nối nhiều tài khoản thì phải có chỗ xem hạn mức. Mục Theo dõi hạn mức hiện quota còn lại của từng provider — như gói GLM Coding ở đây: phiên 5 giờ mới dùng 1 trên 100, hạn mức tuần dùng 12 trên 100. Hết quota ở đâu, nhìn là biết ngay.

Một tính năng đáng tiền nữa là Token Saver. Phần RTK nén phần output của các công cụ trước khi gửi cho model — theo số liệu ngay trên giao diện, lượng input token giảm được 60 đến 90 phần trăm, mà token là tiền, giảm token là giảm chi phí thật. Ngoài RTK còn hai lớp nén nữa: Headroom nén ngữ cảnh — cần cài thêm một gói nhỏ trên máy; và Caveman nén phần trả lời của model với ba mức Lite, Full, Ultra. Ba lớp cộng lại, hoá đơn token nhẹ đi rõ rệt.

Giờ là phần quan trọng nhất: dùng thật. Trong VS Code, mình cài extension Zoo Code — một AI agent code ngay trong editor. Mở phần cài đặt của Zoo Code, tạo một profile mới tên 9router, và chọn loại nhà cung cấp là OpenAI Compatible — vì 9Router nói đúng chuẩn OpenAI. Profile này cần hai thứ: địa chỉ endpoint và API key. Key thì quay lại dashboard 9Router, vào mục Endpoint & Key, tạo một key mới tên Key for VS Code rồi sao chép. Đây là key nội bộ do 9Router cấp cho máy của bạn — nó chỉ có ý nghĩa trong máy này thôi. Quay lại VS Code: dán địa chỉ localhost:20128/v1, dán key vừa tạo, và ở ô model, chọn combo gemini-free-rounbin mà mình đã dựng ở phần trước. Lưu lại, chọn đúng cấu hình 9router cho chế độ Architect — xong, Zoo Code từ giờ chạy bằng model đi qua 9Router.

Thử việc thật luôn: mình mở một project có sẵn và ra lệnh — review source code này và lập kế hoạch sửa nếu thấy vấn đề tiềm ẩn. Zoo Code hỏi lại mình muốn review file nào trước — mình chọn router.tsx, file điều hướng trung tâm của app. Trong lúc nó chạy, qua dashboard nhìn là thấy request chạy qua 9Router thật: tổng số request tăng dần, lượng token được ghi lại đầy đủ theo từng model. Mọi thứ đi qua một cổng nên đo được hết ở một chỗ.

Kết quả review: Zoo Code kết luận không có bug chức năng nghiêm trọng, nhưng chỉ ra hai điểm cần gia cố trong cơ chế bảo vệ route. Mình gõ đúng hai chữ — do it — và nó chuyển sang tự sửa: chỉnh lại file route-guards, file điều hướng, rồi tự chạy lại toàn bộ test. Kết quả cuối cùng: 22 trên 22 test đạt, cả 5 việc trong kế hoạch hoàn thành — và chi phí hiển thị trên màn hình là 0 đồng, vì model dùng là model miễn phí trong combo. Tóm lại luồng làm việc: một endpoint, một key, model nào cũng cắm vào được — kể cả model miễn phí.

Nói cho công bằng, có hai điều cần nhớ. Một: các gói miễn phí luôn có hạn mức, và chính sách free của từng nhà cung cấp thay đổi khá thường xuyên — hôm nay miễn phí, vài tháng sau có thể khác. Hai: nối nhiều tài khoản vào một cổng là tính năng của 9Router, nhưng bạn vẫn nên dùng trong giới hạn điều khoản của từng nhà cung cấp.

Video sau, mình sẽ nối 9Router với Claude Code và khám phá luôn mục Công cụ còn lại. Nếu thấy hữu ích, đăng ký kênh để không bỏ lỡ. Cảm ơn bạn đã xem!

---

## PART 2 — CHAPTERS & METADATA YOUTUBE

### Chapters

| Thời gian | Chương |
|---|---|
| 00:00 | Mở đầu |
| 00:09 | Cài đặt 9Router |
| 01:15 | Connect OpenRouter |
| 01:44 | Connect ChatGPT |
| 02:33 | Những gì đã kết nối |
| 02:38 | Combo |
| 03:36 | Theo dõi hạn mức |
| 03:53 | Token Saver |
| 04:25 | Demo VS Code — Zoo Code |
| 06:27 | Lưu ý & kết |

### Mô tả đã đăng YouTube

```text
ChatGPT, Claude, GLM thay nhau báo lỗi 429 hết quota — còn bạn thì phải đổi key, đổi endpoint liên tục giữa các công cụ?
Video này hướng dẫn cài và dùng 9Router: một AI gateway chạy ngay trên máy của bạn, gom mọi nhà cung cấp AI về đúng một endpoint theo chuẩn OpenAI, để công cụ code chỉ cần trỏ về một cổng duy nhất.
Bạn sẽ xem trọn quy trình: cài 9Router bằng một lệnh, nối OpenRouter bằng API key, nối ChatGPT bằng chính tài khoản subscription, tạo combo toàn model free, theo dõi hạn mức, bật Token Saver và demo chạy thật trong VS Code với Zoo Code — request chạy qua 9Router và test đạt 22 trên 22.

Mã nguồn 9Router (mã nguồn mở, miễn phí):
https://github.com/decolua/9router

Nội dung video:
00:00 Mở đầu
00:09 Cài đặt 9Router
01:15 Connect OpenRouter
01:44 Connect ChatGPT
02:33 Những gì đã kết nối
02:38 Combo
03:36 Theo dõi hạn mức
03:53 Token Saver
04:25 Demo VS Code — Zoo Code
06:27 Lưu ý & kết

Lưu ý bảo mật quan trọng: mặc định 9Router mở cổng ra toàn bộ mạng nội bộ và dùng mật khẩu dashboard mặc định. Khi chạy thật, hãy chạy với --host 127.0.0.1 để chỉ máy của bạn truy cập được, và đổi mật khẩu dashboard ngay trong lần đăng nhập đầu tiên.

Video tiếp theo: nối 9Router với Claude Code và khám phá mục Công cụ. Đăng ký kênh Lập trình là cuộc sống để không bỏ lỡ nhé.

#9Router #LapTrinh #AI #CodeTips
```
