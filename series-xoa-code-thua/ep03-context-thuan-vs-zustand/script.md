# EP03 — Context Thuần 27 Dòng vs Zustand 20 Dòng — Khác Biệt Không Nằm Ở Số Dòng

> **Trạng thái:** ✅ Đã đăng YouTube — 2026-11-27
> **YouTube:** https://www.youtube.com/watch?v=luXFhKbAkIc
> **Short liên quan:** https://www.youtube.com/shorts/k-VwfAAIWlA (48 giây — 2026-12-04)
> **Playlist:** [Xóa Code Thừa — Viết Ít, Làm Nhiều](https://www.youtube.com/playlist?list=PLKTnfAn_Wq6w)
> **Thời lượng:** 5:43 (343s)
> **Sản xuất:** Video này được làm 100% bởi Bee (Muse)
> **Thumbnail:** [thumbnail.jpg](file:///Users/richard/freelancer_videos/youtube-coding-for-life/series-xoa-code-thua/ep03-context-thuan-vs-zustand/assets/thumbnail.jpg) (clean base: [thumbnail-base.jpg](file:///Users/richard/freelancer_videos/youtube-coding-for-life/series-xoa-code-thua/ep03-context-thuan-vs-zustand/assets/thumbnail-base.jpg))

---

## PART 1 — SCRIPT

Giỏ hàng bằng Context thuần của React: hai mươi bảy dòng, không cần cài thêm thư viện nào. Nghe là đủ rồi đúng không? Nhưng đổi số lượng một món thôi, cả trang render lại. Video này tao đặt Context và Zustand lên bàn cân — và cuối video, tao muốn nghe chính mày chọn phe nào.

Chương một: Context thuần — cách quản lý state mặc định của React, không thư viện. Nhìn nó làm giỏ hàng trước đã, cho công bằng. Đây là toàn bộ bản Context, tao đếm thật: hai mươi bảy dòng, một file. Tạo Context, một Provider giữ items bằng useState, bốn hàm thêm, xóa, sửa số lượng, xóa hết viết trực tiếp bằng setItems — không dispatch, không reducer. Cuối file là custom hook useCart, dùng ngoài Provider là báo lỗi ngay. Công bằng mà nói: bản này sạch, dễ đọc, nhiều dự án thật đang chạy đúng kiểu này.

Nhưng Context có cái giá phải trả ngay: Provider. Gốc app phải bọc CartProvider thì bên trong mới dùng được giỏ hàng. Quên bọc là app sập với câu lỗi vừa thấy. Thêm state toàn cục thứ hai, thứ ba — user, theme, ngôn ngữ — là thêm từng ấy lớp Provider lồng vào nhau.

Nói rõ bối cảnh để khỏi ai bắt bẻ: Redux truyền thống năm mươi dòng, năm file là đời trước rồi. Redux Toolkit ngày nay đã gọn hơn nhiều. Đối thủ thật của Zustand ở thời điểm này chính là Context thuần — nên video này so đúng hai cái đó.

Trước khi chê, ghi nhận điểm mạnh đã. Một: không thêm dependency, bundle không nặng thêm. Hai: đồ chính chủ React, ai học React cũng gặp. Ba: state ít thay đổi như theme, ngôn ngữ, user đăng nhập thì Context gần như vô đối vì quá tiện. Giỏ hàng chỉ vài component dùng thì tới đây là đủ dừng — cuộc tranh cãi này không dễ phân thắng bại đâu.

Chương hai: cái giá ẩn của Context — render lại. Đây mới là nơi cuộc tranh cãi bắt đầu nóng lên. Nhìn hai component này. CartBadge chỉ cần số món. ClearButton chỉ cần một hàm xóa, không hề dùng items. Nhưng cả hai cùng gọi useCart, cùng nhận một object value. Đổi số lượng một món là Provider tạo value mới, cả hai đều render lại — kể cả nút xóa chẳng liên quan. Context không có cách nào để nói: tôi chỉ quan tâm đúng field này.

Dân React có cách chữa, và tao viết thử để mày thấy cái giá. Phần một: tách Context thành hai — một chứa state, một chứa các hàm. Bọc mọi hàm bằng useCallback để chúng không đổi danh tính mỗi lần render. Mới phần khai báo đã dài gần bằng cả file Context ban đầu. Phần hai: gom các hàm vào useMemo, lồng hai Provider, viết hai custom hook riêng. Tổng bản tối ưu: bốn mươi hai dòng. Từ hai mươi bảy dòng, chỉ để chữa render thừa, code đã phình gấp rưỡi — mà vẫn chưa chọn được từng field như selector. Lợi thế ít dòng của Context tới đây coi như bay hết.

Chốt chương này bằng ba con số đếm thật. Context bản thường: hai mươi bảy dòng nhưng render thừa. Context bản tối ưu: bốn mươi hai dòng, hết render thừa ở phần hàm, nhưng component cần số món vẫn render lại mỗi khi bất cứ món nào đổi. Còn Zustand làm cả hai việc trong hai mươi dòng — xem chương sau. Phe Context phản biện: app nhỏ thì render thừa chẳng sao. Câu đó đúng, giữ lại, cuối video quay lại tranh luận tiếp.

Chương ba: Zustand trả lời thế nào — hai mươi dòng, và selector là nhân vật chính. Cài bằng lệnh npm install zustand. File này đúng hai mươi dòng. Một hàm create trả về hook useCart: items là state, bốn hàm thao tác là action, nằm chung một chỗ. Hàm set nhận state cũ, trả về phần state mới. Logic gộp số lượng khi thêm món trùng giữ nguyên từng dòng so với bản Context — không mất hành vi nào, chỉ mất phần khung.

Dùng ở component: không Provider, không bọc gì ở gốc app. Gọi useCart với selector lấy đúng thứ mình cần. Cái nút xóa ở chương hai, ở đây nó chỉ lấy hàm clearCart — giỏ đổi thế nào nó cũng không render lại. CartBadge chỉ lấy độ dài mảng items — sửa số lượng mà số món không đổi, nó cũng đứng yên.

Nhưng selector cũng có bẫy, nói luôn cho công bằng. Đừng trả object mới trong selector — Zustand so sánh bằng tham chiếu, thấy object mới là cho render lại liên tục. Cách đúng: gọi hook nhiều lần, mỗi lần một giá trị. Cần gộp nhiều field thì bọc useShallow. Đây là lỗi người mới hay dính nhất, và là điểm phe Context hay phản công — hoàn toàn có cơ sở.

Chương bốn: khi giỏ hàng lớn lên — lưu xuống máy người dùng, debug, và dùng state ở ngoài component. Đây là cùng file useCart, hai mươi tám dòng. Logic giữ nguyên từng dòng, chỉ bọc thêm hai middleware: persist tự lưu xuống localStorage — tải lại trang, giỏ còn nguyên — và devtools để xem state đổi trong Redux DevTools. Bên Context muốn tính năng này phải tự viết useEffect đồng bộ localStorage. Làm được, nhưng thêm một cục code tự bảo trì.

Ba điểm nữa nghiêng về Zustand khi app lớn. Một: đọc và sửa state ngoài component — file tiện ích, đoạn xử lý lỗi API — bằng getState; Context chỉ dùng được trong cây React qua hook. Hai: action bất đồng bộ viết hàm async ngay trong store, khỏi thunk. Ba: thêm state toàn cục mới là thêm một hàm create, không thêm lớp Provider.

Chương năm: đặt lên bàn cân. Tao nói phần của tao xong rồi — giờ tới phần quan trọng nhất của video này: ý kiến của mày. Tiêu chí chọn, gọn thế này. Context khi: state ít đổi như theme hay user, ít component dùng, không muốn thêm dependency. Zustand khi: state cập nhật liên tục như giỏ hàng, nhiều component dùng ở nhiều tầng, cần persist, hoặc cần chạm state từ ngoài component. Còn dữ liệu server, cả hai phe đều nhường cho TanStack Query — video trước trong series đã nói kĩ.

Giờ câu hỏi cho mày, tao thật sự muốn đọc trả lời. Dự án thật thì nên dùng Context thuần hay Zustand? Comment hai thông tin: app của mày to cỡ nào, và state nào đang làm mày đau đầu nhất. Phe nào đông hơn, tao tổng kết trong comment ghim và làm phần hai theo phe thắng.

Chốt con số thật: Context thuần hai mươi bảy dòng, tối ưu xong bốn mươi hai dòng mà vẫn thiếu selector. Zustand hai mươi dòng, có selector, không Provider. Nhưng con số không phải tất cả — độ lớn của app và thói quen của team mới quyết định. Đó là lý do câu hỏi để mở cho mày ở comment. Comment chọn phe đi: team Context hay team Zustand, kèm lý do từ dự án thật. Kênh đang có trọn series Xóa Code Thừa — Zod, TanStack Query và video này — xem playlist là tự chạy tiếp. Đăng ký kênh Lập trình là cuộc sống để không lỡ phần tổng kết cuộc tranh cãi này. Hẹn gặp lại ở video sau.

---

## PART 2 — CHAPTERS & METADATA YOUTUBE

### Chapters

| Thời gian | Chương |
|---|---|
| 00:00 | Hook — 27 dòng vs 20 dòng, khác biệt không nằm ở số dòng |
| 00:14 | Chương 1: Context thuần — gọn thật, và miễn phí |
| 01:27 | Chương 2: Cái giá ẩn — re-render |
| 02:43 | Chương 3: Zustand — 20 dòng + selector |
| 03:42 | Chương 4: Persist, DevTools và getState |
| 04:25 | Chương 5: Bàn cân cuối — bạn thuộc team nào? |

### Mô tả đã đăng YouTube

```text
Context Thuần 27 Dòng vs Zustand 20 Dòng — Khác Biệt Không Nằm Ở Số Dòng

Giỏ hàng bằng Context thuần của React: 27 dòng, không cài thêm thư viện nào. Nghe là đủ — cho đến khi đổi số lượng 1 món mà cả trang render lại. Video này đặt Context và Zustand lên bàn cân bằng code thật, đếm từng dòng.

🗳️ CÂU HỎI CHO BẠN: Dự án thật thì bạn dùng Context thuần hay Zustand? Comment kèm 2 thông tin: app của bạn to cỡ nào + state nào làm bạn đau đầu nhất. Mình sẽ tổng kết tỉ lệ 2 phe trong comment ghim.

📌 Chương:
00:00 Hook — 27 dòng vs 20 dòng, khác biệt không nằm ở số dòng
00:14 Chương 1: Context thuần — gọn thật, và miễn phí
01:27 Chương 2: Cái giá ẩn — re-render
02:43 Chương 3: Zustand — 20 dòng + selector
03:42 Chương 4: Persist, DevTools và getState
04:25 Chương 5: Bàn cân cuối — bạn thuộc team nào?
(Mốc chương theo thời lượng thật của bản dựng.)

📌 So sánh trong video (đếm thật bằng wc -l, cùng tính năng giỏ hàng, cùng hành vi gộp số lượng khi thêm trùng):
- Context thuần (useState): 27 dòng / 1 file + bọc Provider ở App
- Context tối ưu chống re-render (tách 2 Context + useMemo + useCallback): 42 dòng — vẫn không có selector từng field
- Zustand: 20 dòng / 1 file, không Provider, có selector
- Bối cảnh: Redux truyền thống là 50 dòng / 5 file (đời trước); Redux Toolkit ngày nay đã gọn hơn nhiều — đối thủ thật của Zustand bây giờ là Context thuần.

🔗 Docs Zustand: https://zustand.docs.pmnd.rs/
📺 Trọn series "Xóa Code Thừa — Viết Ít, Làm Nhiều": https://www.youtube.com/playlist?list=PLKTnfAn_Wq6w

Video này được làm 100% bởi Bee (Muse)

#zustand #react #javascript #laptrinh
```
