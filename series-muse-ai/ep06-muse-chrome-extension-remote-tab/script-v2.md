# EP06 — Cho Muse cầm Chrome: 4 việc thật, Esc là phanh

**Series:** Học Muse AI Từ A-Z · **Kênh:** Lập trình là cuộc sống  
**Bản:** script-v2 rút gọn, đúng thứ tự thư mục `videos/`  
**Giọng:** VieNeu Minh Quân · **Hình:** 1920×1080, giữ trọn footage, phụ đề `.srt` riêng

## Cách dựng

Lời thoại chỉ nói điều khán giả không tự thấy được. Chỗ đánh dấu **[IM LẶNG]** thì dừng nói 3–6 giây cho video tự chạy. Đoạn chờ, cuộn trang hoặc thao tác lặp lại được **tua 2–3x**; đoạn chết thì cắt. Thao tác chính và payoff giữ gần tốc độ thật.

Trước khi dựng cần lấy clip chó chạy 8 giây từ Flow. Cắt đoạn khoảng 0:20 trong clip Facebook vì side panel lộ dự án khác. Blur chat, Messenger và feed riêng tư, nhưng không che nút đang demo.

---

## Hook

**Hình:** Chữ lớn **“1 EXTENSION. 4 VIỆC THẬT. ESC LÀ PHANH.”** Chớp nhanh Facebook, checklist bug, báo cáo Sheets và chú chó chạy.

> Một extension. Bốn việc thật. Và Esc là phanh.
>
> Mình cho Muse điều khiển đúng Chrome mình đang đăng nhập: quản lý Page Facebook, test web localhost, làm báo cáo Sheets và gen video. Có việc rất ngon, có việc phải đổi cửa sổ để làm tiếp. Mình giữ cả phần trục trặc.

## Cài extension

**Footage:** `01_...mp4` 0:00–0:18, rồi side panel sạch. **[IM LẶNG 3s]** khi bấm Thêm vào Chrome và màn hình How it works hiện ra.

> Trước hết, cài đúng bản chính chủ “Muse của Meta” của `muse.ai`. Extension này dùng phiên đăng nhập có sẵn, nên đừng cài bản tên gần giống.
>
> Cài xong, Muse nằm trong side panel. Panel hiện rõ nó đang dùng tab nào, còn trên trang có banner đang làm việc. Muốn giành lại chuột, bạn bấm vào trang, nhấn Esc hoặc dừng tác vụ. Tài khoản nhạy cảm thì đăng xuất trước; đừng giao ngân hàng, mật khẩu hay OTP.

## Việc 1 — Quản lý Page Facebook

**Footage:** Phần còn lại của clip `01`. Prompt → kiểm tra danh tính → **[TUA 2–3x]** lúc rà Tinh tế, GenK, J2TEAM → câu bẻ lái giữ tốc độ thật → **[IM LẶNG 4s]** khi chuyển sang F8, Tôi đi code dạo, HowKteam.

> Việc đầu tiên là quản lý Page Facebook. Mình bảo Muse tìm các Page hoặc Group công nghệ rồi follow những nguồn phù hợp.
>
> Trước khi tìm, nó kiểm tra tab đang ở profile cá nhân hay Page nào, và tự giới hạn số lượng để tránh bấm hàng loạt bị gắn cờ spam. Đây là chi tiết mình thích nhất. Dùng tài khoản thật mà không kiểm tra danh tính trước thì rất dễ làm sai Page.
>
> Giữa chừng, mình đổi yêu cầu: chỉ lấy Page và tài khoản lập trình, không join Group nữa. Muse cập nhật lại phạm vi ngay. Đoạn quay dừng khi nó vẫn đang tìm tiếp, nên mình không khoe một danh sách cuối cùng chưa có trong footage. Nếu Page quan trọng, cách an toàn hơn là bảo nó lập danh sách trước, bạn duyệt rồi mới cho bấm.

## Việc 2 — Test web localhost

**Footage:** Hai clip `02`. Kế hoạch test → login rỗng/sai **[IM LẶNG 3s]** → dashboard, filter, lỗi API, dark mode và tìm kiếm **[TUA 2x ở đoạn cuộn]** → checklist P0/P1/P2 giữ chậm, punch-in.

> Việc thứ hai là Ledgerline ERP đang chạy ở localhost. Mình bảo Muse debug xem có vấn đề gì không.
>
> Nó không bấm loạn. Nó nói trước sẽ test form đăng nhập, các nút không phản hồi và giao diện bị vỡ; không đoán mật khẩu thật, không sửa dữ liệu thật. Trang có tài khoản demo nên nó dùng đúng các tài khoản đó.
>
> Nó thử form trống, email sai, rồi vào dashboard đổi ngày, đổi chi nhánh, bật giả lập lỗi API, mở thông báo, chuyển dark mode và thử tìm kiếm.
>
> Checklist cuối cùng mới đáng tiền. P0 là KPI 4.113 nhưng donut ghi 4.233, phần trăm cộng thành 101%. P1 có lỗi 403 khi đổi role, Viewer vẫn thấy nút Export và tìm kiếm đi vào ngõ cụt. P2 là những chỗ polish nhỏ.
>
> Đây là auto-test trên trình duyệt, chưa phải sửa code. Nó chưa đọc đầy đủ console, chưa fix trong VS Code. Nhưng một vòng QA có bằng chứng và thứ tự ưu tiên như thế này đã tiết kiệm khá nhiều thời gian.

