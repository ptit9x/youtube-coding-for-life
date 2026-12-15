# EP06 — Hướng Dẫn Dùng Muse Chrome Extension: Remote Current Tab Sửa Video, Sửa Excel Và Debug Code

> **Trạng thái:** 🟡 Chuẩn bị quay
> **Series:** Series Muse AI — AI Làm, Người Giữ Quyền Quyết Định
> **Chủ đề:** Cài đặt và sử dụng Muse Chrome Extension (`Muse from Meta`) để điều khiển trực tiếp tab trình duyệt hiện tại (Current Tab): sửa metadata video YouTube Studio, sửa công thức bảng tính Excel/Google Sheets, và debug web app ngay trên trình duyệt
> **Short liên quan:** https://www.youtube.com/shorts/S-UgD5OxSgE (*"Muse Chính Thức Vào Chrome: Nó Dùng Luôn Tài Khoản Bạn Đã Đăng Nhập!"*, 57s — 2026-11-13)
> **Kênh:** [@laptrinhlacuocsong](https://youtube.com/@laptrinhlacuocsong)
> **Target runtime:** ~13:30 (810s · ~1.450 từ lời thoại ≈ 108 wpm)
> **Outcome:** Viewer cài đúng bản chính chủ `Muse from Meta` (không dính extension giả), hiểu cơ chế remote Current Tab dùng phiên đăng nhập sẵn an toàn (`Esc` giành quyền ngay, đăng xuất tài khoản nhạy cảm), và thực hành trọn 3 tình huống thật theo workflow 6 bước: sửa video YouTube Studio, sửa bảng tính Excel/Sheets, và debug code trên browser.

---

## PART 1 — SCRIPT

Ở tập trước, cái Board trên Muse vừa chỉ thẳng mặt mình. Bốn video mới đăng đang flop vì tiêu đề quá dài và mô tả chưa tối ưu. Chuyện nghe đơn giản: vào YouTube Studio sửa từng tập là xong. Nhưng mở bốn tab lên, copy từng tiêu đề, dán từng đoạn mô tả, gắn lại hai mươi cái tag. Mới sửa một nửa đã muốn bỏ máy.

Tối nào dân dev hay dân văn phòng cũng kẹt trong cảnh tương tự. Tay trái mở YouTube Studio chỉnh video. Tay phải mở file Excel trực tuyến soi công thức báo lỗi. Tab bên cạnh là web app đang chạy localhost vỡ giao diện không rõ vì sao. Bạn copy từng lỗi ném qua Chát-gi-pi-ti. Nó bảo chụp màn hình gửi lên. Chụp xong nó vẫn đoán sai vì không nhìn thấy cấu trúc trang web thật.

Vấn đề không phải AI kém. Vấn đề là bạn bắt AI đứng ngoài cửa nhìn qua lỗ khóa. Mỗi lần cho nó chạy trên trình duyệt riêng, bạn lại phải đăng nhập lại từ đầu. Rất phiền và rất rủi ro.

Và đây là bước ngoặt. Meta vừa đưa chính thức Muse Chrome Extension lên Chrome Web Store. Đây không phải công cụ tóm tắt bài viết thông thường. Nó là một AI agent nằm ngay trong Side Panel — hiểu đơn giản là thanh trượt gắn bên cạnh trang web bạn đang mở. Bạn chỉ cần bật quyền Current Tab. Muse sẽ nhìn và điều khiển trực tiếp đúng cái tab trước mắt bạn. Nó dùng luôn phiên đăng nhập có sẵn trên Chrome. Không cần gửi mật khẩu. Không cần login lại.

Hôm nay mình cùng bạn cài đúng bản chính chủ, thiết lập an toàn, rồi cho Muse remote thẳng tab hiện tại làm ba việc thật. Một: sửa video trên YouTube Studio. Hai: sửa bảng tính Excel trực tuyến. Ba: debug thẳng một lỗi code ngay trên trình duyệt.

Bước đầu tiên rất quan trọng: cài đúng bản chính chủ. Trên Chrome Web Store hiện có nhiều extension giả mạo gắn mác AI để đánh cắp phiên đăng nhập. Bạn tìm tên Muse from Meta và kiểm tra hai thứ. Nhà phát hành phải ghi đúng là Meta Platforms, Inc. Tiếp theo là đúng mã định danh trên đường link — mình để sẵn link chuẩn dưới phần mô tả.

Cài xong, bạn bấm biểu tượng mảnh ghép góc phải Chrome và ghim Muse ra ngoài. Bấm vào là thanh Side Panel trượt ra bên phải. Đăng nhập tài khoản Muse. Trước khi cho nó đụng vào tab nào, nhớ ba nguyên tắc an toàn. Một: dùng profile Chrome riêng, đăng xuất sạch tài khoản ngân hàng hay trang quản trị nhạy cảm. Hai: Muse chỉ chạy trong tab bạn cho phép, không xem được mật khẩu đã lưu hay lịch sử duyệt web. Ba: thấy nó bấm lệch ý, gõ ngay phím Esc. Bạn giành lại quyền điều khiển ngay lập tức.

Giờ vào Demo một: remote tab hiện tại để sửa video thật trên YouTube Studio.

Mình đang mở sẵn trang chi tiết của một video bị flop. Ở góc dưới thanh chat Muse bên phải, mình chọn gắn Current Tab. Đúng quy tắc sáu bước của series: yêu cầu Muse đọc trang trước, lên plan chỗ cần sửa, rồi DỪNG LẠI trước nút Lưu để mình kiểm tra.

### 🎬 PROMPT 1 — Remote Current Tab sửa Title, Description & Tags trên YouTube Studio

> **Mục đích:** Cho Muse đọc trực tiếp tab YouTube Studio đang mở, đề xuất phương án tối ưu rồi điền trực tiếp vào các ô nhập liệu — bắt buộc DỪNG trước nút Lưu (Save).
> **Conversation:** Mới trên Side Panel của Muse Chrome Extension (đã chọn gắn **Current Tab** = tab YouTube Studio Chi tiết video).
> **Chuẩn bị trước khi quay:** Mở sẵn 1 video cần sửa metadata trong YouTube Studio; dùng Chrome profile sạch; blur email/avatar nếu cần.
> **Prompt:**
> ```text
> Hãy đọc tab YouTube Studio hiện tại tôi đang mở.
> Bước 1 (Plan): Liệt kê ngắn gọn Title, Description và Tags hiện có của video này, chỉ ra 3 điểm yếu khiến video khó kéo CTR, và đề xuất bản Title (<= 65 ký tự), Description (giữ nguyên mốc chapters) và 15 Tags mới. DỪNG LẠI chờ tôi duyệt.
> Bước 2 (Sau khi tôi duyệt): Tự động điền Title, Description và Tags mới trực tiếp vào đúng các ô trên tab YouTube Studio này.
> QUY TẮC BẮT BUỘC: Tuyệt đối DỪNG LẠI trước nút "Lưu" (Save). Không tự bấm Lưu hay Thay đổi chế độ hiển thị.
> ```
> **Kết quả mong đợi:** Muse đọc đúng nội dung trên tab YouTube Studio, trình bày Plan ngắn gọn. Sau khi host gõ `"Duyệt, thực hiện bước 2"`, Muse tự click vào từng ô Title/Description/Tags, thay nội dung mới, và dừng lại nguyên vẹn trước nút Save để host tự kiểm tra.

Trong lúc Muse quét trang, mình giải thích nhanh cơ chế bên dưới. Trình duyệt hiển thị trang web nhờ một cấu trúc cây gọi là DOM. Hiểu đơn giản, DOM giống sơ đồ thiết kế của căn nhà. Nó ghi rõ chỗ nào là ô tiêu đề, chỗ nào là ô mô tả, chỗ nào là nút Lưu. Khi bạn bật Current Tab, Muse đọc thẳng sơ đồ đó chứ không chỉ chụp ảnh màn hình. Nhờ vậy nó điền chữ vào đúng ô, không bị bấm lệch như mấy tool ghi tọa độ chuột ngày xưa.

Muse đã trả Plan xong. Mình đọc lướt bằng mắt. Tiêu đề gọn còn sáu mươi hai ký tự, mốc chapters cũ giữ nguyên. Mình gõ Duyệt, thực hiện bước hai.

Nhìn con trỏ chuột tự chạy trên YouTube Studio kìa. Nó xóa tiêu đề cũ, điền tiêu đề mới. Kéo xuống ô mô tả, dán bản mới gọn gàng. Mở phần Hiện thêm, điền lại bộ từ khóa. Rồi nó dừng hẳn tay lại, báo mình kiểm tra. Nút Lưu góc trên bên phải vẫn sáng xanh, chưa hề bị bấm. Mình rà lại một lượt rồi tự tay bấm Lưu. Xong một video trong chưa tới một phút.

Sang Demo hai: sửa bảng tính Excel trực tuyến hoặc Google Sheets.

Mình chuyển sang tab Excel Online theo dõi lịch đăng video và chi phí tháng này. Bạn làm y hệt trên Google Sheets cũng được. Bảng này đang có hai lỗi quen thuộc. Cột tỷ lệ hoàn thành bị lỗi chia cho không. Còn cột ngày tháng thì kẻ gạch chéo, người gạch ngang rất lộn xộn.

Mình chuyển Current Tab sang trang bảng tính này và giao yêu cầu cho Muse. Vẫn nguyên tắc cũ: kiểm tra trước, chỉ rõ lỗi ở ô nào, duyệt rồi mới sửa. Không bao giờ để AI tự xóa sheet gốc.

### 🎬 PROMPT 2 — Remote Current Tab kiểm tra & sửa lỗi bảng tính Excel / Google Sheets

> **Mục đích:** Muse đọc trực tiếp tab Excel Online / Google Sheets hiện tại, phát hiện lỗi công thức (`#DIV/0!`, sai vùng tham chiếu) và lỗi định dạng, lên plan rồi sửa từng ô có kiểm soát.
> **Conversation:** Tiếp tục hoặc mới trên Side Panel (gắn **Current Tab** = tab Excel Online / Google Sheets).
> **Chuẩn bị trước khi quay:** Tạo sẵn 1 sheet mẫu quản lý lịch video + chi phí (10–15 dòng), để sẵn 2–3 ô lỗi `#DIV/0!` và định dạng ngày không đều; nhân bản sẵn 1 tab backup để an toàn khi quay.
> **Prompt:**
> ```text
> Hãy đọc bảng tính đang mở ở tab hiện tại.
> Bước 1 (Plan): Quét toàn bộ các cột, liệt kê chính xác ô nào đang bị lỗi công thức (như #DIV/0!, #VALUE!) hoặc sai định dạng ngày tháng. Đề xuất công thức sửa an toàn dùng IFERROR và chuẩn định dạng YYYY-MM-DD. DỪNG LẠI chờ tôi duyệt.
> Bước 2 (Sau khi tôi duyệt): Thực hiện sửa công thức vào đúng các ô lỗi và thêm 1 hàng Tổng kết ở cuối bảng.
> QUY TẮC BẮT BUỘC: Không xóa cột hay xóa dòng dữ liệu gốc. Sửa xong báo lại danh sách ô đã thay đổi để tôi đối chiếu từng ô.
> ```
> **Kết quả mong đợi:** Muse chỉ rõ tọa độ các ô lỗi (ví dụ `F4`, `F7`), đề xuất công thức `IFERROR(...)`, chờ host gõ `"Duyệt"`, sau đó click thẳng vào từng ô trên Excel/Sheets để sửa công thức và thêm dòng tổng kết.

Trong lúc Muse quét bảng tính, bạn sẽ thấy sự khác biệt rất rõ so với cách làm cũ. Trước đây bạn tải file Excel về, ném lên chatbot, rồi tải file sửa về mở lại. Thường thì mất sạch màu sắc và định dạng bảng. Còn với Current Tab, Muse sửa trực tiếp ngay trên file sống mà team bạn đang dùng chung. Xong là có kết quả ngay, khỏi import hay export.

Muse báo xong rồi. Mình kiểm chứng bằng cách bấm từng ô để xem thanh công thức. Ô F4 đã bọc hàm IFERROR, hết báo lỗi đỏ. Cột ngày tháng đồng nhất theo chuẩn năm-tháng-ngày. Hàng tổng kết bên dưới khớp với số mình nhẩm. Rất sạch.

Giờ là Demo ba — phần dân lập trình thích nhất: dùng Muse Extension debug code ngay trên trình duyệt.

Mình mở tab web app đang chạy ở localhost. Hiện tại bấm nút Lọc dữ liệu thì trang đứng im. Thay vì copy cả đống HTML và log lỗi sang cửa sổ khác, mình mở DevTools tab Console rồi giao thẳng Current Tab này cho Muse soi.

### 🎬 PROMPT 3 — Remote Current Tab đọc lỗi DOM/Console & Debug Web App

> **Mục đích:** Cho Muse nhìn thẳng trang web đang lỗi (kèm Console / giao diện trên Current Tab), tái hiện thao tác bấm nút lỗi, chẩn đoán nguyên nhân gốc và chỉ rõ dòng code cần sửa.
> **Conversation:** Mới trên Side Panel (gắn **Current Tab** = tab `localhost` đang chạy web app bị lỗi; có thể mở sẵn DevTools Console hoặc cho Muse tương tác trang).
> **Chuẩn bị trước khi quay:** Chuẩn bị 1 bug front-end thực tế dễ thấy trên `localhost` (ví dụ: bấm nút Filter/Submit gây lỗi `TypeError: Cannot read properties of undefined` hoặc API trả 400 do sai tên param, hoặc CSS che mất nút bấm).
> **Prompt:**
> ```text
> Tab hiện tại là web app tôi đang phát triển chạy ở localhost.
> Khi tôi bấm nút "Lọc dữ liệu", giao diện không cập nhật đúng như mong đợi.
> Hãy làm theo đúng 3 bước:
> 1. Tương tác thử đúng thao tác bấm nút lọc trên trang hiện tại và đọc kỹ thông báo lỗi đang hiện (trên giao diện hoặc bảng Console).
> 2. Chẩn đoán nguyên nhân gốc bằng tiếng Việt ngắn gọn dễ hiểu cho Fresher (chỉ rõ biến nào bị lỗi, ở file/dòng nào nếu nhìn thấy stack trace).
> 3. Đề xuất đoạn code sửa tối giản nhất kèm cách test lại ngay sau khi sửa.
> Lưu ý: Chỉ phân tích và đề xuất code sửa, không tự ý sửa đổi dữ liệu production.
> ```
> **Kết quả mong đợi:** Muse tự bấm thử nút Lọc trên tab hiện tại, đọc đúng lỗi hiển thị/stack trace, chỉ ra đúng nguyên nhân gốc (ví dụ dữ liệu chưa kịp load bị `undefined` hoặc sai tên field) và viết ra đoạn fix 3–5 dòng rõ ràng.

Trong lúc Muse bấm thử và đọc lỗi, hãy nghĩ xem vì sao cách này cực kỳ đáng giá nếu bạn mới đi làm dev. Khi mới vào nghề, phần khó nhất của việc sửa bug không phải viết dòng code sửa. Phần khó nhất là mô tả đúng hiện trường vụ án. Bạn thấy nút không ăn, nhưng không biết lỗi nằm ở giao diện, ở mạng hay ở JavaScript. Khi AI ngồi chung đúng tab đó với bạn, nó tự tái hiện thao tác, nhìn trạng thái thật rồi chỉ thẳng chỗ đau.

Muse đã trả kết quả chẩn đoán. Hàm lọc đang đọc thuộc tính từ một biến bị rỗng trước khi API trả dữ liệu về. Nó gợi ý đúng ba dòng code kiểm tra an toàn. Mình quay sang VS Code, thêm đúng ba dòng đó, lưu file. Tải lại trình duyệt, bấm nút Lọc. Dữ liệu nhảy ra mượt mà ngay lập tức. Hết sạch lỗi đỏ trong Console.

Tóm gọn lại sau ba màn thực chiến. Một extension nhỏ gọn bên mép phải Chrome. Không cần dựng máy ảo. Không cần đưa mật khẩu cho bên thứ ba. Nó giúp bạn rút ngắn hàng giờ việc lặp lại trên YouTube Studio, Excel trực tuyến và cả lúc soi bug trình duyệt.

Nhưng nhớ kỹ một điều trước khi cài. AI càng có nhiều quyền trên trình duyệt thật, kỷ luật của bạn càng phải chặt. Luôn dùng Chrome profile riêng. Luôn bắt AI dừng lại trước khi Lưu, Đăng bài, Xóa dữ liệu hay Chuyển tiền. Và nhớ phím Esc là phanh khẩn cấp luôn nằm ngay dưới tay bạn. Công cụ giúp bạn đi nhanh hơn gấp năm lần. Nhưng người cầm vô lăng vẫn phải là bạn.

Link cài bản chính chủ Muse from Meta và trọn bộ ba prompt mình để sẵn dưới phần mô tả. Bạn muốn thử cho Muse remote tab nào đầu tiên: YouTube Studio, Excel, hay debug dự án của bạn? Comment bên dưới cho mình biết nhé. Hẹn gặp bạn ở tập tiếp theo của series Muse AI — mình sẽ cho Muse tự xin GPU miễn phí trên Google Colab. Mình là Richard. Lập trình là cuộc sống.

---

## PART 2 — SHOT LIST / SCREEN RECORDING GUIDE

**Tổng thời lượng mục tiêu: 13:30 (810s · ~1.453 từ thoại ≈ 108 wpm).**

**Cài đặt chuẩn màn hình (bắt buộc đồng nhất kênh):**
- **Chrome profile riêng cho quay video** (dark mode, ẩn bookmark bar, đóng toàn bộ tab nhạy cảm/ngân hàng/email cá nhân).
- **IDE (VS Code cho cảnh áp dụng fix Demo 3):** Theme **One Dark Pro**, font **JetBrains Mono ≥ 18px**, ẩn minimap & sidebar.
- **Browser zoom:** 115–125% để Side Panel của Muse Extension và chữ trên YouTube Studio / Excel đọc rõ trên điện thoại.
- **Bảo mật bắt buộc:** Blur email tài khoản Google/Microsoft/Meta, cookies, token và bất kỳ số liệu doanh thu cá nhân nào.

| # | Thời lượng | Loại | Narration tương ứng | Footage / Thao tác cụ thể | Ghi chú pacing |
|---|---:|---|---|---|---|
| 1 | 28s | **[BROWSER]** | "Ở tập trước, cái Board trên Muse… mới sửa được một nửa đã muốn bỏ máy." | Mở liền 4 tab YouTube Studio của 4 video cần sửa, chuyển qua lại thao tác copy-paste tay mệt mỏi. | Cold open nối thẳng từ EP05 — tạo tension quen thuộc. |
| 2 | 32s | **[BROWSER]** | "Chưa hết… vẫn đoán sai vì không nhìn thấy cấu trúc trang web thật." | Quick cuts 3 tab trên Chrome: YouTube Studio → Excel Online báo `#DIV/0!` → web app `localhost` bấm nút đứng im → cắt sang cảnh chụp ảnh dán vào ChatGPT. | Beat 2 — leo thang nỗi đau đa nhiệm trên trình duyệt. |
| 3 | 34s | **[BROWSER + DIAGRAM]** | "Vấn đề không phải AI kém thông minh… Không cần login lại." | Mở Chrome Web Store trang `Muse from Meta` → hình đồ họa đơn giản minh họa: Side Panel ngồi cạnh Current Tab dùng chung phiên đăng nhập sẵn (không lộ password). | Beat 3 — bước ngoặt rõ ràng, giới thiệu Side Panel & Current Tab. |
| 4 | 45s | **[BROWSER]** | "Hôm nay mình hướng dẫn bạn cài đúng bản chính chủ… đỡ bấm nhầm." | Quay thật thao tác tìm `Muse from Meta` trên Chrome Web Store: zoom cận cảnh dòng publisher **Meta Platforms, Inc.** và đoạn ID `jnakhhjmpmoohbjgfccbccfoifnmbdjd` trên URL → bấm Thêm vào Chrome. | Cảnh cảnh báo chống extension giả — giữ rõ 3–4s ở phần publisher. |
| 5 | 42s | **[BROWSER + DIAGRAM]** | "Cài xong… giành lại quyền điều khiển ngay lập tức." | Bấm icon mảnh ghép → ghim Muse → mở Side Panel → hiện 3 quy tắc an toàn trên nền tối: (1) Profile Chrome riêng, (2) Không đọc mật khẩu/lịch sử, (3) Phím **Esc** = Phanh khẩn cấp. | Nhấn mạnh tinh thần an toàn của series. |
| 6 | 35s | **[BROWSER]** | "Giờ vào Demo một… DỪNG LẠI trước nút Lưu để mình kiểm tra." | Mở tab YouTube Studio Chi tiết video (video cần tối ưu) → bật Side Panel Muse → chọn gắn **Current Tab** → dán **PROMPT 1** và bấm Enter. | Zoom rõ nút chọn Current Tab trước khi gửi prompt. |
| 7 | 65s | **[BROWSER + DIAGRAM]** | *Narrate over fast-forward:* "Trong lúc Muse đang quét trang… mấy công cụ ghi tọa độ chuột ngày xưa." | **Tua nhanh 4–6x** cảnh Muse quét trang YouTube Studio; overlay sơ đồ Excalidraw giải thích **DOM = sơ đồ căn nhà** (chỉ rõ ô Title, ô Description, nút Save). | **Narrate Over Fast-Forward** — không có dead time. |
| 8 | 85s | **[BROWSER]** | "Muse đã trả Plan xong… Xong một video trong chưa tới một phút." | Dừng tua. Rà Plan của Muse → gõ `"Duyệt, thực hiện bước 2"` → quay **real-time hoặc tua 2x** cảnh Muse tự điền Title, Description, Tags → **giữ 4s ở cảnh Muse DỪNG trước nút Lưu** (overlay chữ "CHỜ NGƯỜI DUYỆT") → tay host tự bấm Lưu. | Cảnh "wow" nhất Demo 1 — giữ khoảnh khắc tay host bấm Lưu. |
| 9 | 45s | **[BROWSER]** | "Sang Demo hai… Không bao giờ để AI tự xóa sheet gốc." | Chuyển sang tab Excel Online / Google Sheets mẫu: zoom cận các ô báo đỏ `#DIV/0!` và cột ngày lộn xộn → chuyển ngữ cảnh Current Tab sang sheet → dán **PROMPT 2**. | Giới thiệu rõ 2 lỗi thực tế trước khi prompt. |
| 10 | 82s | **[BROWSER + DIAGRAM]** | *Narrate over fast-forward:* "Trong lúc Muse quét bảng tính… Rất sạch." | **Tua nhanh 4–6x** lúc Muse đọc & sửa công thức sau khi host gõ `"Duyệt"` (overlay so sánh: cách cũ tải lên/tải xuống mất format vs sửa trực tiếp trên file sống) → Dừng tua, click từng ô `F4`, `F7` zoom thanh công thức `IFERROR` và hàng Tổng kết để kiểm chứng. | Kiểm chứng trực tiếp bằng thanh công thức thật. |
| 11 | 40s | **[BROWSER]** | "Giờ là Demo ba… giao thẳng Current Tab này cho Muse soi." | Chuyển sang tab `localhost` web app demo: bấm nút "Lọc dữ liệu" cho thấy giao diện đứng im → mở DevTools tab Console hiện dòng lỗi đỏ → gắn Current Tab → dán **PROMPT 3**. | Đảm bảo font DevTools Console ≥ 16px dễ đọc. |
| 12 | 105s | **[BROWSER + IDE]** | *Narrate over fast-forward + Demo fix:* "Trong lúc Muse bấm thử… Hết sạch lỗi đỏ trong Console." | **Tua nhanh 4x** cảnh Muse tương tác nút Lọc và đọc lỗi → Dừng tua đọc phần chẩn đoán rõ ràng của Muse → chuyển sang **VS Code (One Dark Pro, 18px)** dán đúng 3 dòng fix, lưu file → quay lại Chrome reload, bấm nút Lọc → bảng dữ liệu hiện mượt, Console sạch bóng lỗi đỏ! | Climax dành cho dev — đối chiếu trước/sau cực đã mắt. |
| 13 | 55s | **[DIAGRAM + B-ROLL]** | "Tóm gọn lại bức tranh… vẫn phải nằm trong tay người ngồi trước màn hình." | Tổng kết 3 tab vừa làm (YouTube Studio + Excel + Localhost Debug) → hiện 3 quy tắc vàng: Profile riêng · Dừng trước Save/Publish · Phím **Esc** phanh khẩn cấp. | Beat 5 + Beat 6 (thẳng thắn, thực tế). |
| 14 | 55s | **[B-ROLL]** | *Nhịp thở + minh họa thực tế phím Esc:* Quay 1 cảnh bonus nhanh bấm **Esc** ngắt tay Muse ngay giữa lúc nó đang di chuyển chuột (hoặc chèn ở cuối cảnh 5/13). | Quay tay nhấn phím `Esc` trên bàn phím cơ + màn hình Side Panel lập tức hiện trạng thái đã dừng. | Tăng độ tin cậy — chứng minh phanh khẩn cấp chạy thật. |
| 15 | 62s | **[B-ROLL + OUTRO]** | "Link cài bản chính chủ… Mình là Richard. Lập trình là cuộc sống." | Hiện card link Chrome Web Store chính chủ + bộ 3 prompt ở mô tả → câu hỏi comment → teaser tập sau (EP07 — Muse + Google Colab GPU T4 free) → Outro kênh. | Gọn, không nói subscribe/like/bell. |

**Tổng thời lượng: 810s (đúng 13:30).**

### Thứ tự quay đề xuất (batch recording)
1. **Chuẩn bị trước khi bấm Record (15 phút):**
   - Tạo 1 Chrome profile sạch (đăng nhập sẵn YouTube Studio, Excel Online/Google Sheets mẫu, và tài khoản Muse; đăng xuất ngân hàng/email nhạy cảm).
   - Chuẩn bị sẵn file bảng tính mẫu 10–15 dòng có 2–3 ô `#DIV/0!` và ngày không đều (tạo sẵn 1 sheet backup).
   - Chạy sẵn web app demo trên `localhost` có 1 lỗi nút Lọc rõ ràng hiện trong Console.
2. **Quay màn hình Chrome + VS Code liền mạch:** Cảnh 1–2 (nỗi đau) → Cảnh 4–5 (cài bản chính chủ + test phím `Esc`) → Cảnh 6–8 (Demo 1 YouTube Studio) → Cảnh 9–10 (Demo 2 Excel/Sheets) → Cảnh 11–12 (Demo 3 Debug `localhost` + fix trong VS Code).
3. **Vẽ 2 hình Excalidraw nền tối `#0D1117`:** Sơ đồ Side Panel + Current Tab / DOM (Cảnh 3 & 7) và Sơ đồ 3 quy tắc an toàn (Cảnh 5 & 13).
4. **Chèn B-roll tay gõ phím cơ (cận cảnh bấm `Esc`) và desk setup ban đêm** cho Cảnh 13–15.

---

## PART 3 — THUMBNAIL IMAGE PROMPTS

**Prompt 1 — "Remote Current Tab Đa Nhiệm" (khuyên dùng):**

A cinematic photograph of a dark developer desk at night with an angled ultrawide monitor on the right side showing a Chrome browser window with a glowing neon green AI side panel actively controlling three translucent holographic tabs floating slightly out of the screen representing YouTube Studio video settings, a spreadsheet with green checkmarks, and a dark code debugger console, dark moody lighting, monitor glow illuminating a backlit mechanical keyboard and coffee cup, code and syntax highlighting in green and cyan on a dark background, shallow depth of field, bokeh city lights through a rainy window, 8k, photorealistic, like a high-end tech commercial or developer documentary. Not a screenshot, not a tutorial, not cartoon.

**Prompt 2 — "AI Điều Khiển Chrome Không Cần Mật Khẩu":**

A cinematic photograph of a developer's hands resting near a glowing mechanical keyboard with one finger hovering above a highlighted glowing cyan Esc key, while on the right side a sharp dark-mode monitor displays a Chrome browser side panel with glowing neon green control lines reaching directly into an active spreadsheet and dark IDE debugger tab, dark moody lighting, monitor glow illuminating the scene in green and cyan on dark background, shallow depth of field, bokeh city lights through window, 8k, photorealistic, like a high-end tech commercial or developer documentary. Not a screenshot, not a tutorial, not cartoon.

**Prompt 3 — "Soi Bug Trực Tiếp Trên Trình Duyệt":**

A cinematic close-up photograph of a sleek dark monitor on the right side displaying a split browser debugger console with red error traces turning into glowing neon green passing lines via a glowing Chrome AI extension side panel, reflection of glowing neon green code on eyeglasses sitting on a dark desk beside a mechanical keyboard, dark moody lighting, film grain, shallow depth of field, bokeh city lights through window, 8k, photorealistic, like a high-end tech commercial or developer documentary. Not a screenshot, not a tutorial, not cartoon.

---

## PART 4 — TITLES (10), SEO DESCRIPTION & TAGS

### 10 Titles

1. Muse Chrome Extension: Cho AI điều khiển thẳng tab Chrome sửa Video, Excel & Debug code | Lập trình là cuộc sống
2. Đừng copy-paste qua ChatGPT nữa! Dùng Muse Extension remote thẳng tab Chrome đang mở | Lập trình là cuộc sống
3. Hướng dẫn dùng Muse from Meta trên Chrome: Sửa YouTube, Excel & soi bug không cần gửi mật khẩu | Lập trình là cuộc sống
4. 1 Extension biến Chrome thành trợ lý AI thật: Tự sửa Video, sửa công thức Excel & Debug web | Lập trình là cuộc sống
5. Cách tôi để Muse điều khiển thẳng tab trình duyệt — nhưng vẫn giữ nút phanh Esc | Lập trình là cuộc sống
6. Muse Chrome Extension từ A–Z: Cài bản chính chủ, remote Current Tab và 3 quy tắc an toàn | Lập trình là cuộc sống
7. AI ngồi chung tab Chrome với bạn: Demo thật sửa YouTube Studio, Excel và Debug localhost | Lập trình là cuộc sống
8. Hết cảnh chụp màn hình gửi AI: Muse Extension đọc thẳng DOM để sửa web và Excel cho bạn | Lập trình là cuộc sống
9. Remote Current Tab bằng Muse AI: 3 việc dev & văn phòng tiết kiệm hàng giờ mỗi tuần | Lập trình là cuộc sống
10. Coi chừng Extension giả! Hướng dẫn cài & dùng Muse Chrome Extension an toàn tuyệt đối | Lập trình là cuộc sống

**Khuyên dùng:** Title #2 (đánh thẳng vào nỗi đau copy-paste hằng ngày) hoặc Title #1 (rõ cả 3 từ khóa kéo search: Muse Chrome Extension + Video + Excel + Debug).

### SEO Description (copy-paste)

```text
Mệt mỏi vì cứ phải copy từng lỗi code, tải đi tải lại file Excel hay mở chục tab YouTube Studio sửa tay? Video này hướng dẫn cài đúng bản chính chủ Muse Chrome Extension ("Muse from Meta") và bật chế độ remote Current Tab để AI làm việc trực tiếp ngay trên tab trình duyệt bạn đang đăng nhập — không cần đưa mật khẩu, không cần login lại.

✅ Demo chạy thật trong video (theo quy trình 6 bước: Plan → Review → Approve → Kiểm chứng):
• Cách kiểm tra đúng extension chính chủ của Meta (tránh extension giả đánh cắp phiên đăng nhập)
• 3 quy tắc an toàn sống còn: Profile Chrome riêng · Luôn dừng trước nút Lưu/Đăng · Phím Esc giành quyền ngay lập tức
• Demo 1 — Remote Current Tab trên YouTube Studio: Muse tự đọc metadata, tối ưu Title/Description/Tags và DỪNG trước nút Lưu
• Demo 2 — Remote Current Tab trên Excel Online / Google Sheets: Quét lỗi #DIV/0!, bọc IFERROR, chuẩn hóa ngày tháng trực tiếp trên file sống
• Demo 3 — Remote Current Tab Debug Web App (localhost): Tự bấm tái hiện lỗi, đọc Console/DOM, chỉ rõ nguyên nhân gốc và đoạn code sửa

⏱️ Nội dung video:
00:00 Mở đầu — Nỗi đau mở chục tab sửa tay & copy-paste cho AI
01:00 Bước ngoặt — Muse Chrome Extension & cơ chế Remote Current Tab
01:34 Hướng dẫn cài đúng bản chính chủ "Muse from Meta" (tránh hàng giả)
02:19 3 quy tắc an toàn bắt buộc & phanh khẩn cấp phím Esc
03:01 Demo 1 — Remote Current Tab sửa Title, Description, Tags trên YouTube Studio
05:21 Demo 2 — Remote Current Tab sửa lỗi công thức Excel / Google Sheets
07:18 Demo 3 — Remote Current Tab Debug code web app trên localhost + VS Code
09:33 Test thật phím Esc & Tổng kết 3 quy tắc giữ quyền kiểm soát
11:58 Link cài đặt, bộ 3 Prompt & Hẹn tập sau (Google Colab GPU T4 free)

🔗 Link chính thức & Tài liệu:
• Muse from Meta (Chrome Web Store chính chủ — ID: jnakhhjmpmoohbjgfccbccfoifnmbdjd): https://chromewebstore.google.com/detail/muse-from-meta/jnakhhjmpmoohbjgfccbccfoifnmbdjd
• Xem lại bản Short giới thiệu Muse vào Chrome (57s): https://www.youtube.com/shorts/S-UgD5OxSgE
• Trọn bộ Prompt trong video (GitHub): [Đính kèm link repo/nhánh Git trước khi đăng]

📺 Xem trọn Series Muse AI (AI làm, người giữ quyền quyết định):
▸ EP05 — Tạo Board theo dõi kênh YouTube trên Muse: [link khi đăng]
▸ Trọn playlist Học Muse AI Từ A–Z: https://www.youtube.com/playlist?list=PL1S8nE2JiPOP37phVwiQgaF8TCrd4-xRy

Bạn muốn thử cho Muse remote tab nào đầu tiên: YouTube Studio, Excel hay debug dự án? Comment chia sẻ nhé!

#MuseAI #MuseExtension #ChromeExtension #AIAgent #DebugCode #ExcelAI #LapTrinh #LapTrinhLaCuocSong
```

### YouTube Tags (copy-paste)

```text
muse chrome extension, muse from meta, hướng dẫn sử dụng muse extension, muse ai chrome, remote current tab muse, ai điều khiển trình duyệt, ai sửa excel tự động, ai sửa youtube studio, ai debug code trên chrome, ai agent browser, extension ai cho chrome, muse ai tiếng việt, hướng dẫn muse ai, học lập trình với ai, vibe coding, tự động hóa công việc bằng ai, công cụ ai cho developer, lập trình là cuộc sống
```

---

## PART 5 — THUMBNAIL PACKAGE (3 OPTIONS)

### Option 1 — "AI Điều Khiển Tab Chrome" (khuyên dùng)

**5a. Dedicated Image Prompt (16:9, x4 resolution):**
> A cinematic photograph, sleek dark coding desk setup positioned on the right side with an angled glowing monitor showing a Chrome browser controlled by a luminous neon green AI side panel extending glowing neon light connections to floating miniature icons of a YouTube video panel, a glowing green Excel spreadsheet grid, and a dark code debugger console, dramatic neon lighting in green and cyan, floating syntax highlights reflecting on a dark glass desk and backlit mechanical keyboard, dark moody background with night rain and city bokeh, high contrast, dramatic rim lighting, deep shadows, vivid saturated neon colors, subject positioned on the right side of the frame leaving empty dark space on the left for text, 8k, 16:9. Photorealistic, not cartoon or illustration.

**5b. Text Spec (left-aligned, stacked, ALL CAPS):**
- Line 1 (WHITE `#FFFFFF`): `MUSE CHROME`
- Line 2 (NEON GREEN `#00FF41`): `TỰ SỬA TAB`
- Line 3 (WHITE `#FFFFFF`): `VIDEO · EXCEL · CODE`
- Optional dark badge (`#1a1a2e`, viền neon `#00FF41`): `KHÔNG CẦN ĐƯA MẬT KHẨU`

---

### Option 2 — "Hết Cảnh Copy-Paste" (A/B test nỗi đau)

**5a. Dedicated Image Prompt (16:9, x4 resolution):**
> A cinematic photograph, hooded developer silhouette positioned on the right side sitting back calmly at a dark workstation while a glowing neon green cursor trail moves autonomously across a dark Chrome browser monitor fixing red spreadsheet errors and red console bugs into bright green passing states, dramatic neon lighting in green and cyan with subtle warm amber rim light, dark moody background with rainy city bokeh, high contrast, dramatic rim lighting, deep shadows, vivid saturated neon colors, subject positioned on the right side of the frame leaving empty dark space on the left for text, 8k, 16:9. Photorealistic, not cartoon or illustration.

**5b. Text Spec (left-aligned, stacked, ALL CAPS):**
- Line 1 (WHITE `#FFFFFF`): `AI NGỒI CHUNG`
- Line 2 (NEON GREEN `#00FF41`): `TAB CHROME`
- Line 3 (WHITE `#FFFFFF`): `VỚI BẠN!`
- Optional dark badge (`#1a1a2e`, viền neon `#00FF41`): `MUSE EXTENSION · A–Z`

---

### Option 3 — "Phanh Khẩn Cấp Esc" (A/B test góc an toàn dev)

**5a. Dedicated Image Prompt (16:9, x4 resolution):**
> A cinematic photograph, dramatic close-up of a developer's hand on the lower right hovering over a brightly glowing neon green Esc key on a dark mechanical keyboard in front of an angled dark-mode Chrome monitor running an active AI agent side panel editing code and spreadsheets, dramatic neon lighting in green and purple, glowing code text reflecting on the keycaps and desk surface, dark moody background with dark fog and city bokeh, high contrast, dramatic rim lighting, deep shadows, vivid saturated neon colors, subject positioned on the right side of the frame leaving empty dark space on the left for text, 8k, 16:9. Photorealistic, not cartoon or illustration.

**5b. Text Spec (left-aligned, stacked, ALL CAPS):**
- Line 1 (WHITE `#FFFFFF`): `CHO AI CẦM`
- Line 2 (NEON GREEN `#00FF41`): `CHUỘT CHROME`
- Line 3 (WHITE `#FFFFFF`): `CÓ AN TOÀN?`
- Optional dark badge (`#1a1a2e`, viền neon `#00FF41`): `DEMO THẬT · MUSE EXTENSION`

---

### 5c. Typography Specs (Canva / Photoshop)
- **Canvas:** `1280×720`.
- **Font:** **Anton** (Google Fonts, miễn phí, đầy đủ dấu tiếng Việt) cho tiêu đề chính; **JetBrains Mono Bold** cho badge phụ.
- **Kích thước & bố cục:** Mỗi dòng cao `15–20%` chiều cao khung hình (`~105–135px` trên `1280×720`), line spacing `0.85–1.05` (đủ khoảng thở cho dấu tiếng Việt không chạm nhau). Khối chữ nằm gọn `1/3` khung hình bên trái.
- **Màu sắc:** Chỉ dùng **NEON GREEN `#00FF41`** cho cụm từ nhấn và **WHITE `#FFFFFF`** cho chữ thường; badge nền tối `#1a1a2e` viền neon `#00FF41`.
- **Hiệu ứng Neon Glow & Stroke:** Nhân đôi layer chữ, blur `8–12px` đặt phía sau cùng màu neon ở opacity `60–70%`; thêm viền đen `6–10px` quanh từng chữ để nổi rõ ở kích thước nhỏ `320×180`.
- **Bố cục an toàn:** Không đặt chữ đè lên bàn tay, phím `Esc`, hay khu vực chính của màn hình; phủ lớp scanline/noise mờ nhẹ đồng nhất kênh.
- **Khuyến nghị:** Tạo ảnh nền sạch không chữ từ AI rồi tự ghép chữ trên **Canva** để giữ typography đồng nhất toàn kênh và đảm bảo 100% chính xác dấu tiếng Việt.
