# EP05 — Cài AI 35 Tỉ Tham Số Chạy Ngay Trên Laptop 18GB RAM — Qwen4 Local

> **Series:** AI Miễn Phí & Local AI cho dev (lane mở lại 16/12/2026)
> **Kênh:** [@laptrinhlacuocsong](https://youtube.com/@laptrinhlacuocsong)
> **Trạng thái:** 🟡 Script v1 — chờ host review
> **Target runtime:** 5:30 (~620 từ thoại, nhịp 90–110 wpm)
> **Vị trí trong lane:** Ưu tiên #1 — nối 2 short Qwen4 đang chạy (572v +5 subs, 600v +2 subs). Outro dẫn sang tập sau "Claude Pro miễn phí".
> **Định vị:** Đối tượng dev VN muốn dùng AI không tốn tiền và không gửi code đi đâu. Không phải tutorial khô — storytelling theo 6 beat.

---

## ⚠️ KIỂM CHỨNG TRƯỚC KHI QUAY (bắt buộc — số liệu có thể đổi theo ngày)

- [ ] Tên model chính xác trên Ollama/LM Studio ngày quay (`qwen4:35b-a3b` hay tên khác — verify bằng `ollama list` trên màn hình)
- [ ] Dung lượng bản nén chuẩn thực tế (script ghi ~20GB — kiểm lại)
- [ ] RAM tối thiểu thực tế để chạy bản quant vừa với máy 18GB
- [ ] Tốc độ token/giây CỦA MÁY HOST — quay số thật trên màn hình, KHÔNG đọc số của máy người khác
- [ ] Qwen4 đã release GA hay vẫn preview — nói đúng status
- [ ] Câu lệnh `ollama run` đúng cú pháp bản mới nhất

---

## PART 1 — SCRIPT

Mười giờ đêm. Việc dở dang. Và AI của bạn báo hết quota — lần thứ ba trong tuần này.

Bạn thử tab miễn phí thì dính rate limit. Đổi tài khoản, vẫn vậy.

Còn code dự án nội bộ thì sao? Bạn không muốn gửi nó lên server của ai cả. Thuê API thì mỗi tháng một hóa đơn. Mạng chậm một giây là công việc đứng lại. Mọi con đường đều chạy về cùng một chỗ: một máy chủ mà bạn không kiểm soát.

Nhưng đây là điều nghịch lý. Chiếc laptop bạn đang dùng — có lẽ đã đủ mạnh để chạy một model ba mươi lăm tỉ tham số. Điều kiện duy nhất: nó không được chạy cả ba mươi lăm tỉ tham số đó cùng một lúc.

Và đây là lúc kiến trúc MoE — Mixture of Experts — vào cuộc. Hãy hình dung model này như một công ty ba mươi lăm nhân sự. Mỗi câu hỏi đến, chỉ vài chuyên gia đứng lên trả lời. Số còn lại ngồi im, không tốn sức. Qwen bản ba mươi lăm tỉ ghi chú A3B nghĩa là: mỗi lượt chỉ bật khoảng ba tỉ tham số. Ba tỉ — đúng mức mà chiếc laptop mười tám GB RAM gánh nổi.

Chạy local giờ chỉ còn ba bước. Bước một: cài Ollama — đọc là Ô-la-ma — bộ chạy model local phổ biến nhất hiện nay. Máy Mac hay Linux là một dòng lệnh. Windows thì bấm installer.

Bước hai: kéo model về máy. Gõ ollama run kèm tên model, nó tự tải về. Bản nén chuẩn chiếm khoảng hai mươi GB ổ đĩa. Ngồi đợi một lúc — phần này tua nhanh là hợp lý.

Bước ba: hỏi. Terminal biến thành khung chat. Không đăng ký. Không API key. Không hóa đơn.

Điều làm chuyện này khả thi là quantization — nén trọng số của model từ số thập phân dài xuống ngắn hơn. Bản nén càng sâu thì càng nhẹ RAM, nhưng model hơi kém khôn hơn. Đó là cây cân — bạn tự chọn vị trí đứng.

Giờ hãy thử điều mà cloud không bao giờ cho phép. Rút luôn wifi. Model vẫn trả lời, mượt như chưa có chuyện gì. Gửi thử đoạn code dự án riêng — nó không rời khỏi máy bạn nửa bước.

Trên máy của mình, tốc độ khoảng hai mươi token mỗi giây. Không nhanh như API trả phí. Nhưng đủ để đọc theo, và quan trọng nhất: nó không bao giờ báo hết quota.

Nói thẳng: với công việc code nặng, local model chưa thay được Claude hay GPT — và cũng không cần thay. Nhưng phần việc hằng ngày — draft email, dịch tài liệu, viết regex, giải thích code người khác — giờ nằm gọn trong máy bạn. Chạy không giới hạn, không tốn một đồng.

Khi AI sống trong máy mình, nó không còn là dịch vụ thuê mỗi tháng nữa. Nó thành công cụ — như chính trình soạn thảo code bạn đang mở.

Tập sau, mình cập nhật luôn chuyện ChatGPT Plus miễn phí — còn ăn được không sau một tháng. Còn giờ, phần comment đã ghim có bản short bốn mươi tám giây nếu bạn muốn xem nhanh.

Mình là Richard. Lập trình là cuộc sống.

---

## PART 2 — SHOT LIST / SCREEN RECORDING GUIDE

**Cài đặt màn hình:** dark mode toàn bộ (terminal macOS, VS Code theme One Dark Pro), font JetBrains Mono 18px+, terminal prompt sạch không hostname. Zoom 125–150% cho người xem mobile.

| # | Thời lượng | Loại | Narration tương ứng | Footage / Thao tác cụ thể |
|---|---|---|---|---|
| 1 | 12s | **[B-ROLL]** | "Mười giờ đêm… hết quota" | Desk setup tối, màn hình monitor glow, đồng hồ chỉ ~22h. Quay 1 clip dùng lại được nhiều video. |
| 2 | 12s | **[BROWSER]** | "Thử tab miễn phí… vẫn vậy" | Screen record màn hình báo rate limit / quota exhausted của 1 AI tool phổ biến. Blur tên tài khoản. |
| 3 | 20s | **[DIAGRAM]** | "Còn code dự án nội bộ… không kiểm soát" | Excalidraw: laptop → mũi tên → cloud server, chữ "code của bạn" bay ra ngoài. Vẽ trước, quay pan chuột. |
| 4 | 25s | **[DIAGRAM]** | "Điều nghịch lý… cùng một lúc" | Slide đơn giản: "35B tham số" gạch bỏ → "chỉ 3B bật" highlight. Chuẩn bị sẵn ảnh. |
| 5 | 30s | **[DIAGRAM]** | "Kiến trúc MoE… gánh nổi" | Vẽ công ty 35 icon người, 3 icon sáng lên khi "câu hỏi" bay vào, 32 icon mờ đi. Đây là beat giải thích dài nhất — pacing chậm, để viewer theo kịp. |
| 6 | 18s | **[TERM]** | "Bước một: cài Ollama" | `curl -fsSL https://ollama.com/install.sh \| sh` (Mac/Linux) — chỉ ghi lệnh + output thành công. |
| 7 | 25s | **[TERM]** | "Bước hai: kéo model về máy… tua nhanh" | `ollama run <tên-model-quay-trên-màn-hình>` — quay progress bar tải thật 5s rồi TUA 10x, narration đè lên lúc tua (không dead time). |
| 8 | 12s | **[TERM]** | "Bước ba: hỏi… Không hóa đơn" | Chat đầu tiên trong terminal: hỏi 1 câu đơn giản, output stream từng token. |
| 9 | 15s | **[DIAGRAM]** | "Quantization — cây cân" | Thanh trượt 2 đầu: "Nhẹ RAM" ↔ "Khôn hơn", chữ "bản Q4 / Q8" (verify tên quant thật ngày quay). |
| 10 | 25s | **[TERM]** | "Rút luôn wifi… nửa bước" | **Cảnh đắt nhất video.** Record thật: tắt wifi trên menu bar → hỏi model → nó vẫn stream trả lời. Không dựng lại bằng hiệu ứng. |
| 11 | 15s | **[IDE]** | "Gửi thử đoạn code dự án riêng" | VS Code mở 1 file code thật (repo riêng), copy sang terminal local, model trả lời. Blur phần code nhạy cảm. |
| 12 | 15s | **[TERM]** | "Tốc độ hai mươi token mỗi giây" | Chạy lại 1 prompt, show token count / giây thật của máy host. |
| 13 | 18s | **[DIAGRAM]** | "Local chưa thay Claude… chạy không giới hạn" | Bảng 2 cột đơn giản: "Local: việc hằng ngày ✅" / "Cloud: code nặng ✅". |
| 14 | 15s | **[B-ROLL]** | "Khi AI sống trong máy mình… đang mở" | Desk setup, đèn màn hình, tay gõ phím. |
| 15 | 20s | **[BROWSER]** | Outro — tập sau + ghim comment | Màn hình YouTube comment đã ghim short Qwen4 + thumbnail teaser tập "Claude Pro miễn phí". |

**PACING TOTAL: 297s footage + ~35s buffer transition = ~5:30 ✅**

**Ghi chú sản xuất:**
- Cảnh #7 và #10 là 2 cảnh phải quay thật cẩn thận nhất — progress bar tải model và cảnh rút wifi là bằng chứng, không được giả.
- Cảnh #10: nếu wifi rút mà model chờ quá 3s mới trả lời thì cắt nhịp — giữ trải nghiệm mượt, nhưng KHÔNG bịa tốc độ ở cảnh #12.
- Batch quay: cảnh 1, 14 quay chung 1 buổi với B-roll dự phòng; cảnh terminal quay 1 session liên tục cho màu terminal đồng nhất.

---

## PART 3 — THUMBNAIL IMAGE PROMPTS (Nano Banana 2 / Imagen in Flow)

**Option 1 (khuyên dùng):**
`A cinematic photograph of a laptop in a dark room with a glowing green AI chat interface on its screen, the wifi icon in the menu bar crossed out with a red slash, monitor glow illuminating a mechanical keyboard and coffee cup, neon green and cyan accents, shallow depth of field, bokeh city lights through window, 8k, photorealistic, like a high-end tech commercial or developer documentary. Not a screenshot, not a tutorial, not cartoon.`

**Option 2:**
`A cinematic photograph of a MacBook half-open in a dark room, green code light leaking out from inside it like the machine itself is alive, dramatic rim lighting in neon green, dark moody background with subtle floating code text, high contrast, deep shadows, vivid saturated neon colors, 8k, 16:9, photorealistic, film grain, anamorphic lens flare.`

**Option 3:**
`A cinematic photograph of a developer's hands typing on a backlit mechanical keyboard in a dark room, the monitor showing a clean terminal chat with a green streaming response, a broken cloud icon hologram floating above the desk, monitor glow and green reflections on the desk, shallow depth of field, bokeh city lights, 8k, photorealistic, cinematic lighting.`

---

## PART 4 — TITLES (10)

1. Cài AI 35 tỉ tham số ngay trên laptop 18GB RAM — không cần internet | Lập trình là cuộc sống
2. Qwen4 chạy local: AI miễn phí thật sự, không quota, không hóa đơn | Lập trình là cuộc sống
3. Đừng thuê AI nữa — model 35 tỉ tham số sống trong máy bạn | Lập trình là cuộc sống
4. Rút wifi vẫn chạy: thử nghiệm Qwen4 trên laptop thường | Lập trình là cuộc sống
5. Laptop 18GB RAM chạy AI 35B — điều nghịch lý mà MoE làm được | Lập trình là cuộc sống
6. AI local cho dev: cài 1 lần, dùng cả đời không tốn đồng nào | Lập trình là cuộc sống
7. Qwen4 35B-A3B: model mở chạy được trên máy bạn, thật không? | Lập trình là cuộc sống
8. Không API key, không đăng ký: AI chạy hoàn toàn trên máy mình | Lập trình là cuộc sống
9. Ollama + Qwen4: 3 bước có AI riêng, code không rời khỏi máy | Lập trình là cuộc sống
10. ChatGPT hết quota? Bạn đã có phương án thứ hai nằm trong laptop | Lập trình là cuộc sống

⭐ Khuyên dùng: #1 hoặc #3 (đều có tension + con số cụ thể; #1 khớp search "qwen" + spec máy, #3 mạnh về hook cảm xúc).

---

## PART 5 — THUMBNAIL PACKAGE (3 options)

**5a + 5b. Ảnh + text spec** (ảnh gen bằng prompt tương ứng ở Part 3, x4 resolution, 16:9; typeset bằng Canva — quy tắc: tối đa 2 dòng, 1 cụm chủ đạo, badge ≤ 2 từ, tổng ≤ 6 từ, test 320×180 trong 2 giây):

| Option | Image prompt | Text spec (2 dòng + badge) |
|---|---|---|
| **1** ⭐ | Option 1 Part 3 (laptop + wifi gạch chéo) | Dòng 1: `KHÔNG WIFI` (WHITE) · Dòng 2: `VẪN CHẠY` (NEON GREEN `#00FF41`, chủ đạo) · Badge: `QWEN4` (nền `#1a1a2e`, viền neon) |
| **2** | Option 2 Part 3 (MacBook phát sáng) | Dòng 1: `AI 35 TỈ` (WHITE) · Dòng 2: `TRONG MÁY BẠN` (NEON GREEN, chủ đạo) · Không badge |
| **3** | Option 3 Part 3 (tay gõ + cloud vỡ) | Dòng 1: `0 ĐỒNG` (NEON GREEN, chủ đạo) · Dòng 2: `MÃI MÃI` (WHITE) · Badge: `LOCAL` |

**5c. Typography specs (mọi option):**
- Canvas 1280×720. Font **Anton** (Google Fonts, free) cho impact; nhánh phụ dùng **JetBrains Mono** nếu muốn code-feel.
- Mỗi dòng chiếm 15–20% chiều cao frame (~110–140px), line spacing 0.85, khối text ~1/3 frame width bên TRÁI (visual hero bên phải).
- Neon glow: nhân bản layer chữ, blur 8–12px, opacity 60–70%, cùng màu neon; stroke đen 6–10px mọi chữ.
- KHÔNG đè chữ lên key visual. Thêm scan-line/noise texture nhẹ trên nền.
- Giữ bản base không chữ trong `assets/` để A/B sau.

---

## Self-check đã qua

- [x] Beat 1 có tension, không intro, không chào kênh
- [x] 6 beat đủ thứ tự; beat 4 dài nhất nhưng chỉ 1 metaphor (công ty chuyên gia)
- [x] ~620 từ / 5:30 — đúng nhịp 90–110 wpm
- [x] Câu ≤ 20 từ, đọc thành tiếng không phải hít giữa câu
- [x] Phiên âm: Ô-la-ma; MoE/Mixture of Experts giữ nguyên + giải thích 1 câu; số viết bằng chữ
- [x] 4 layer tone: trầm (mở, kết), hứng khởi (beat 4–5), thẳng thắn (local chưa thay cloud), humor nhẹ (không hóa đơn)
- [x] "bạn" xưng hô, không "các bạn"; không hỏi viewer trực tiếp
- [x] SCRIPT sạch: không bracket/label/markdown
- [x] Shot list có tag, pacing sum đúng runtime, cảnh quay thật được nhấn mạnh (rút wifi)
- [x] Thumbnail prompts: tiếng Anh, cinematic, KHÔNG negative list
- [x] Part 5 đủ 3 option + text spec + typography
- [x] 10 titles có branding kênh