## Việc 3 — Làm báo cáo Sheets

**Footage:** Bốn clip `03`, cắt mạnh nhất tập. Sheet trống → tab mới → side panel báo đổi cửa sổ → **[TUA 3x]** bảng hình thành → hai câu yêu cầu style/header giữ rõ → **[IM LẶNG 5s]** lướt báo cáo cuối.

> Việc thứ ba dài nhất. Mình giao một file Google Sheets gần như trống và bảo Muse lập báo cáo từ dữ liệu hiện có, không quét lại kênh.
>
> Nó tạo tab mới, bắt đầu ghi, rồi cửa sổ cũ không mở lại được. Việc không bị bỏ dở: Muse mở cửa sổ mới trong Chrome của mình để vào lại đúng file. Các cú nhảy khác giữa clip là do mình dừng quay, còn đoạn đổi cửa sổ này hiện rõ trong footage.
>
> Trong lúc nó làm, mình bẻ lái hai lần: phải trình bày theo bảng và nhớ style cả header. Kết quả là thẻ KPI cùng sáu bảng, có viền, hàng xen màu và header ba cấp.
>
> Nhưng toàn bộ quá trình mất khoảng một giờ. Nếu bạn đã có template, tự làm có khi nhanh hơn. Extension hợp với việc dài và lặp lại, nơi bạn giao mục tiêu rồi thỉnh thoảng vào chỉnh hướng.

## Việc 4 — Gen video

**Footage:** Clip `04` lúc giao tab Flow, sau đó phát trọn clip chó 8 giây. **[IM LẶNG trọn clip]**.

> Việc cuối cùng là gen video. Mình mở sẵn Flow với ảnh chú chó golden, rồi giao đúng tab đó cho Muse: clip dọc 9:16, 8 giây, chó chạy về phía camera dưới nắng chiều.
>
> Lần đầu, Flow chạy tới gần 40% rồi lỗi tạo tiếng và nói sẽ hoàn 5 credit. Muse giữ nguyên ảnh với prompt, chuyển sang bản không tiếng và thử lại. Lần hai thành công, tốn 5 credit.

**[IM LẶNG — phát trọn clip chó chạy]**

> Extension không làm model hết lỗi. Thứ nó làm tốt là cầm cả quy trình nhiều bước, gặp lỗi thì đổi phương án rồi kiểm chứng kết quả.

## Còn giao được việc gì nữa?

**Hình:** Ba thẻ CODE TIPS: **DEV · NỘI DUNG · HẰNG NGÀY**. Ghi nhỏ: “Chưa demo trong tập này”.

> Bốn việc vừa rồi chỉ là ví dụ. Việc gì làm được bằng chuột trên web, bạn đều có thể giao thử.
>
> Dân dev có thể bảo nó rà staging, gom pull request với CI đang đỏ, hay so sánh tài liệu hai thư viện. Người làm nội dung có thể giao YouTube Studio, analytics TikTok, gom comment và soạn caption. Email thì lọc thư quan trọng, tóm tắt thread dài, viết sẵn bản nháp.
>
> Hằng ngày, nó có thể so giá Shopee với Lazada, kiểm tra phí ship và voucher, gom khách sạn theo ngân sách, hoặc mở mười tab nghiên cứu rồi rút thành một bảng.
>
> Nguyên tắc của mình vẫn vậy: để nó đọc, gom, điền và chuẩn bị. Nút gửi, nút đăng và nút trả tiền thì mình tự bấm.

## Câu hỏi và kết

**Hình:** Thẻ lớn **“Bạn đã giao việc thật nào cho AI?”**, giữ vài giây rồi sang outro Subscribe.

> Extension này chưa thay được người dùng. Nó có thể chậm và có những thứ chưa nhìn thấy. Nhưng nó đã hơn một chatbot chỉ biết trả lời: nó làm việc trong tab thật, nhận lệnh bẻ lái và để lại kết quả mình kiểm tra được.
>
> Còn bạn, bạn đã giao cho AI nói chung, hay Muse nói riêng, làm việc thật nào chưa? Nó làm tới đâu, vướng ở đâu, và nút nào bạn vẫn nhất quyết tự bấm? Kể cho mình nghe ở phần bình luận nhé.

## Chapters dự kiến

- 00:00 Một extension, bốn việc thật
- Cài đúng bản chính chủ
- Việc 1: Quản lý Page Facebook
- Việc 2: Test web localhost
- Việc 3: Làm báo cáo Sheets
- Việc 4: Gen video
- Còn giao được việc gì nữa?
- Bạn đã giao việc thật nào cho AI?

## Comment ghim

> Mình trước nhé: mình đã giao cho Muse quản lý Page Facebook, test web localhost, làm báo cáo Sheets và gen video. Nó vướng nhất ở đoạn cửa sổ Sheets cũ không mở lại được. Còn bạn, bạn đã giao cho AI việc thật nào, nó làm tới đâu và nút nào bạn vẫn tự bấm?
