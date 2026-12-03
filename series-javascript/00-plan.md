# SERIES JAVASCRIPT — CƠ CHẾ & CHUẨN MỚI

## Định vị series

Các video chuyên sâu về JavaScript/ECMAScript — giải thích vì sao API cũ gây bug âm thầm và chuẩn mới giải quyết trên code thật như thế nào.

- **Kênh:** [@laptrinhlacuocsong](https://youtube.com/@laptrinhlacuocsong)
- **Sản xuất:** Tạo bằng tool tự động tạo video.

## Danh sách tập

| Tập | Trạng thái | Ngày đăng | Chủ đề | Thời lượng | YouTube |
|---|---|---|---|---|---|
| EP01 | ✅ Đã đăng | 2026-11-30 | Date của JavaScript tệ suốt 30 năm — Temporal API sửa hết như thế nào? | 3:45 (225s) | https://www.youtube.com/watch?v=ZMkqydgHZ24 |

## Chi tiết từng tập

### EP01 — Date Của JavaScript Tệ Suốt 30 Năm — Temporal API Sửa Hết Như Thế Nào?

- **Folder:** `ep01-temporal-api-thay-date/`
- **Tài liệu tham khảo:**
  - TC39 Proposal Temporal: https://tc39.es/proposal-temporal/
  - MDN — Temporal: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal
  - TC39 — Finished Proposals: https://github.com/tc39/proposals/blob/main/finished-proposals.md
- **Nội dung chính:** 3 bug kinh điển của `Date` (mutable tại chỗ, tháng 0–11 và cộng tháng bị tràn, parse chuỗi không nhất quán giữa các trình duyệt), 6 kiểu dữ liệu của `Temporal` (`PlainDate`, `PlainTime`, `PlainDateTime`, `ZonedDateTime`, `Instant`, `Duration`), đếm ngày với `until`, đổi múi giờ và DST, và thực tế hỗ trợ trình duyệt khi thay thế Moment/Day.js/date-fns.

## Chuẩn thư mục

```text
series-javascript/
├── 00-plan.md
└── ep01-temporal-api-thay-date/
    ├── script.md
    ├── assets/
    └── code/
```
