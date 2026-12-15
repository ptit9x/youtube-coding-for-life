# EP01 — Dựng Chatbot Hỏi Đáp Tài Liệu Bằng Firecrawl — Hands-on Từ A Đến Z

> **Trạng thái:** ✅ Đã đăng YouTube — 2026-12-01
> **YouTube:** https://www.youtube.com/watch?v=7dT6Bc3xZ_E
> **Playlist:** [Repo GitHub Đáng Thử](https://www.youtube.com/playlist?list=PLJ3ONlSO8e_o)
> **Short liên quan:** https://www.youtube.com/shorts/X_VzNIpN_OU
> **Code GitHub:** https://github.com/ptit9x/firecrawl-doc-qa-chatbot
> **Thời lượng:** 4:47 (287s)
> **Thumbnail:** [thumbnail.jpg](file:///Users/richard/freelancer_videos/youtube-coding-for-life/series-repo-github-dang-thu/ep01-firecrawl-doc-qa-chatbot/assets/thumbnail.jpg) (clean base: [thumbnail-base.jpg](file:///Users/richard/freelancer_videos/youtube-coding-for-life/series-repo-github-dang-thu/ep01-firecrawl-doc-qa-chatbot/assets/thumbnail-base.jpg))

---

## PART 1 — SCRIPT

Ở Short trước, mình đã giới thiệu Firecrawl — công cụ biến website thành dữ liệu cho AI. Hôm nay không nói suông nữa: mình dựng thật một chatbot hỏi đáp tài liệu, chạy bằng Firecrawl bản thật, trên tài liệu thật, và chấm điểm từng câu trả lời ngay trong video này.

Bài toán thế này: bạn có một website tài liệu vài chục trang, và muốn chatbot trả lời câu hỏi chỉ dựa trên tài liệu đó, kèm link nguồn. Khó nhất không phải phần AI, mà là phần dữ liệu: HTML thô đầy menu, quảng cáo và mã rác. Firecrawl lo đúng khâu đó: nó crawl website và trả về Markdown sạch. Việc còn lại của mình chỉ là bốn bước: crawl, cắt đoạn và lập chỉ mục, truy hồi đoạn liên quan, rồi trả lời kèm nguồn.

Chương một: lấy API key miễn phí — quay màn hình thật, không dựng hình. Đoạn này là màn hình thật của mình, không phải hình dựng. Đăng ký tài khoản miễn phí trên firecrawl.dev xong, bạn đi qua vài bước khảo sát ngắn — mình tua nhanh đoạn này. Đến bước bốn, Firecrawl hiện sẵn API key của bạn: bấm copy, dán vào biến môi trường là code gọi được ngay. Key trên màn hình luôn bị che, chỉ hiện vài ký tự đầu và cuối. Vào dashboard là thấy ngay hạn mức: một nghìn không trăm hai mươi lăm credits lúc mới tạo tài khoản.

Chương hai: scrape một trang trước, xem Markdown sạch tới mức nào. Đây là code thật trong demo của mình. Lớp SdkBackend dùng SDK chính chủ của Firecrawl: chỉ cần truyền đường link, chọn định dạng Markdown, và bật chế độ chỉ lấy nội dung chính. Kết quả trả về được đóng gói thành một document gồm đúng ba thứ: đường link, tiêu đề, và Markdown. Toàn bộ phần còn lại của pipeline chỉ làm việc với cái document này, nên thay backend lúc nào cũng được mà không phải sửa code hỏi đáp.

Trang mình scrape thử là trang tổng quan Temporal trên MDN — chính là chủ đề của Long tuần trước. Kết quả: sáu mươi lăm nghìn không trăm năm mươi bảy ký tự Markdown sạch, tiêu đề đúng nguyên văn của trang. Để so sánh: crawler thay thế tự viết mà mình dùng ở bản dựng đầu tiên chỉ moi được khoảng mười sáu nghìn ký tự từ cùng trang này. Firecrawl lấy được nội dung đầy đủ hơn hẳn, gồm cả các mục sâu và ví dụ mà bản tự viết bỏ sót.

Chương ba: crawl cả mục tài liệu, rồi cắt đoạn và lập chỉ mục. Crawl thì chỉ là một lệnh trên terminal: đưa link trang đầu, giới hạn hai mươi trang, sâu hai cấp. Bên dưới, backend gọi hàm crawl của Firecrawl với đúng các tham số đó. Hai mươi trang Temporal được tải về, tổng cộng sáu trăm lẻ bốn nghìn chín trăm năm mươi mốt ký tự. Sau đó chương trình cắt Markdown thành các đoạn khoảng một nghìn hai trăm ký tự theo tiêu đề, và lập chỉ mục tìm kiếm bằng thuật toán BM25 — không cần mô hình embedding, chạy nhẹ trên CPU thường.

Con số chốt của chương này: bảy trăm bốn mươi bốn đoạn dữ liệu, sẵn sàng để truy hồi. Cùng hai mươi trang đó, crawler thay thế tự viết trước đây chỉ cho ra một trăm tám mươi mốt đoạn. Lý do rất đơn giản: Markdown của Firecrawl dài gấp khoảng ba phẩy ba lần mỗi trang, vì nó giữ lại đầy đủ nội dung, nên số đoạn cắt ra cũng nhiều gấp khoảng bốn lần. Dữ liệu đầu vào đầy đủ hơn nghĩa là chatbot có nhiều cơ hội tìm đúng đoạn chứa câu trả lời hơn.

Chương bốn: hỏi thật ba câu, chấm điểm thật từng câu. Phần hỏi đáp chạy như sau: câu hỏi được đem đi tìm trong chỉ mục, lấy ra năm đoạn khớp nhất. Vì demo này chưa cắm mô hình ngôn ngữ, câu trả lời được ghép từ chính những câu văn hay nhất trong các đoạn đó — gọi là trả lời trích xuất — và luôn đính kèm link nguồn ở cuối. Cách này không văn hoa, nhưng được một cái rất đáng quý: mọi câu trong đáp án đều tra lại được về đúng trang tài liệu gốc, không có chuyện AI bịa.

Và đây là kết quả chấm điểm ba câu hỏi mình đã chạy thật. Câu một: Temporal có dùng với toán tử new được không — trả lời đúng ngay câu đầu tiên: không dùng được, cũng không gọi như hàm được. Câu hai: PlainDate khác ZonedDateTime ở đâu — đúng phần lớn, và còn nhỉnh hơn bản crawler cũ, vì đáp án nêu được nhóm Plain là nhóm không gắn múi giờ. Câu ba: tạo Instant từ epoch milliseconds — đúng, dẫn ra đúng ví dụ fromEpochMilliseconds với số không cho ra mốc một nghìn chín trăm bảy mươi. Ba câu, hai câu đúng hẳn, một câu đúng phần lớn — với một hệ thống không hề có mô hình ngôn ngữ.

Chương năm: giới hạn thật và chi phí thật — phần mình không giấu. Nói thẳng về giới hạn: vì chưa có mô hình ngôn ngữ, đáp án là câu văn trích ra rồi ghép lại — đúng sự thật nhưng đôi khi lặp ý và lạc một hai câu ở phần đuôi, đọc không mượt như văn người viết. Muốn đáp án thành đoạn văn hoàn chỉnh thì cắm thêm một API key của mô hình ngôn ngữ, code đã chừa sẵn đường đó.

Còn chi phí thì rất nhẹ: riêng buổi hands-on này — một lần scrape thử cộng hai mươi trang crawl — tốn hai mươi mốt credits. Để quay đoạn terminal cho video này, mình chạy lại y hệt một lượt nữa, nên tổng cả dự án dùng hết bốn mươi hai credits. Đây là dashboard thật của mình: gói free cho một nghìn credits mỗi tháng, và hiện còn chín trăm tám mươi ba credits. Từng đó đủ để bạn crawl lại tài liệu vài chục lần nữa trước khi phải nghĩ đến chuyện trả tiền.

Tóm lại: Firecrawl lo phần dữ liệu, phần hỏi đáp chỉ còn là cắt đoạn, lập chỉ mục và truy hồi — một buổi là chạy được đầu cuối. Bạn muốn mình cắm thêm mô hình ngôn ngữ để đáp án mượt như văn viết, hay crawl thử một bộ tài liệu khác ở video tới? Comment cho mình biết. Xem lại Short Firecrawl và playlist Xóa Code Thừa trên kênh nhé. Đăng ký kênh Lập trình là cuộc sống để không lỡ video sau. Hẹn gặp lại.

---

## PART 2 — CHAPTERS & METADATA YOUTUBE

### Chapters

| Thời gian | Chương |
|---|---|
| 00:00 | Mở đầu — từ Short tới hands-on |
| 00:36 | Chương 1: Lấy API key miễn phí (màn hình thật) |
| 01:04 | Chương 2: Scrape 1 trang bằng Firecrawl thật |
| 01:52 | Chương 3: Crawl 20 trang + lập chỉ mục BM25 |
| 02:42 | Chương 4: Hỏi đáp 3 câu — chấm điểm tại chỗ |
| 03:38 | Chương 5: Giới hạn thật + chi phí thật |

### Mô tả đã đăng YouTube

```text
Ở Short trước mình đã giới thiệu Firecrawl — repo GitHub đáng thử biến website thành dữ liệu cho AI. Video này làm thật từ đầu đến cuối: đăng ký lấy API key miễn phí (quay màn hình thật), scrape 1 trang MDN Temporal ra 65.057 ký tự Markdown, crawl cả mục 20 trang được 744 đoạn dữ liệu, lập chỉ mục BM25 rồi hỏi đáp 3 câu và chấm điểm tại chỗ. Riêng buổi hands-on tốn 21 credits của gói free; tính cả lượt chạy lại để quay video thì tổng cả dự án là 42 credits, dashboard hiện còn 983 credits (có quay/chụp trực tiếp trong video).

Video thuộc series "Repo GitHub Đáng Thử" — mỗi video một repo đáng giá, dựng demo chạy thật chứ không đọc README.

Chapters:
00:00 Mở đầu — từ Short tới hands-on
00:36 Chương 1: Lấy API key miễn phí (màn hình thật)
01:04 Chương 2: Scrape 1 trang bằng Firecrawl thật
01:52 Chương 3: Crawl 20 trang + lập chỉ mục BM25
02:42 Chương 4: Hỏi đáp 3 câu — chấm điểm tại chỗ
03:38 Chương 5: Giới hạn thật + chi phí thật

Giới hạn nói thẳng trong video: đáp án hiện là ghép câu trích xuất (chưa cắm mô hình ngôn ngữ) nên đúng sự thật nhưng chưa mượt như văn viết. Bạn muốn video tới cắm thêm LLM hay crawl một bộ tài liệu khác? Comment cho mình biết nhé.

CODE CỦA VIDEO (repo GitHub, README hướng dẫn đầy đủ từng bước):
https://github.com/ptit9x/firecrawl-doc-qa-chatbot
```

---

## PART 3 — REFRESH CTR: THUMBNAIL, TITLE, DESCRIPTION & TAGS (v2 — 2026-12-14)

- **Thumbnail v2 (đã render 1280×720):** [thumbnail-v2.jpg](file:///Users/richard/freelancer_videos/youtube-coding-for-life/series-repo-github-dang-thu/ep01-firecrawl-doc-qa-chatbot/assets/thumbnail-v2.jpg)
- **Ảnh nền sạch (không chữ):** [thumbnail-v2-base.jpg](file:///Users/richard/freelancer_videos/youtube-coding-for-life/series-repo-github-dang-thu/ep01-firecrawl-doc-qa-chatbot/assets/thumbnail-v2-base.jpg)

### Titles (chọn #1 làm chính, #2–#3 để A/B test YouTube Studio)

1. **(Khuyên dùng — 65 ký tự):** `Biến MỌI Website thành Chatbot AI trong 5 phút với Firecrawl (0đ)`
2. **(A/B Test — 67 ký tự):** `Repo 212K sao GitHub: Dùng Firecrawl dựng Chatbot hỏi đáp tài liệu thật`
3. **(A/B Test — 66 ký tự):** `Firecrawl thật sự mạnh tới đâu? Crawl 20 trang làm Chatbot — tốn 0 đồng`
4. `Cách làm Chatbot đọc tài liệu website không bịa nguồn với Firecrawl`
5. `Thử thật Firecrawl (212K ⭐): Scrape, Crawl & dựng Chatbot tài liệu 0đ`

### SEO Description (copy-paste thẳng vào YouTube Studio)

```text
Muốn làm Chatbot AI đọc đúng tài liệu website của bạn mà KHÔNG bịa nguồn và KHÔNG tốn tiền API? Video này làm thật từ A-Z với Firecrawl (repo GitHub 212K+ sao): lấy API key gói free, crawl 20 trang docs thành 744 đoạn Markdown sạch, dựng bộ hỏi đáp BM25 chạy CPU thường và chấm điểm thật từng câu trả lời.

✅ Kết quả đo thật trong video (không nói suông):
• Scrape 1 trang MDN: Firecrawl lấy được 65.057 ký tự Markdown sạch (gấp 4 lần crawler tự viết ~16.000 ký tự)
• Crawl 20 trang sâu 2 cấp: 604.951 ký tự → cắt thành 744 đoạn lập chỉ mục BM25
• Hỏi đáp thật 3 câu kỹ thuật: 2 câu đúng hẳn, 1 câu đúng phần lớn — luôn kèm link nguồn, không ảo giác
• Chi phí thật: chỉ tốn 21 credits gói free (gói free tặng 1.000+ credits)
• Nói thẳng giới hạn: bản này dùng trích xuất (chưa cắm LLM) nên chưa mượt như văn viết — code đã mở sẵn đường cắm LLM

⏱️ Nội dung video:
00:00 Mở đầu — từ Short tới hands-on
00:36 Chương 1: Lấy API key miễn phí (màn hình thật)
01:04 Chương 2: Scrape 1 trang bằng Firecrawl thật
01:52 Chương 3: Crawl 20 trang + lập chỉ mục BM25
02:42 Chương 4: Hỏi đáp 3 câu — chấm điểm tại chỗ
03:38 Chương 5: Giới hạn thật + chi phí thật

💻 Full Source Code trên GitHub (kèm README chạy ngay):
https://github.com/ptit9x/firecrawl-doc-qa-chatbot

📺 Xem thêm:
▸ Bản Short 212K sao Firecrawl: https://www.youtube.com/shorts/X_VzNIpN_OU
▸ Playlist "Repo GitHub Đáng Thử": https://www.youtube.com/playlist?list=PLJ3ONlSO8e_o
▸ Playlist "Xóa Code Thừa": https://www.youtube.com/playlist?list=PLKTnfAn_Wq6w

Video tới bạn muốn mình cắm thêm LLM miễn phí để chatbot trả lời mượt hơn, hay test repo GitHub nào tiếp? Comment nhé!

#Firecrawl #AIChatbot #RAG #GitHub #AI #LapTrinh #LapTrinhLaCuocSong
```

### YouTube Tags (copy-paste)

```text
firecrawl, firecrawl tutorial, firecrawl hướng dẫn, làm chatbot từ website, chatbot hỏi đáp tài liệu, biến website thành chatbot ai, rag chatbot, crawl website cho ai, web scraping markdown, bm25 search, github repo đáng thử, dự án ai cho sinh viên, làm chatbot miễn phí, firecrawl api free, học làm ai, lập trình python ai, ai engineer việt nam, lập trình là cuộc sống
```
