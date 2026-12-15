# SERIES XÓA CODE THỪA — VIẾT ÍT, LÀM NHIỀU

## Định vị series

Series hướng dẫn thay thế các đoạn code boilerplate dài dòng, dễ phát sinh bug trong React/TypeScript bằng thư viện đúng chỗ, đếm từng dòng trên code thật.

- **Playlist YouTube:** [Xóa Code Thừa — Viết Ít, Làm Nhiều](https://www.youtube.com/playlist?list=PLKTnfAn_Wq6w)
- **Kênh:** [@laptrinhlacuocsong](https://youtube.com/@laptrinhlacuocsong)
- **Sản xuất:** Tạo bằng tool tự động tạo video (Bee / Muse).

## Danh sách tập

| Tập | Trạng thái | Ngày đăng | Chủ đề | Thời lượng | YouTube |
|---|---|---|---|---|---|
| EP01 | ✅ Đã đăng | 2026-11-20 | Xóa 30 dòng `useEffect` gọi API bằng 4 dòng TanStack Query | 3:35 (215s) | https://www.youtube.com/watch?v=GZhTjNCGKTA |
| EP02 | ✅ Đã đăng | 2026-11-25 | Xóa 50 dòng `if-else` validate bằng 6 dòng Zod | 4:01 (241s) | https://www.youtube.com/watch?v=LW3nVuTP_ys |
| EP03 | ✅ Đã đăng | 2026-11-27 | Context thuần 27 dòng vs Zustand 20 dòng — khác biệt không nằm ở số dòng | 5:43 (343s) | https://www.youtube.com/watch?v=luXFhKbAkIc |
| EP04 | ✅ Đã đăng | 2026-12-09 | Xóa 19 dòng tự viết hàm ngày tháng bằng 5 dòng date-fns — và những việc tay không làm nổi | 5:38 (338s) | https://www.youtube.com/watch?v=RBoA9nBZbf4 |

## Chi tiết từng tập

### EP01 — Xóa 30 Dòng useEffect Gọi API Bằng 4 Dòng TanStack Query — Bản Dài Chi Tiết

- **Folder:** `ep01-tanstack-query-thay-useeffect/`
- **Short liên quan:** https://youtube.com/shorts/ZhIFhemMj-Y (41 giây)
- **Tài liệu chính thức:** https://tanstack.com/query/latest
- **Nội dung chính:** Nỗi đau của 30 dòng `useEffect` + `useState` + `useRef` tự chế cache, setup `QueryClientProvider` một lần ở root, 4 dòng `useQuery`, cache/`staleTime`/refetch/retry có sẵn, `useMutation` + `invalidateQueries`, và 3 lỗi người mới hay dính.

### EP02 — Xóa 50 Dòng if-else Validate Bằng 6 Dòng Zod — Bản Dài Chi Tiết

- **Folder:** `ep02-zod-thay-if-else-validate/`
- **Short liên quan:** https://youtube.com/shorts/Ot2UqPZyF_I (47 giây)
- **Tài liệu chính thức:** https://zod.dev
- **Nội dung chính:** Nỗi đau của 50 dòng `if-else` validate form đăng ký, khai báo `userSchema` 6 dòng (`z.object`), so sánh `parse()` vs `safeParse()`, sinh TypeScript type bằng `z.infer`, 4 lỗi thường gặp và giới hạn của Zod.

### EP03 — Context Thuần 27 Dòng vs Zustand 20 Dòng — Khác Biệt Không Nằm Ở Số Dòng

- **Folder:** `ep03-context-thuan-vs-zustand/`
- **Short liên quan:** https://www.youtube.com/shorts/k-VwfAAIWlA (48 giây — 2026-12-04)
- **Tài liệu chính thức:** https://zustand.docs.pmnd.rs/
- **Nội dung chính:** So sánh giỏ hàng bằng Context thuần (27 dòng, tối ưu chống re-render thành 42 dòng) với Zustand (20 dòng, 28 dòng khi thêm `persist` + `devtools`), selector và bẫy trả về object mới (`useShallow`), `getState` ngoài component, và tiêu chí chọn giữa Context vs Zustand (còn server state nhường cho TanStack Query).

### EP04 — Xóa 19 Dòng Tự Viết Hàm Ngày Tháng Bằng 5 Dòng date-fns — Và Những Việc Tay Không Làm Nổi

- **Folder:** `ep04-date-fns-thay-ham-ngay-thang/`
- **Tài liệu chính thức:** https://date-fns.org/ · https://day.js.org/
- **Nội dung chính:** 3 hàm helper tự viết tay (19 dòng: `formatDate`, `addDays`, `diffDays`) và 3 cái bẫy (`padStart`/tháng 0–11, quên nhân bản `Date`, chia mili-giây lệch 1 ngày khi gặp DST), rút gọn còn 5 dòng với `date-fns` 4.4.0, in ngày tiếng Việt có sẵn `locale` + `formatDistance`, đếm ngày làm việc (`differenceInBusinessDays`, `isWeekend`) và liệt kê khoảng ngày (`startOfWeek`, `endOfMonth`, `eachDayOfInterval`, `parseISO`), lưu ý trung thực về múi giờ, so sánh `date-fns` vs `Day.js` (1.11.23) và quan hệ với `Temporal`.

## Chuẩn thư mục

```text
series-xoa-code-thua/
├── 00-plan.md
├── ep01-tanstack-query-thay-useeffect/
│   ├── script.md
│   ├── assets/
│   └── code/
├── ep02-zod-thay-if-else-validate/
│   ├── script.md
│   ├── assets/
│   └── code/
├── ep03-context-thuan-vs-zustand/
│   ├── script.md
│   ├── assets/
│   └── code/
└── ep04-date-fns-thay-ham-ngay-thang/
    ├── script.md
    ├── assets/
    └── code/
```
