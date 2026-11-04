# Hướng dẫn sử dụng Diagram Assets — EP01

## Cách dùng

1. Mở file `.html` trong **Chrome**
2. Nhấn **F11** (fullscreen) hoặc **Cmd+Shift+F** (Mac)
3. Diagram **tự co/giãn fit màn hình** — hoạt động trên mọi kích thước (14" MacBook, external monitor...)
4. Đợi animation chạy xong (~8–10 giây)
5. **Screen record** bằng OBS hoặc QuickTime → dùng trực tiếp trong video
6. Hoặc **screenshot** (Cmd+Shift+4) → dùng làm overlay tĩnh
7. Output luôn giữ **tỉ lệ 16:9** bất kể kích thước cửa sổ

## Gen video tự động (thay vì screen record)

```bash
cd assets/diagrams
node record.mjs                          # Record tất cả .html → .mp4
node record.mjs scene-02-two-dashboards.html  # Record 1 file cụ thể
```

Yêu cầu: `npx puppeteer` (tự cài) + `ffmpeg` trong PATH.

## Kỹ thuật auto-scale

Canvas cố định 1920×1080 (Full HD) nhưng tự scale bằng JS `transform: scale()`.
- Trên MacBook 14": scale ~0.55x → vừa viewport
- Trên external 27" 4K: scale ~1.0x → gần như 1:1
- Khi screen record fullscreen: output đúng 16:9, sắc nét

## Lưu ý

- Kích thước: **1920×1080** (Full HD) — khớp với video output
- Font: **JetBrains Mono** — cần cài trên máy để hiển thị đúng
  - Download: https://www.jetbrains.com/lp/mono/
  - Nếu chưa cài, browser sẽ fallback sang monospace mặc định
- Mỗi file có **CSS animation** — các element xuất hiện tuần tự
- Muốn chạy lại animation: **Cmd+Shift+R** (hard reload)

## Danh sách files

| File | Scene | Nội dung | Dùng ở |
|---|---|---|---|
| `scene-02-two-dashboards.html` | 2 | Hai dashboard → Muse Agent → Người duyệt | Overlay 15s đầu video |
| `scene-05-permission-model.html` | 5 | Quyền tối thiểu: AI tự làm / phải approve / cấm | Giải thích nguyên tắc quyền |
| `scene-06-workflow-six-steps.html` | 6 | 6 bước AI-Driven: Yêu cầu → Plan → Review → Approve → Thực hiện → Kiểm chứng | Overlay lúc Muse xử lý |
| `scene-10-daily-automation.html` | 10 | Cron job hằng ngày: tìm tin → lưu draft → báo người duyệt | Đoạn tạo job Facebook |

## Color scheme (khớp channel brand)

- Background: `#0a0a1a`
- Neon Green: `#00FF41`
- Cyan: `#00D4FF`
- Purple: `#BD93F9`
- Error Red: `#FF4444`
- Warning Yellow: `#FFCC00`
- Facebook Blue: `#1877F2`
- YouTube Red: `#FF0000`

