# SERIES MUSE AI — AI LÀM, NGƯỜI GIỮ QUYỀN QUYẾT ĐỊNH

## Định vị series

Series hướng dẫn dùng Muse như một AI agent có kiểm soát. Mỗi tập giải quyết một workflow thật, có dữ liệu thật và bước kiểm chứng cuối cùng.

Điểm khác biệt của series không phải “AI bấm được bao nhiêu nút”. Điểm khác biệt là host luôn giữ context, quyền duyệt và trách nhiệm.

## Workflow bắt buộc trong mọi tập

1. **Yêu cầu:** Nêu mục tiêu, context và giới hạn quyền.
2. **Plan:** Muse trình bày cách làm trước khi hành động.
3. **Review:** Host đọc plan, kiểm tra nguồn, file, quyền và tác động.
4. **Approve:** Host xác nhận hành động cụ thể.
5. **Thực hiện:** Muse thao tác; đoạn chờ được tua nhanh và có narration.
6. **Kiểm chứng:** Mở nền tảng thật, xem diff hoặc chạy test. Không dùng lời xác nhận của AI làm bằng chứng.

## Roadmap

| Tập | Trạng thái | Chủ đề | Outcome chính | Cầu nối |
|---|---|---|---|---|
| EP01 | ✅ Đã đăng 2026-11-01 | Quản lý Facebook Page và YouTube với Muse | Đọc số liệu, tạo draft, upload Short và comment; người giữ quyền publish | Muse làm được việc trên nhiều nền tảng. Nhưng có cần ngồi trước máy không? |
| EP02 | ✅ Đã đăng 2026-11-09 | Điều khiển Muse từ điện thoại | Giao việc trên điện thoại, tiếp tục trên Mac/WhatsApp, theo dõi task chạy nền và kiểm chứng | Khi workflow không còn phụ thuộc thiết bị, Muse có thể đồng hành với một project code không? |
| EP03 | ✅ Đã đăng 2026-11-11 | Muse tự dựng short video tin tức | Template + Remotion + TTS → short video tự động mỗi sáng | Muse có máy riêng render video. Tập sau tổng hợp toàn bộ use case. |
| EP04 | ✅ Đã đăng 2026-11-23 | Vibe coding với Muse Spark | Build dashboard nhỏ theo workflow plan → review → implement → test | URL: https://www.youtube.com/watch?v=Gku_JItpozQ (6:22) |
| EP05 | ✅ Đã đăng 2026-12-16 | Muse Board: YouTube Channel Health Dashboard & chiến lược bật kiếm tiền | Dựng Board dark-mode 7 module theo workflow 6 bước, nạp CSV YouTube Studio thật (cấm bịa số), AI Channel Advisor chốt 3 việc ưu tiên + lịch giao ban tối Chủ nhật chạm mốc 1.000 subs & 4.000 giờ xem. URL: https://www.youtube.com/watch?v=DZUEKKa7Y2M | Board vừa chỉ ra 4 video cần tối ưu metadata → tập sau dùng Muse Chrome Extension remote thẳng tab YouTube Studio sửa luôn. |
| EP06 | ✅ Đã đăng 2026-12-19 | Muse AI trên Chrome: Tự động hóa công việc, giữ quyền kiểm soát | Cài đúng bản chính chủ `Muse from Meta` rồi giao 4 việc thật trên tab đang đăng nhập: quản lý Page Facebook, test web localhost (Ledgerline, checklist P0/P1/P2), làm báo cáo Google Sheets và gen video trên Flow — giữ cả phần trục trặc, Esc là phanh. URL: https://youtu.be/2szUfvCQkN8 (6:12, public 20:00 ngày 19/12, A/B test thumbnail chạy sau giờ đăng) | Muse điều khiển mượt ngay trên trình duyệt cá nhân → tập sau khám phá Muse Network: khi AI của bạn tự phối hợp với AI người khác. |
| EP07 | 🟡 Đang quay | Muse Network: Khi AI của bạn tự đi nói chuyện với AI người khác | Kết nối 2 tài khoản Muse qua Muse Network, tự bàn kế hoạch video collab + lịch đăng chéo trên Shared Space, giải mã 3 lớp bảo mật (per-connection rules, kênh mã hóa VM-to-VM, tách quyền Reader/Sender chống prompt injection) và test Needs review chặn lộ doanh thu kênh | AI phối hợp với AI khác qua mạng lưới → tập sau cho Muse xin GPU T4 miễn phí trên Google Colab để tự dựng Short. |
| EP08 | 🟡 Chưa quay | Muse vận hành Colab CLI: GPU T4 free + Whisper + VieNeu-TTS + tự dựng Short | Muse xin T4, chạy Whisper phụ đề, VieNeu-TTS giọng Việt, dựng Short tin tức và đăng YouTube + Facebook — host chỉ duyệt | Muse chạy pipeline video tự động → tập sau dùng Muse đăng bài Binance Square. |
| EP09 | 🟡 Chưa quay | Muse tự đăng bài Binance Square mỗi ngày | Tìm tin, viết bài, tự vào Binance Square dán bài, tạo lịch hằng ngày — nguyên tắc "AI làm, người duyệt" | Content automation → EP10 tổng hợp toàn bộ. |
| EP10 | 🟡 Chưa quay | Tổng hợp 9 tác vụ đang làm với Muse | Trading, học tập, TradingView, web, page, Android, PC, code, connectors — bào Token 24/7, link EP09 cho crypto | Muse = AI Agent có máy tính riêng, không chỉ tạo video → tập sau đi sâu gọi Meta Model API trực tiếp. |
| EP11 | Dự kiến | Meta Model API | Gọi Muse Spark bằng SDK/Postman, phân biệt API chính thức và workaround | Khép series bằng workflow có thể tái sử dụng trong sản phẩm. |

