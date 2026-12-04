# EP02 — Học Claude Code & Claude App qua 9Router trước khi dùng Claude thật (script v2)

> v2 viết 2026-12-04, khớp footage mới trong `videos/` (quay 2026-12-04).
> Bản này KHÔNG ghi đè script.md cũ — giữ bản cũ để đối chiếu.
>
> **Định vị (Henry chốt 2026-12-04):** Học Claude cho thạo TRƯỚC khi dùng Claude thật.
> Luyện workflow bằng model free qua 9Router để không đốt quota trả phí vào giai đoạn mò mẫm —
> vì Claude thật đáng tiền, nên khi trả tiền phải dùng cho hiệu quả. Free qua 9Router là sân tập, không phải đồ thay thế Claude trả phí cho việc nghiêm túc.
>
> **Thứ tự demo (Henry chốt 2026-12-04):** Lần lượt, KHÔNG song song.
> Terminal (Claude Code) trước → câu chuyển nguyên văn: "Nếu bạn cảm thấy Terminal khó dùng thì có thể dùng Claude App" → Claude App sau.
>
> **Quy tắc đọc khi thu voice Hải Đăng (text thu tiếng viết theo cột "đọc", phụ đề/chữ trên hình giữ nguyên văn):**
> - `9Router` → đọc "Nine Router"
> - `localhost` → đọc "lô cồ host"
> - `20128` → đọc "hai không một hai tám"
>
> **Số liệu được phép nói (đã kiểm chứng từ footage):** 9Router v0.5.123 · cổng localhost:20128 ·
> model combo `claude-free-llm` · Claude App hiện "richard · Gateway" · project demo `vibe-coding-dashboard-with-muse` ·
> kết quả chốt: commit 550969b, 4 files +32/−8, build sạch, 22/22 tests pass, lint 0 errors / 5 warnings.
> **CẤM dùng lại số của script cũ** (255 requests, $18.76, model "claude-free-models", project vibe-tube-atlas, /init CLAUDE.md, glm-5.1, plugin context7) — không còn footage nào chứng minh.

---

## PART 1 — SCRIPT NÓI

### S1 · Hook

Bạn muốn học Claude Code, nhưng mới buổi đầu mò mẫm mà đã đốt quota của gói trả phí thì xót lắm. Claude xịn, và nó đáng tiền — nhưng đáng tiền nhất là khi bạn đã thạo việc, chứ không phải lúc còn đang học cách ra lệnh cho nó.

Video này mình học Claude theo cách rẻ nhất: nối Claude Code và Claude App vào Nine Router, chạy model miễn phí, luyện cho thạo toàn bộ workflow. Đến khi dùng Claude thật cho việc nghiêm túc, bạn sẽ không lãng phí một đồng nào vào lỗi của người mới.

### S2 · Ý tưởng trong 30 giây

Nine Router là một gateway chạy ngay trên máy bạn, ở địa chỉ lô cồ host hai không một hai tám. Ở tập trước mình đã nối sẵn các tài khoản miễn phí vào đó và tạo một combo model. Hôm nay mình chỉ làm một việc: trỏ Claude Code và Claude App về gateway này, thay vì trỏ thẳng về Claude trả phí.

Cách làm việc của Claude không đổi chút nào — vẫn đọc code, lập plan, sửa file, chạy kiểm tra như thường. Chỉ khác một chỗ: người trả lời phía sau là model miễn phí trong combo, nên bạn thử sai bao nhiêu lần cũng không tốn tiền. Học xong, muốn chuyển về Claude thật, bạn chỉ đổi lại địa chỉ kết nối.

### S3 · Demo 1 — Claude Code trong Terminal

Mở terminal, Nine Router đang chạy. Mình mở Claude Code ngay trong project vibe-coding-dashboard-with-muse và giao đúng một việc thật: review source code và lập plan sửa.

Claude Code bắt đầu bằng việc nạp skill code-reviewer của project, rồi xác định phạm vi: working tree đang có gì thay đổi so với bản đã commit. Nó đọc kỹ từng file liên quan, chạy lệnh kiểm tra của chính project, và nghĩ khá lâu ở những đoạn khó — đoạn chờ này lúc dựng mình sẽ tua nhanh, còn ngoài đời bạn cứ để nó làm.

Kết quả review rất đáng xem. Nó phát hiện phần refactor còn dở dang: hằng số đường dẫn Settings đã được tách ra trong navigation.ts nhưng chỗ dùng vẫn còn ghi cứng, một file index.lock cũ của git còn sót lại có thể chặn lần commit tiếp theo, và cấu hình lint chưa bỏ qua thư mục .claude. Ba phát hiện, đều có dẫn chứng file và dòng cụ thể — đây là kiểu việc bạn sẽ giao cho Claude mỗi ngày, và cũng là thứ cần luyện cho quen tay.

### S4 · Câu chuyển (nguyên văn Henry chốt)

Nếu bạn cảm thấy Terminal khó dùng thì có thể dùng Claude App.

### S5 · Demo 2 — Claude App

Cùng một việc đó, giờ làm trong Claude App. Mở app lên, góc dưới bên trái hiện "richard · Gateway" — nghĩa là app đang chạy qua Nine Router, và model đang chọn là combo claude-free-llm của mình.

Trong app, session "Work review and fix plan" chạy qua bốn bước. Nó đọc code, đối chiếu với tài liệu của project, xác nhận hai commit gần nhất, rồi chỉ ra đúng những vấn đề như bên terminal: refactor dở dang ở router.tsx và navigation.ts, thêm file index.lock cũ. Sau đó nó viết ra một plan sửa gồm năm bước rõ ràng: hoàn thiện refactor, cập nhật cấu hình lint, xoá file lock, chạy lại toàn bộ kiểm tra, và commit kèm ghi chú tài liệu.

