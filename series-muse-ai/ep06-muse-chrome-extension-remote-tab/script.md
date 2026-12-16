# EP06 — Hướng Dẫn Dùng Muse Chrome Extension: Điều Khiển Active Tab Quản Lý Kênh, Sửa Excel Và Debug Code

> **Trạng thái:** 🟡 Chuẩn bị quay
> **Series:** Series Muse AI — AI Làm, Người Giữ Quyền Quyết Định
> **Chủ đề:** Cài đặt và sử dụng Muse Chrome Extension (`Muse from Meta`) để điều khiển trực tiếp tab trình duyệt đang mở (Current / Active Tab): tối ưu metadata video YouTube Studio, tương tác quản lý kênh trên Facebook (tìm & lọc các kênh chất lượng để follow), sửa công thức bảng tính Excel/Google Sheets, và debug web app ngay trên trình duyệt
> **Short liên quan:** https://www.youtube.com/shorts/S-UgD5OxSgE (*"Muse Chính Thức Vào Chrome: Nó Dùng Luôn Tài Khoản Bạn Đã Đăng Nhập!"*, 57s — 2026-11-13)
> **Kênh:** [@laptrinhlacuocsong](https://youtube.com/@laptrinhlacuocsong)
> **Target runtime:** ~15:00 (900s · ~1.620 từ lời thoại ≈ 108 wpm)
> **Outcome:** Viewer cài đúng bản chính chủ `Muse from Meta` (không dính extension giả), hiểu cơ chế điều khiển Active Tab dùng phiên đăng nhập sẵn an toàn (`Esc` giành quyền ngay, đăng xuất tài khoản nhạy cảm), và thực hành trọn 4 tình huống thật theo workflow 6 bước: sửa video YouTube Studio, quản lý kênh trên Facebook & lọc kênh tốt để follow, sửa bảng tính Excel/Sheets, và debug code trên browser.

---

## PART 1 — SCRIPT

Bốn video mới đăng đang flop — tiêu đề quá dài, mô tả chưa tối ưu. Ở tập trước, cái Board của Muse vừa chỉ thẳng mặt mình chuyện đó. Nghe thì đơn giản: vào YouTube Studio sửa từng tập là xong. Nhưng mở bốn tab lên, copy từng tiêu đề, dán từng mô tả, gắn lại hai mươi cái tag. Mới sửa một nửa đã muốn bỏ máy.

Tối nào người làm kênh hay dân dev cũng kẹt giữa rừng tab như vậy. Tab đầu chỉnh YouTube Studio. Tab hai mở Facebook quản lý kênh, mò tìm trang cùng ngách chất lượng để follow mà toàn đụng nhóm rác. Tab ba mở Excel trực tuyến lỗi đỏ lòm. Tab cuối là web app localhost vỡ giao diện. Bạn chụp màn hình ném qua Chát-gi-pi-ti. Nó vẫn đoán sai vì không thấy cấu trúc trang thật.

Vấn đề không phải AI kém. Vấn đề là bạn bắt AI đứng ngoài nhìn qua lỗ khóa. Cho nó chạy trên trình duyệt ảo riêng thì phải đăng nhập lại từ đầu. Vừa phiền, vừa dễ bị khóa xác minh tài khoản.

Và đây là bước ngoặt. Meta vừa đưa chính thức Muse Chrome Extension lên Chrome Web Store. Nó không phải tiện ích tóm tắt bài viết. Nó là AI agent nằm trong Side Panel — thanh trượt gắn ngay cạnh trang web đang mở. Bạn bật quyền Current Tab. Muse nhìn và điều khiển trực tiếp đúng active tab trước mắt bạn. Nó dùng luôn phiên đăng nhập sẵn trên Chrome. Không gửi mật khẩu. Không login lại.

Mình sẽ cài bản chính chủ, khóa ba chốt an toàn, rồi thả Muse điều khiển active tab qua bốn màn thực chiến. Một: tối ưu video YouTube Studio. Hai: quản lý kênh trên Facebook, giao nó tìm và lọc kênh chất lượng để follow. Ba: sửa bảng tính Excel. Bốn: debug lỗi code ngay trên trình duyệt.

Bước đầu tiên: cài đúng bản chính chủ. Trên Chrome Web Store có nhiều extension giả mạo để đánh cắp phiên đăng nhập. Bạn tìm tên Muse from Meta và kiểm tra hai chỗ. Nhà phát hành phải ghi Meta Platforms, Inc. Tiếp theo là đúng mã định danh trên đường link dưới mô tả.

Cài xong, bấm biểu tượng mảnh ghép góc phải Chrome và ghim Muse ra ngoài. Bấm vào là Side Panel trượt ra bên phải. Trước khi chạm vào tab nào, nhớ ba chốt an toàn. Một: dùng Chrome profile riêng cho công việc, đăng xuất sạch ngân hàng hay trang nhạy cảm. Hai: Muse chỉ thấy đúng tab bạn cấp quyền, không đọc mật khẩu hay lịch sử duyệt web. Ba: thấy chuột bấm lệch ý, gõ ngay phím Esc. Bạn giành lại quyền tức thì.

Giờ vào Demo một: điều khiển tab hiện tại để sửa video thật trên YouTube Studio.

Mình mở sẵn trang chi tiết của một video bị flop. Ở góc dưới khung chat Muse, mình chọn gắn Current Tab. Đúng quy trình sáu bước của series: bắt Muse đọc trang, lên plan chỗ cần sửa, rồi DỪNG LẠI trước nút Lưu để mình duyệt.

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

Trong lúc Muse quét trang, mình giải thích nhanh cơ chế bên dưới. Trình duyệt dựng trang web nhờ cấu trúc cây gọi là DOM. Hiểu đơn giản, DOM giống bản vẽ thiết kế căn nhà. Nó ghi rõ đâu là ô tiêu đề, đâu là ô mô tả, đâu là nút Lưu. Khi bật Current Tab, Muse đọc thẳng bản vẽ đó chứ không đoán mò qua ảnh chụp. Nhờ vậy nó điền chữ trúng từng ô, không bấm trượt như tool tọa độ chuột ngày xưa.

Muse trả Plan xong. Mình rà nhanh bằng mắt. Tiêu đề gọn còn sáu mươi hai ký tự, mốc chapters cũ giữ nguyên. Mình gõ: Duyệt, thực hiện bước hai.

Con trỏ tự chạy trên YouTube Studio. Nó xóa tiêu đề cũ, điền bản mới. Cuộn xuống ô mô tả, dán nội dung gọn gàng. Mở mục Hiện thêm, điền lại bộ từ khóa rồi dừng hẳn tay. Nút Lưu góc trên vẫn sáng xanh, chưa hề bị bấm. Mình kiểm tra lần cuối rồi tự tay bấm Lưu. Xong một video chưa tới một phút.

Sang Demo hai: tương tác quản lý kênh ngay trên active tab Facebook.

Khi bạn xây kênh công nghệ hay quản lý Fanpage, việc tìm các kênh chất lượng cùng ngách để follow rất tốn sức. Follow đúng nguồn tốt thì bảng tin của kênh luôn có ý tưởng sạch để bắt xu hướng. Nhưng tự tìm trên Facebook thì mười trang hiện ra hết bảy trang reup hoặc spam câu view.

Mình mở tab Facebook đang ở tư cách quản trị kênh. Chuyển gắn Current Tab sang đúng tab Facebook này. Mình giao Muse tự điều khiển ô tìm kiếm, lướt đọc bài của từng trang để lọc ra kênh chất lượng thật, rồi chờ mình duyệt mới bấm follow.

### 🎬 PROMPT 2 — Điều khiển Active Tab Facebook tìm kiếm & lọc kênh chất lượng để Follow

> **Mục đích:** Cho Muse điều khiển trực tiếp active tab Facebook (đang ở tư cách kênh/Page hoặc tài khoản làm nghề), tự gõ tìm kiếm, mở/cuộn đánh giá chất lượng nội dung các trang cùng ngách, lập danh sách đề xuất và chỉ bấm Follow các kênh được host duyệt.
> **Conversation:** Mới trên Side Panel (gắn **Current Tab** = active tab Facebook đã đăng nhập sẵn).
> **Chuẩn bị trước khi quay:** Chuyển Facebook sang giao diện Fanpage của kênh (hoặc profile chuyên môn sạch trên Chrome profile quay video); ẩn hộp chat Messenger góc dưới để màn hình gọn, không lộ tin nhắn cá nhân.
> **Prompt:**
> ```text
> Hãy điều khiển tab Facebook hiện tại để giúp tôi quản lý nguồn theo dõi cho kênh lập trình & AI.
> Bước 1 (Tìm kiếm & Lập Plan): Tự bấm vào ô tìm kiếm trên Facebook, tìm các Trang (Pages) về chủ đề "Software Engineering", "AI Engineering" hoặc cộng đồng lập trình chất lượng. Lướt xem nội dung vài bài đăng gần nhất để loại bỏ các trang rác/reup/câu view, chọn ra đúng 5 kênh chất lượng nhất. Trình bày bảng tóm tắt gồm: Tên kênh, Chủ đề chính, Lý do đáng follow — rồi DỪNG LẠI chờ tôi duyệt.
> Bước 2 (Sau khi tôi duyệt): Chỉ điều khiển tab mở và bấm nút "Theo dõi" (Follow) đúng những kênh tôi chỉ định theo số thứ tự.
> QUY TẮC BẮT BUỘC: Tuyệt đối không tự ý bình luận, thả cảm xúc dạo, nhắn tin hay đăng bài trên kênh của tôi.
> ```
> **Kết quả mong đợi:** Muse tự click thanh Search của Facebook trên active tab, gõ từ khóa, chuyển sang bộ lọc Trang (Pages), cuộn đọc bài để thẩm định chất lượng, trả về shortlist 5 kênh kèm nhận xét sát thực tế và dừng lại chờ lệnh. Sau khi host gõ `"Duyệt follow kênh số 1, 2 và 4"`, Muse tự mở và bấm Follow đúng 3 kênh đó.

Trong lúc Muse tự gõ tìm kiếm và cuộn thẩm định từng trang Facebook, bạn sẽ thấy lợi thế lớn của active tab. Facebook quét bot rất gắt. Nếu bạn nhét cookie vào tool chạy ngầm hay đăng nhập trên trình duyệt ảo lạ, tài khoản quản trị kênh rất dễ dính checkpoint khóa xác minh. Còn ở đây, Muse thao tác ngay trên phiên Chrome thật bạn dùng mỗi ngày. AI gánh phần lọc rác mỏi mắt, còn quyền chọn kênh giữ sạch bảng tin vẫn do bạn quyết.

Muse đã lọc xong năm kênh kèm nhận xét cụ thể. Nó chỉ rõ trang nào sâu về kiến trúc hệ thống, trang nào mạnh về AI thực chiến. Hai trang thiên về tin đại trà nên mình loại. Mình gõ: Duyệt follow kênh số một, hai và bốn.

Chuột trên Facebook tự mở đúng ba trang đó, bấm Theo dõi từng kênh rồi dừng lại. Không bấm nhầm trang ngoài danh sách. Không tự bình luận hay thả cảm xúc dạo. Mình mở mục Đang theo dõi của kênh kiểm chứng lại. Ba trang chất lượng đã nằm gọn trong danh sách. Đỡ đứt nửa tiếng lướt lọc tay mỗi tuần.

Sang Demo ba: sửa bảng tính Excel trực tuyến hoặc Google Sheets.

Mình chuyển qua tab Excel Online theo dõi lịch đăng video và chi phí tháng này. Trên Google Sheets bạn làm y hệt. Bảng đang dính hai lỗi quen thuộc. Cột tỷ lệ hoàn thành báo lỗi chia cho không. Cột ngày tháng thì kẻ gạch chéo, người gạch ngang rất lộn xộn.

Mình gắn Current Tab sang trang bảng tính và giao việc cho Muse. Nguyên tắc cũ: chỉ rõ ô nào lỗi trước, mình duyệt rồi mới gõ công thức sửa. Không xóa dữ liệu gốc.

### 🎬 PROMPT 3 — Remote Current Tab kiểm tra & sửa lỗi bảng tính Excel / Google Sheets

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

Trong lúc Muse sửa bảng tính, khác biệt so với cách cũ lộ rõ ngay. Trước đây bạn phải tải file Excel về, ném lên chatbot, rồi tải file mới về mở lại. Thường thì mất sạch màu sắc và định dạng bảng. Với Current Tab, Muse gõ công thức ngay trên file sống mà cả nhóm đang dùng chung. Xong là đồng bộ luôn.

Muse báo hoàn tất kèm danh sách ô vừa sửa. Mình bấm từng ô soi thanh công thức kiểm chứng. Ô F4 và F7 đã bọc hàm IFERROR, hết lỗi đỏ. Cột ngày tháng đồng nhất chuẩn năm-tháng-ngày. Hàng tổng kết cuối bảng khớp chuẩn số mình nhẩm.

Và giờ là Demo bốn — màn dân lập trình thích nhất: debug code ngay trên trình duyệt.

Mình mở tab web app đang chạy ở localhost. Bấm nút Lọc dữ liệu thì giao diện đứng im. Thay vì copy HTML và log lỗi sang cửa sổ khác, mình bật bảng Console rồi giao thẳng active tab này cho Muse soi.

### 🎬 PROMPT 4 — Remote Current Tab đọc lỗi DOM/Console & Debug Web App

> **Mục đích:** Cho Muse nhìn thẳng trang web đang lỗi (kèm Console / giao diện trên Current Tab), tái hiện thao tác bấm nút lỗi, chẩn đoán nguyên nhân gốc và chỉ rõ dòng code cần sửa.
> **Conversation:** Mới trên Side Panel (gắn **Current Tab** = tab `localhost` đang chạy web app bị lỗi; mở sẵn DevTools Console bên dưới để viewer thấy rõ dòng lỗi).
> **Chuẩn bị trước khi quay:** Chuẩn bị 1 bug front-end thực tế dễ thấy trên `localhost` (ví dụ: bấm nút Filter/Submit gây lỗi `TypeError: Cannot read properties of undefined` do chưa kiểm tra dữ liệu rỗng trước khi `.filter()`).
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
> **Kết quả mong đợi:** Muse tự bấm thử nút Lọc trên tab hiện tại, đọc đúng lỗi hiển thị/stack trace, chỉ ra đúng nguyên nhân gốc (dữ liệu chưa kịp trả về bị `undefined`) và viết ra đoạn fix 3–5 dòng rõ ràng.

Trong lúc Muse bấm thử nút lỗi, hãy nhớ lại hồi mới làm Fresher. Khi gặp bug giao diện, khó nhất không phải viết dòng code sửa. Khó nhất là mô tả đúng hiện trường. Nút không ăn, nhưng bạn không rõ lỗi ở HTML, API hay biến JavaScript bị rỗng. Khi AI ngồi chung tab, nó tự tái hiện thao tác, nhìn hiện trường thật rồi chỉ thẳng chỗ đau.

Muse trả chẩn đoán rất gọn. Hàm lọc đang đọc thuộc tính từ biến rỗng trước khi API kịp trả dữ liệu. Nó chỉ đúng file và gợi ý ba dòng kiểm tra an toàn. Mình qua VS Code, đọc hiểu rồi thêm đúng ba dòng đó, lưu file. Quay lại Chrome tải lại trang, bấm Lọc dữ liệu. Danh sách hiện mượt mà, Console sạch bóng lỗi đỏ.

Nhìn lại bốn màn thực chiến vừa rồi. Một thanh trượt nhỏ bên mép phải Chrome, không máy ảo, không lộ mật khẩu. Từ sửa video YouTube, điều khiển Facebook lọc kênh tốt để follow, sửa Excel, tới soi bug localhost — tất cả chạy ngay trên tab bạn đang mở.

Nhưng AI càng sát trình duyệt thật, tay lái của bạn càng phải chắc. Luôn tách Chrome profile riêng, bắt AI dừng trước nút Lưu, Theo dõi hay Đăng bài, và đặt ngón tay cạnh phanh khẩn cấp Esc. Công cụ giúp đi nhanh gấp năm lần, nhưng người chọn hướng rẽ vẫn là bạn.

Link cài bản chính chủ Muse from Meta và nhánh Git chứa bộ bốn prompt mình để dưới mô tả. Bạn định cho Muse điều khiển active tab nào đầu tiên: YouTube, Facebook, Excel hay localhost, hãy bình luận chia sẻ nhé. Hẹn gặp bạn ở tập sau với màn cho Muse tự xin GPU miễn phí trên Google Colab. Mình là Richard. Lập trình là cuộc sống.

---

## PART 2 — SHOT LIST / SCREEN RECORDING GUIDE

**Tổng thời lượng mục tiêu: 15:00 (900s · ~1.623 từ thoại ≈ 108 wpm).**

**Cài đặt chuẩn màn hình (bắt buộc đồng nhất kênh):**
- **Chrome profile riêng cho quay video** (dark mode, ẩn bookmark bar, đóng toàn bộ tab nhạy cảm/ngân hàng/email cá nhân; trên Facebook đóng sẵn cửa sổ chat Messenger góc dưới).
- **IDE (VS Code cho cảnh áp dụng fix Demo 4):** Theme **One Dark Pro**, font **JetBrains Mono ≥ 18px**, ẩn minimap & sidebar.
- **Browser zoom:** 115–125% để Side Panel của Muse Extension và chữ trên YouTube Studio / Facebook / Excel đọc rõ trên điện thoại.
- **Bảo mật bắt buộc:** Blur email tài khoản Google/Microsoft/Meta, cookies, token, tin nhắn riêng và bất kỳ số liệu doanh thu cá nhân nào.

| # | Thời lượng | Loại | Narration tương ứng | Footage / Thao tác cụ thể | Ghi chú pacing |
|---|---:|---|---|---|---|
| 1 | 28s | **[BROWSER]** | "Bốn video mới đăng đang flop… Mới sửa một nửa đã muốn bỏ máy." | Mở liền 4 tab YouTube Studio của 4 video cần sửa, chuyển qua lại thao tác copy-paste tay mệt mỏi. | Cold open dẫn bằng pain (4 video flop) — khán giả mới không cần biết EP05; callback "Board chỉ mặt" sang câu 2. |
| 2 | 34s | **[BROWSER]** | "Tối nào người làm kênh hay dân dev… không thấy cấu trúc trang thật." | Quick cuts 4 tab trên Chrome: YouTube Studio → Facebook tìm kênh bị ngập nhóm rác → Excel Online báo `#DIV/0!` → web app `localhost` đứng im → cắt sang cảnh chụp ảnh màn hình dán vào ChatGPT. | Beat 2 — leo thang nỗi đau đa nhiệm 4 tab thực tế. |
| 3 | 36s | **[BROWSER + DIAGRAM]** | "Vấn đề không phải AI kém… Không login lại." | Mở Chrome Web Store trang `Muse from Meta` → sơ đồ Excalidraw nền tối minh họa: Side Panel ngồi cạnh Active Tab dùng chung phiên đăng nhập thật (không lộ password, không dính checkpoint máy ảo). | Beat 3 — bước ngoặt rõ ràng, giới thiệu Side Panel & Active/Current Tab. |
| 4 | 42s | **[BROWSER]** | "Mình sẽ cài bản chính chủ… đường link dưới mô tả." | Quay thật thao tác tìm `Muse from Meta` trên Chrome Web Store: zoom cận cảnh dòng publisher **Meta Platforms, Inc.** và đoạn ID `jnakhhjmpmoohbjgfccbccfoifnmbdjd` trên URL → bấm Thêm vào Chrome. | Cảnh báo chống extension giả — giữ rõ 3–4s ở phần publisher. |
| 5 | 40s | **[BROWSER + DIAGRAM]** | "Cài xong, bấm biểu tượng mảnh ghép… giành lại quyền tức thì." | Bấm icon mảnh ghép → ghim Muse → mở Side Panel → hiện 3 quy tắc an toàn trên nền tối: (1) Profile Chrome riêng, (2) Chỉ thấy đúng tab cấp quyền, (3) Phím **Esc** = Phanh khẩn cấp. | Khóa kỷ luật an toàn trước khi vào chuỗi 4 demo. |
| 6 | 32s | **[BROWSER]** | "Giờ vào Demo một… DỪNG LẠI trước nút Lưu để mình duyệt." | Mở tab YouTube Studio Chi tiết video flop → bật Side Panel Muse → chọn gắn **Current Tab** → dán **PROMPT 1** và bấm Enter. | Zoom rõ thao tác gắn Current Tab trước khi gửi prompt. |
| 7 | 58s | **[BROWSER + DIAGRAM]** | *Narrate over fast-forward:* "Trong lúc Muse quét trang… tool tọa độ chuột ngày xưa." | **Tua nhanh 4–6x** cảnh Muse quét trang YouTube Studio; overlay sơ đồ Excalidraw giải thích **DOM = bản vẽ căn nhà** (chỉ rõ ô Title, ô Description, nút Save). | **Narrate Over Fast-Forward** — giải thích DOM song song lúc AI đọc trang. |
| 8 | 75s | **[BROWSER]** | "Muse trả Plan xong… Xong một video chưa tới một phút." | Dừng tua. Rà Plan của Muse → gõ `"Duyệt, thực hiện bước 2"` → quay **real-time hoặc tua 2x** cảnh Muse tự điền Title, Description, Tags → **giữ 4s ở cảnh Muse DỪNG trước nút Lưu** (overlay chữ "CHỜ NGƯỜI DUYỆT") → tay host tự bấm Lưu. | Điểm nhấn kiểm soát của Demo 1 — AI điền, người bấm Lưu. |
| 9 | 35s | **[BROWSER]** | "Sang Demo hai: tương tác quản lý kênh ngay trên active tab Facebook… chờ mình duyệt mới bấm follow." | Chuyển sang active tab Facebook (đang ở tư cách quản trị kênh/Page) → đổi gắn **Current Tab** sang Facebook → dán **PROMPT 2** và bấm Enter. | Mở màn Demo mới cực gần gũi với người xây kênh / quản trị Page. |
| 10 | 60s | **[BROWSER + DIAGRAM]** | *Narrate over fast-forward:* "Trong lúc Muse tự gõ tìm kiếm… vẫn do bạn quyết." | **Tua nhanh 4–6x** cảnh Muse tự click ô Search Facebook, gõ từ khóa ngành lập trình/AI, bấm sang tab **Trang (Pages)**, tự cuộn đọc bài viết các trang để lọc rác; overlay so sánh nhỏ: *Tool ngầm/Trình duyệt lạ = Dễ checkpoint* vs *Active Tab Chrome thật = Tự nhiên & An toàn*. | **Narrate Over Fast-Forward** — viewer thấy tận mắt chuột Muse tự tìm kiếm & cuộn Facebook. |
| 11 | 75s | **[BROWSER]** | "Muse đã lọc xong năm kênh… Đỡ đứt nửa tiếng lướt lọc tay mỗi tuần." | Dừng tua. Zoom vào bảng 5 kênh đề xuất của Muse trên Side Panel → host gõ `"Duyệt follow kênh số 1, 2 và 4"` → quay cảnh Muse tự mở & bấm nút **Theo dõi (Follow)** đúng 3 trang đó rồi dừng hẳn → host mở mục **Đang theo dõi** trên Facebook kiểm chứng đủ 3 kênh chất lượng. | Hoàn chỉnh 6 bước trên Facebook: Tìm & Lọc → Review → Duyệt → Follow → Kiểm chứng. |
| 12 | 38s | **[BROWSER]** | "Sang Demo ba… Không xóa dữ liệu gốc." | Chuyển sang tab Excel Online / Google Sheets mẫu: zoom cận các ô báo đỏ `#DIV/0!` và cột ngày lộn xộn → gắn Current Tab → dán **PROMPT 3**. | Giới thiệu rõ 2 lỗi thực tế trên sheet trước khi chạy. |
| 13 | 75s | **[BROWSER + DIAGRAM]** | *Narrate over fast-forward + Kiểm chứng:* "Trong lúc Muse sửa bảng tính… khớp chuẩn số mình nhẩm." | **Tua nhanh 4–6x** lúc Muse đọc & sửa công thức sau khi host gõ `"Duyệt"` (overlay so sánh: xuất/nhập file mất format vs sửa thẳng trên file sống) → Dừng tua, click từng ô `F4`, `F7` zoom thanh công thức `IFERROR` và hàng Tổng kết để kiểm chứng. | Kiểm chứng trực tiếp bằng thanh công thức thật. |
| 14 | 38s | **[BROWSER]** | "Và giờ là Demo bốn… giao thẳng active tab này cho Muse soi." | Chuyển sang tab `localhost` web app demo: bấm nút "Lọc dữ liệu" cho thấy giao diện đứng im → mở DevTools tab Console hiện dòng lỗi đỏ → gắn Current Tab → dán **PROMPT 4**. | Đảm bảo font DevTools Console ≥ 16px dễ đọc trên mobile. |
| 15 | 98s | **[BROWSER + IDE]** | *Narrate over fast-forward + Demo fix:* "Trong lúc Muse bấm thử nút lỗi… Console sạch bóng lỗi đỏ." | **Tua nhanh 4x** cảnh Muse tự bấm nút Lọc và đọc lỗi → Dừng tua đọc phần chẩn đoán của Muse → chuyển sang **VS Code (One Dark Pro, 18px)** thêm đúng 3 dòng kiểm tra an toàn, lưu file → quay lại Chrome reload, bấm Lọc → dữ liệu hiện mượt, Console sạch lỗi đỏ! | Climax cho dev — nối mạch từ trình duyệt về thẳng VS Code. |
| 16 | 48s | **[DIAGRAM + B-ROLL]** | "Nhìn lại bốn màn thực chiến vừa rồi… người chọn hướng rẽ vẫn là bạn." | Split-screen / tổng kết nhanh 4 active tab vừa chinh phục (YouTube Studio · Facebook Quản lý kênh · Excel · Localhost Debug) → nhắc lại 3 chốt an toàn vàng. | Beat 5 + Beat 6 sâu lắng, thẳng thắn. |
| 17 | 40s | **[B-ROLL]** | *Minh họa trực quan phanh khẩn cấp:* Cảnh cận tay nhấn phím **Esc** trên bàn phím cơ ngắt ngay thao tác chuột của Muse giữa chừng (chèn làm nhịp thở thị giác ở đoạn nhắc phím Esc). | Cận cảnh ngón tay gõ phím `Esc` có đèn nền + Side Panel Muse lập tức chuyển sang trạng thái dừng thao tác. | Chứng minh nút phanh khẩn cấp hoạt động tức thì ngoài đời thật. |
| 18 | 48s | **[B-ROLL + OUTRO]** | "Link cài bản chính chủ… Mình là Richard. Lập trình là cuộc sống." | Hiện card link Chrome Web Store chính chủ + nhánh Git chứa trọn bộ 4 prompt ở mô tả → gợi ý bình luận → nhá hàng EP07 (Muse + Google Colab GPU T4 free) → Sign-off chuẩn kênh. | Ngắn gọn, dứt khoát, không kêu gọi subscribe/like/bell. |

**Tổng thời lượng: 900s (đúng 15:00).**

### Thứ tự quay đề xuất (batch recording)
1. **Chuẩn bị trước khi bấm Record (15–20 phút):**
   - Tạo 1 Chrome profile sạch ở chế độ Dark Mode: đăng nhập sẵn YouTube Studio, Facebook (chuyển sẵn sang tư cách Fanpage/kênh và tắt popup chat Messenger), Excel Online/Google Sheets mẫu, và tài khoản Muse; đăng xuất sạch ngân hàng/email cá nhân.
   - Chuẩn bị sẵn file bảng tính mẫu 10–15 dòng có 2–3 ô `#DIV/0!` và cột ngày không đồng nhất (nhân bản sẵn 1 tab backup).
   - Chạy sẵn web app demo trên `localhost` có 1 lỗi nút Lọc dữ liệu báo đỏ trong DevTools Console.
2. **Quay liền mạch trên Chrome + VS Code:** Cảnh 1–2 (nỗi đau 4 tab) → Cảnh 4–5 (cài bản chính chủ + quay luôn cú bấm `Esc` cho Cảnh 17) → Cảnh 6–8 (Demo 1 YouTube Studio) → Cảnh 9–11 (Demo 2 Active Tab Facebook tìm & follow kênh chất lượng) → Cảnh 12–13 (Demo 3 Excel/Sheets) → Cảnh 14–15 (Demo 4 Debug `localhost` + sửa code trên VS Code).
3. **Vẽ 2 sơ đồ Excalidraw nền tối `#0D1117`:** Sơ đồ Side Panel + Active Tab / DOM & So sánh chống Checkpoint Facebook (dùng cho Cảnh 3, 7, 10) và Sơ đồ 3 chốt an toàn (Cảnh 5 & 16).
4. **Quay B-roll bàn phím cơ ban đêm (cận cảnh gõ phím `Esc`)** ghép cho Cảnh 16–18.

---

## PART 3 — THUMBNAIL IMAGE PROMPTS

**Prompt 1 — "Remote Active Tab 4 Tác Vụ" (khuyên dùng):**

A cinematic photograph of a dark developer desk at night with an angled ultrawide monitor on the right side showing a Chrome browser window with a glowing neon green AI side panel actively controlling four translucent holographic cards floating slightly out of the screen representing YouTube Studio settings, a Facebook channel discovery feed, a spreadsheet with green checkmarks, and a dark code debugger console, dark moody lighting, monitor glow illuminating a backlit mechanical keyboard and coffee cup, code and syntax highlighting in green and cyan on a dark background, shallow depth of field, bokeh city lights through a rainy window, 8k, photorealistic, like a high-end tech commercial or developer documentary. Not a screenshot, not a tutorial, not cartoon.

**Prompt 2 — "AI Tự Điều Khiển Chrome & Lọc Kênh Không Cần Mật Khẩu":**

A cinematic photograph of a developer's hands resting near a glowing mechanical keyboard with one finger hovering above a highlighted glowing cyan Esc key, while on the right side a sharp dark-mode monitor displays a Chrome browser side panel with glowing neon green control lines reaching directly into an active social channel management tab, a live spreadsheet, and a dark IDE debugger tab, dark moody lighting, monitor glow illuminating the scene in green and cyan on dark background, shallow depth of field, bokeh city lights through window, 8k, photorealistic, like a high-end tech commercial or developer documentary. Not a screenshot, not a tutorial, not cartoon.

**Prompt 3 — "Soi Bug & Quản Lý Kênh Trực Tiếp Trên Trình Duyệt":**

A cinematic close-up photograph of a sleek dark monitor on the right side displaying a split browser debugger console and active channel dashboard turning red error traces into glowing neon green checkmarks via a glowing Chrome AI extension side panel, reflection of glowing neon green code on eyeglasses sitting on a dark desk beside a mechanical keyboard, dark moody lighting, film grain, shallow depth of field, bokeh city lights through window, 8k, photorealistic, like a high-end tech commercial or developer documentary. Not a screenshot, not a tutorial, not cartoon.

---

## PART 4 — TITLES (10), SEO DESCRIPTION & TAGS

### 10 Titles

1. Muse Chrome Extension: Cho AI điều khiển thẳng tab Chrome quản lý Kênh, sửa Excel & Debug code | Lập trình là cuộc sống
2. Đừng copy-paste qua ChatGPT nữa! Dùng Muse Extension điều khiển thẳng Active Tab trên Chrome | Lập trình là cuộc sống
3. Hướng dẫn Muse from Meta trên Chrome: Tự quản lý kênh YouTube, Facebook, sửa Excel & soi bug | Lập trình là cuộc sống
4. 1 Extension biến Chrome thành trợ lý thật: Tự lọc kênh Facebook, tối ưu YouTube, Excel & Debug | Lập trình là cuộc sống
5. Cách tôi thả AI cầm chuột trên Facebook & YouTube — nhưng vẫn giữ phanh khẩn cấp Esc | Lập trình là cuộc sống
6. Muse Chrome Extension từ A–Z: Cài bản chính chủ, điều khiển Active Tab và 3 chốt an toàn | Lập trình là cuộc sống
7. AI ngồi chung tab Chrome với bạn: 4 demo thật trên YouTube, Facebook, Excel và Localhost | Lập trình là cuộc sống
8. Tự quản lý kênh trên Facebook & YouTube bằng Muse Extension mà không lo dính Checkpoint | Lập trình là cuộc sống
9. Remote Active Tab bằng Muse AI: 4 việc giúp dev & người làm kênh tiết kiệm hàng giờ mỗi tuần | Lập trình là cuộc sống
10. Coi chừng Extension giả! Hướng dẫn cài & dùng Muse Chrome Extension thực chiến 4 tác vụ thật | Lập trình là cuộc sống

**Khuyên dùng:** Title #1 (bao trọn bộ từ khóa tìm kiếm cao: Muse Chrome Extension + quản lý Kênh + Excel + Debug code) hoặc Title #2 (đánh thẳng vào nỗi đau copy-paste qua lại mỗi ngày).

### SEO Description (copy-paste)

```text
Mệt mỏi vì cứ phải mở chục tab sửa tay trên YouTube Studio, lướt Facebook mỏi mắt tìm kênh chất lượng để học hỏi, tải đi tải lại file Excel hay copy từng dòng lỗi code ném qua chatbot? Video này hướng dẫn cài đúng bản chính chủ Muse Chrome Extension ("Muse from Meta") và bật chế độ điều khiển trực tiếp Active Tab (Current Tab) ngay trên phiên Chrome bạn đang đăng nhập — không cần đưa mật khẩu, không cần login lại trên máy ảo dễ dính checkpoint.

✅ 4 Demo chạy thật trong video (theo quy trình 6 bước: Plan → Review → Approve → Kiểm chứng):
• Cách kiểm tra đúng extension chính chủ của Meta (tránh extension giả đánh cắp phiên đăng nhập)
• 3 quy tắc an toàn sống còn: Profile Chrome riêng · Luôn dừng trước nút Lưu/Theo dõi/Đăng · Phím Esc giành quyền ngay lập tức
• Demo 1 — YouTube Studio: Muse tự đọc metadata video đang flop, tối ưu Title/Description/Tags và DỪNG trước nút Lưu
• Demo 2 — Quản lý kênh trên Active Tab Facebook: Muse tự điều khiển ô tìm kiếm, lướt đọc bài để lọc ra 5 kênh chất lượng cùng ngách, chờ duyệt rồi mới bấm Theo dõi (Follow)
• Demo 3 — Excel Online / Google Sheets: Quét lỗi #DIV/0!, bọc IFERROR, chuẩn hóa ngày tháng trực tiếp trên file sống
• Demo 4 — Debug Web App (localhost): Tự bấm tái hiện lỗi, đọc Console/DOM, chỉ rõ nguyên nhân gốc để fix ngay trong VS Code

⏱️ Nội dung video:
00:00 Mở đầu — Nỗi đau mở chục tab sửa video, quản lý kênh, Excel & soi bug
01:02 Bước ngoặt — Muse Chrome Extension & cơ chế điều khiển Active Tab
01:38 Cài đúng bản chính chủ "Muse from Meta" & 3 quy tắc an toàn (phím Esc)
03:00 Demo 1 — Remote Current Tab tối ưu video trên YouTube Studio
05:45 Demo 2 — Điều khiển Active Tab Facebook quản lý kênh & lọc kênh tốt để Follow
08:35 Demo 3 — Remote Current Tab sửa lỗi công thức Excel / Google Sheets
10:28 Demo 4 — Remote Current Tab Debug code web app trên localhost + VS Code
12:44 Test thật phanh khẩn cấp phím Esc & Kỷ luật giữ quyền kiểm soát
14:12 Link cài đặt, trọn bộ 4 Prompt & Hẹn tập sau (Google Colab GPU T4 free)

🔗 Link chính thức & Tài liệu:
• Muse from Meta (Chrome Web Store chính chủ — ID: jnakhhjmpmoohbjgfccbccfoifnmbdjd): https://chromewebstore.google.com/detail/muse-from-meta/jnakhhjmpmoohbjgfccbccfoifnmbdjd
• Xem lại bản Short giới thiệu Muse vào Chrome (57s): https://www.youtube.com/shorts/S-UgD5OxSgE
• Trọn bộ 4 Prompt thực chiến trong video (GitHub): [Đính kèm link repo/nhánh Git trước khi đăng]

📺 Xem trọn Series Muse AI (AI làm, người giữ quyền quyết định):
▸ EP05 — Tạo Board theo dõi kênh YouTube trên Muse: [link khi đăng]
▸ Trọn playlist Học Muse AI Từ A–Z: https://www.youtube.com/playlist?list=PL1S8nE2JiPOP37phVwiQgaF8TCrd4-xRy

Bạn định thả Muse điều khiển active tab nào đầu tiên: YouTube, Facebook, Excel hay localhost? Comment chia sẻ nhé!

#MuseAI #MuseExtension #ChromeExtension #AIAgent #QuanLyKenh #DebugCode #ExcelAI #LapTrinhLaCuocSong
```

### YouTube Tags (copy-paste)

```text
muse chrome extension, muse from meta, hướng dẫn sử dụng muse extension, muse ai chrome, điều khiển active tab bằng ai, remote current tab muse, ai quản lý kênh facebook, ai tìm kênh facebook chất lượng, ai sửa youtube studio, ai điều khiển trình duyệt, ai sửa excel tự động, ai debug code trên chrome, ai agent browser, extension ai cho chrome, muse ai tiếng việt, hướng dẫn muse ai, học lập trình với ai, tự động hóa công việc bằng ai, lập trình là cuộc sống
```

---

## PART 5 — THUMBNAIL PACKAGE (3 OPTIONS)

### Option 1 — "AI Điều Khiển Active Tab Chrome" (khuyên dùng)

**5a. Dedicated Image Prompt (16:9, x4 resolution):**
> A cinematic photograph, sleek dark coding desk setup positioned on the right side with an angled glowing monitor showing a Chrome browser controlled by a luminous neon green AI side panel extending glowing neon light connections to four floating holographic cards of a YouTube video panel, a glowing cyan Facebook channel follow card, a glowing green Excel spreadsheet grid, and a dark code debugger console, dramatic neon lighting in green and cyan, floating syntax highlights reflecting on a dark glass desk and backlit mechanical keyboard, dark moody background with night rain and city bokeh, high contrast, dramatic rim lighting, deep shadows, vivid saturated neon colors, subject positioned on the right side of the frame leaving empty dark space on the left for text, 8k, 16:9. Photorealistic, not cartoon or illustration.

**5b. Text Spec (left-aligned, stacked, ALL CAPS):**
- Line 1 (WHITE `#FFFFFF`): `MUSE CHROME`
- Line 2 (NEON GREEN `#00FF41`): `TỰ CẦM TAB`
- Line 3 (WHITE `#FFFFFF`): `KÊNH · EXCEL · CODE`
- Optional dark badge (`#1a1a2e`, viền neon `#00FF41`): `4 DEMO THẬT · KHÔNG LỘ MẬT KHẨU`

---

### Option 2 — "Hết Cảnh Copy-Paste & Lọc Tay" (A/B test nỗi đau đa nhiệm)

**5a. Dedicated Image Prompt (16:9, x4 resolution):**
> A cinematic photograph, hooded developer silhouette positioned on the right side sitting back calmly at a dark workstation while a glowing neon green cursor trail moves autonomously across a dark Chrome browser monitor filtering social media channels, fixing red spreadsheet errors, and turning red console bugs into bright green passing states, dramatic neon lighting in green and cyan with subtle warm amber rim light, dark moody background with rainy city bokeh, high contrast, dramatic rim lighting, deep shadows, vivid saturated neon colors, subject positioned on the right side of the frame leaving empty dark space on the left for text, 8k, 16:9. Photorealistic, not cartoon or illustration.

**5b. Text Spec (left-aligned, stacked, ALL CAPS):**
- Line 1 (WHITE `#FFFFFF`): `AI NGỒI CHUNG`
- Line 2 (NEON GREEN `#00FF41`): `ACTIVE TAB`
- Line 3 (WHITE `#FFFFFF`): `VỚI BẠN!`
- Optional dark badge (`#1a1a2e`, viền neon `#00FF41`): `YOUTUBE · FACEBOOK · EXCEL · CODE`

---

### Option 3 — "Phanh Khẩn Cấp Esc" (A/B test góc an toàn khi cho AI chạm Facebook/YouTube)

**5a. Dedicated Image Prompt (16:9, x4 resolution):**
> A cinematic photograph, dramatic close-up of a developer's hand on the lower right hovering over a brightly glowing neon green Esc key on a dark mechanical keyboard in front of an angled dark-mode Chrome monitor running an active AI agent side panel managing channels, spreadsheets, and code, dramatic neon lighting in green and purple, glowing code text reflecting on the keycaps and desk surface, dark moody background with dark fog and city bokeh, high contrast, dramatic rim lighting, deep shadows, vivid saturated neon colors, subject positioned on the right side of the frame leaving empty dark space on the left for text, 8k, 16:9. Photorealistic, not cartoon or illustration.

**5b. Text Spec (left-aligned, stacked, ALL CAPS):**
- Line 1 (WHITE `#FFFFFF`): `CHO AI CẦM`
- Line 2 (NEON GREEN `#00FF41`): `CHUỘT CHROME`
- Line 3 (WHITE `#FFFFFF`): `CÓ AN TOÀN?`
- Optional dark badge (`#1a1a2e`, viền neon `#00FF41`): `PHANH ESC · MUSE EXTENSION`

---

### 5c. Typography Specs (Canva / Photoshop)
- **Canvas:** `1280×720`.
- **Font:** **Anton** (Google Fonts, miễn phí, đầy đủ dấu tiếng Việt) cho tiêu đề chính; **JetBrains Mono Bold** cho badge phụ.
- **Kích thước & bố cục:** Mỗi dòng cao `15–20%` chiều cao khung hình (`~105–135px` trên `1280×720`), line spacing `0.85–1.05` (đủ khoảng thở cho dấu tiếng Việt không chạm nhau). Khối chữ nằm gọn `1/3` khung hình bên trái.
- **Màu sắc:** Chỉ dùng **NEON GREEN `#00FF41`** cho cụm từ nhấn và **WHITE `#FFFFFF`** cho chữ thường; badge nền tối `#1a1a2e` viền neon `#00FF41`.
- **Hiệu ứng Neon Glow & Stroke:** Nhân đôi layer chữ, blur `8–12px` đặt phía sau cùng màu neon ở opacity `60–70%`; thêm viền đen `6–10px` quanh từng chữ để nổi rõ ở kích thước nhỏ `320×180`.
- **Bố cục an toàn:** Không đặt chữ đè lên bàn tay, phím `Esc`, hay khu vực chính của màn hình; phủ lớp scanline/noise mờ nhẹ đồng nhất kênh.
- **Khuyến nghị:** Tạo ảnh nền sạch không chữ từ AI rồi tự ghép chữ trên **Canva** để giữ typography đồng nhất toàn kênh và đảm bảo 100% chính xác dấu tiếng Việt.