## Quy tắc continuity

- EP01 gọi đúng EP02 ở outro; EP02 gọi EP03; EP03 gọi EP04; EP04 gọi EP05; EP05 gọi EP06; EP06 gọi EP07; EP07 gọi EP08; EP08 gọi EP09; EP09 gọi EP10; EP10 gọi EP11.
- Không nhắc “series AI Miễn Phí” trong title card hoặc narration mới.
- Một tập chỉ có một outcome trung tâm; tính năng phụ chỉ tồn tại để chứng minh outcome đó.
- Prompt đặt inline ngay sau đoạn thoại mô tả hành động.
- Muse phải dừng trước hành động công khai, gửi tin, publish, mua hàng hoặc sửa code.
- Mọi claim về giá, token, model, vùng hỗ trợ và API phải kiểm tra lại trong ngày quay.

## Chuẩn hình ảnh

- Muse và browser dùng dark mode nếu giao diện hỗ trợ.
- IDE dùng **One Dark Pro**, font **JetBrains Mono 18px**.
- Terminal prompt sạch, không hiện hostname hoặc secret.
- Footage chờ tua 4–10x; narration giải thích concept trong lúc tua.
- Crop đủ lớn để đọc trên điện thoại; che email, token, cookie và tài khoản cá nhân.

## Chuẩn thư mục

```text
series-muse-ai/
├── 00-plan.md
├── epNN-ten-tap/
│   ├── script.md
│   ├── assets/
│   └── code/
```

Không tạo `code/prompts.md`. Prompt luôn nằm trong `script.md`.

## Kiểm tra trước khi xuất bản

- Số tập trong folder, H1, description và thumbnail phải trùng nhau.
- Tổng shot list phải bằng runtime công bố.
- Không giữ màn hình chờ ở tốc độ thật quá ba giây.
- Không gọi publishable/anon key của Supabase là secret.
- Không trình bày công cụ reverse proxy dùng cookie như API chính thức.
- Link, referral code và giới hạn token phải được test lại.
- Outro phải gọi đúng tập tiếp theo.
