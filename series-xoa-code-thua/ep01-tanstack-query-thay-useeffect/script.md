# EP01 — Xóa 30 Dòng useEffect Gọi API Bằng 4 Dòng TanStack Query — Bản Dài Chi Tiết

> **Trạng thái:** ✅ Đã đăng YouTube — 2026-11-20
> **YouTube:** https://www.youtube.com/watch?v=GZhTjNCGKTA
> **Short liên quan:** https://youtube.com/shorts/ZhIFhemMj-Y (41 giây)
> **Playlist:** [Xóa Code Thừa — Viết Ít, Làm Nhiều](https://www.youtube.com/playlist?list=PLKTnfAn_Wq6w)
> **Thời lượng:** 3:35 (215s)
> **Thumbnail:** [thumbnail.jpg](file:///Users/richard/freelancer_videos/youtube-coding-for-life/series-xoa-code-thua/ep01-tanstack-query-thay-useeffect/assets/thumbnail.jpg) (clean base: [thumbnail-base.jpg](file:///Users/richard/freelancer_videos/youtube-coding-for-life/series-xoa-code-thua/ep01-tanstack-query-thay-useeffect/assets/thumbnail-base.jpg))

---

## PART 1 — SCRIPT

Ba mươi dòng useEffect chỉ để gọi một cái ây-pi-ai. Mày có đang viết code kiểu này không? Video này tao xóa ba mươi dòng đó, thay bằng đúng bốn dòng TanStack Query — và giải thích kĩ từng dòng một.

Chương một: vì sao gọi ây-pi-ai bằng useEffect lại đau? Nhìn lại cái file quen thuộc này đã. Đây là nguyên file viết tay, tao đếm thật: ba mươi dòng. Ba cái useState cho users, loading và error. Một useRef để tự chế cache sáu mươi giây. Hàm load tự check cache, tự gọi fetch, tự set error. Rồi hai cái useEffect: một cái gọi load lần đầu, một cái lắng nghe sự kiện focus để refetch khi quay lại tab.

Nhìn ba khối được highlight đi: state, cache, effect — tất cả đều là việc lặp đi lặp lại ở mọi component gọi ây-pi-ai. Tóm lại nỗi đau: ba useState phải tự giữ cho khớp nhau, cache tự chế không ai dám chắc đúng, refetch khi quay lại tab phải tự gắn sự kiện, và quên cleanup là rò rỉ bộ nhớ. Chưa lấy được dữ liệu đã rối.

Và đây mới là phần tệ nhất: thêm một ây-pi-ai thứ hai là copy nguyên cục ba mươi dòng này sang, sửa vài chữ. Gọi thừa, lệch cache, khó bảo trì — lỗi nhân bản theo số lượng màn hình.

Chương hai: cài đặt và setup. Phần này chỉ làm đúng một lần duy nhất cho cả app, nhớ kĩ chi tiết đó. Cài bằng lệnh npm install @tanstack/react-query. Sau đó ở file main, tạo một QueryClient và bọc app bằng QueryClientProvider một lần ở root. Nói rõ để khỏi ai bắt bẻ: đây là setup một lần cho cả app, không phải trả phí theo từng query. Từ đây trở đi, mọi component con đều dùng được useQuery.

Chương ba: useQuery cơ bản. Đây là bốn dòng thần thánh thay cho ba mươi dòng vừa rồi. Bốn dòng này làm hết việc của ba mươi dòng cũ. Dòng một: useQuery trả về data, isLoading và error — khỏi cần ba useState. Dòng hai: queryKey là cái tên để TanStack cache và nhận diện dữ liệu này. Dòng ba: queryFn là hàm gọi ây-pi-ai thật. Dòng bốn đóng hook. Loading, error, data — nó lo hết.

Phần render thì hai bên giống hệt nhau nên tao không tính vào so sánh — nhưng nhắc lại cho đủ: isLoading thì hiện đang tải, có error thì hiện lỗi, còn lại map data ra danh sách. Ba trạng thái này lấy thẳng từ useQuery, không phải tự chế biến nào nữa.

Chương bốn: cache và refetch — thứ mà useEffect làm không nổi, còn TanStack thì có sẵn. Nhớ cái cache tự chế sáu mươi giây và cái sự kiện focus mình phải tự gắn không? TanStack có sẵn hết: cache theo queryKey, staleTime để khai báo bao lâu data còn tươi, tự refetch khi quay lại tab, và tự retry khi mạng chập chờn. Khỏi viết, khỏi test lại.

Muốn chỉnh thì thêm staleTime ngay trong query, ví dụ sáu mươi nghìn mili giây tức sáu mươi giây data còn tươi — đúng con số cái cache tự chế lúc nãy, nhưng giờ chỉ là một dòng khai báo. Hoặc đặt mặc định cho mọi query ngay ở QueryClient lúc setup.

Chương năm: useMutation — khi cần ghi dữ liệu chứ không chỉ đọc. Đọc thì useQuery, ghi thì useMutation. Khai báo mutationFn là hàm post dữ liệu. Quan trọng nhất là onSuccess: gọi invalidateQueries với queryKey users — TanStack hiểu là cache này đã cũ, tự fetch lại danh sách mới. Khỏi tự gọi load lại, khỏi setUsers thủ công như bản tay.

Ba lỗi người mới hay dính nhất: một, queryKey không ổn định, mỗi lần render một key khác là cache vô dụng. Hai, bọc useQuery trong useEffect — quay lại đúng cái mình vừa bỏ. Ba, quên QueryClientProvider ở root là app sập ngay. Né ba cái này là dùng ngon.

Chốt lại con số thật, đếm được trên màn hình: ba mươi dòng viết tay, giờ còn bốn dòng. Cache, refetch khi quay lại tab, retry — miễn phí kèm theo. Đây là con số tao đã đếm từng dòng, không phóng đại. Lưu video này lại để ôn dần, và xem bản Short bốn mươi mốt giây trên kênh để nhớ nhanh con số ba mươi xuống bốn. Đăng ký kênh Lập trình là cuộc sống để xem tiếp các mẹo xóa code kiểu này. Hẹn gặp lại ở video sau.

---

## PART 2 — CHAPTERS & METADATA YOUTUBE

### Chapters

| Thời gian | Chương |
|---|---|
| 00:00 | Mở đầu — 30 dòng vs 4 dòng |
| 00:10 | Chương 1: Vì sao gọi API bằng useEffect lại đau? |
| 01:02 | Chương 2: Cài đặt và setup — chỉ 1 lần |
| 01:26 | Chương 3: useQuery cơ bản — 4 dòng thần thánh |
| 02:01 | Chương 4: Cache và refetch — thứ useEffect làm không nổi |
| 02:34 | Chương 5: useMutation — khi cần ghi dữ liệu |

### Mô tả đã đăng YouTube

```text
Phiên bản dài chi tiết của Short TanStack Query: vì sao gọi API bằng useEffect lại đau — và cách TanStack Query giải quyết bằng đúng 4 dòng useQuery.

Xem bản Short 41 giây: https://youtube.com/shorts/ZhIFhemMj-Y

Chương:
00:00 Mở đầu — 30 dòng vs 4 dòng
00:10 Chương 1: Vì sao gọi API bằng useEffect lại đau?
01:02 Chương 2: Cài đặt và setup — chỉ 1 lần
01:26 Chương 3: useQuery cơ bản — 4 dòng thần thánh
02:01 Chương 4: Cache và refetch — thứ useEffect làm không nổi
02:34 Chương 5: useMutation — khi cần ghi dữ liệu

Tài liệu chính thức: https://tanstack.com/query/latest

Ghi chú: QueryClientProvider bọc app 1 lần ở root — setup một lần, không tính vào 4 dòng của mỗi query.
📺 Xem trọn series 'Xóa Code Thừa — Viết Ít, Làm Nhiều': https://www.youtube.com/playlist?list=PLKTnfAn_Wq6w
```