Đến đây app hỏi bạn muốn làm tiếp thế nào — áp dụng tất cả và commit, chỉ sửa mà chưa commit, hay chỉ giữ plan. Mình chọn áp dụng tất cả. Đây là thói quen đáng luyện nhất khi học Claude: luôn đọc plan trước, đồng ý rồi mới cho nó đụng vào code.

### S6 · Kết quả

Và đây là kết quả cuối: app sửa xong ba file, cập nhật tasks, commit 550969b lên nhánh main — bốn file thay đổi, cộng ba mươi hai dòng, trừ tám dòng. Toàn bộ kiểm tra chạy lại trên đúng bản đã commit: build sạch, hai mươi hai trên hai mươi hai tests đạt, lint không lỗi. Working tree sạch, không còn file lock sót lại.

Nhấn mạnh lại: toàn bộ buổi làm việc này — review, lập plan, sửa, kiểm tra, commit — chạy bằng model miễn phí qua Nine Router. Tiền tốn: không đồng. Kỹ năng bạn luyện được thì chuyển nguyên sang Claude thật.

### S7 · Kết — khi nào học free, khi nào dùng Claude thật

Tóm lại cách dùng đúng: giai đoạn học và làm quen — học cách ra prompt, cách đọc plan, cách kiểm soát nó sửa file — cứ chạy qua Nine Router với model miễn phí, sai thì làm lại, không xót tiền. Còn khi vào việc thật, cần chất lượng cao nhất, cần nó đúng ngay từ lần đầu — hãy dùng Claude trả phí. Lúc đó bạn đã thạo workflow rồi, nên mỗi đồng trả cho Claude đều đi vào việc khó, không đi vào việc học.

Ở tập trước mình đã cài Nine Router và nối các tài khoản — bạn chưa xem thì xem lại tập đó trước. Video sau mình sẽ dùng chính workflow đã luyện hôm nay để làm một việc lớn hơn. Hẹn gặp lại.

---

## PART 2 — SHOT LIST (khớp footage thật)

| # | Cảnh | Footage | Thời lượng gốc | Ghi chú cắt |
|---|------|---------|----------------|-------------|
| 1 | S1 Hook | B-roll terminal/app (lấy từ 001/003, làm mờ nền + chữ hook) | — | Không dùng số liệu cũ |
| 2 | S2 Ý tưởng | `001_use_with_claude_code_02.mov` đoạn đầu (màn 9Router Choose Interface v0.5.123, localhost:20128) | clip 199s | Chỉ lấy vài giây đoạn menu gateway |
| 3 | S3 Terminal demo | `001_use_with_claude_code_01.mov` + `001_use_with_claude_code_02.mov` | 01 chưa đo được (file >50MB), 02 = 199s | Tua nhanh các đoạn "thinking" dài (có đoạn ~3m54s); giữ lúc nạp skill code-reviewer + 3 phát hiện |
| 4 | S4 Câu chuyển | Chữ trên nền template xanh lá kênh | 3–4s | Nguyên văn câu Henry chốt |
| 5 | S5 Claude App demo | `002_install_claude_app.mov` + `002_install_claude_app2.mov` (117s) + `002_install_claude_app3.mov` (20s) | app phần 1 chưa đo được (file >50MB) | Giữ chi tiết "richard · Gateway" + model claude-free-llm + hộp chọn cách áp dụng plan; tên clip có chữ "install" nhưng hình là demo — đừng để narration nói "cài đặt app" ở đoạn này |
| 6 | S6 Kết quả | `003_install_claude_app4.mov` | 7,7s | Cảnh chốt: commit 550969b, 22/22 tests — giữ nguyên tốc độ |
| 7 | S7 Kết | Outro text-only chuẩn kênh (chỉ nút Subscribe, không tên kênh trong card) | — | Nhắc lại tập 1 + hẹn video sau |

**Thiếu footage (cần Henry quyết):** phần "trỏ Claude về 9Router" trong mục Công cụ của dashboard (connect Claude Code / Claude App) — nếu không nằm trong 2 clip chưa soi được (001_01, 002 phần 1) thì S2 chỉ nói miệng, không có hình thao tác. Không quay bổ sung thì cắt bớt lời ở S2 cho khớp hình.

**Kiểm tra trước khi dựng:** quét mọi frame tìm API key/email nhạy cảm; footage quay ở độ phân giải Retina 3024×1964, dựng về 1920×1080.

---

## PART 3 — TITLES (định vị học trước khi trả tiền)

1. Học Claude Code MIỄN PHÍ trước khi trả tiền cho Claude — qua 9Router | Lập trình là cuộc sống
2. Đừng đốt quota Claude vào buổi học đầu tiên — luyện workflow bằng model free trước
3. Claude đáng tiền — nên học cho thạo bằng 9Router rồi hãy dùng Claude thật
4. Từ review code đến commit bằng model free: buổi luyện Claude Code đầu tiên của tôi
5. Terminal khó dùng? Học Claude trong app desktop — cùng qua 9Router

## PART 4 — THUMBNAIL (hướng mới, thay package cũ trong script.md)

- Ý chính: "HỌC CLAUDE TRƯỚC" / badge "0 ĐỒNG LÚC HỌC" — bỏ hẳn hướng "255 requests / 0 đồng thay Claude" của bản cũ.
- Giữ template xanh lá chuẩn kênh (#0d1117 nền, #7ee787 accent), chữ lớn bên trái, hình terminal Claude Code thật bên phải.
- 2 options để Henry chọn trước khi dùng, dựng trên frame thật từ footage (không dùng ảnh prompt điện ảnh của bản cũ).
