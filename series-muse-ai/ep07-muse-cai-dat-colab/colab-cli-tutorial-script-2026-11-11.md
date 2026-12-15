# Kịch bản video dài: Xin máy ảo GPU T4 MIỄN PHÍ bằng Google Colab CLI

**Kênh:** Lập trình là cuộc sống (@laptrinhlacuocsong)
**Định dạng đề xuất:** Video dài 7–9 phút, quay màn hình Terminal trên Mac thật
**Ngày soạn:** 11/11/2026 — số liệu đã kiểm chứng lại từ repo gốc sáng 11/11
**Video liên quan đã đăng:** Short 68s ngày 10/11 — https://www.youtube.com/shorts/M-NY6WnJoZw
Video dài này là bản hướng dẫn chi tiết mà comment ghim của Short đã hứa (CTA "WHISPER").

---

## 1. ĐIỀU TRA — FACT đã kiểm chứng

### Nó là gì?
- **google-colab-cli** — CLI chính chủ của Google để cấp phát và điều khiển runtime Google Colab ngay từ Terminal, không cần mở Notebook trên trình duyệt.
- Repo: https://github.com/googlecolab/google-colab-cli
- **FACT 11/11/2026:** Public, Apache-2.0, **2.224 stars / 309 forks** (tăng từ 2.137 stars ngày 10/11), tạo 17/04/2026, Google công bố chính thức **05/06/2026** — KHÔNG phải mới ra mắt tháng 11.
- **Chỉ Linux + macOS.** Windows chưa được hỗ trợ (README ghi rõ).
- Có sẵn Agent Skill đi kèm: `skills/colab-operator` — để AI agent tự vận hành Colab.

### Xin được máy gì?
| Loại | Tên | Free? |
|---|---|---|
| GPU | **T4 (16GB VRAM, Turing)** | **Có — khi còn slot** |
| GPU | L4, G4, A100, H100 | Không — cần Pro/Pro+ hoặc Compute Units |
| TPU | v5e1, v6e1 | Trả phí theo CU |
| CPU | CPU runtime | Có |

### Giá thật (đừng để bị hype)
- Free: $0, không cần thẻ, chỉ cần tài khoản Google.
- Pay-as-you-go / Pro: **$9.99 / 100 CU**, Pro+ $49.99 / 600 CU. CU hết hạn sau 90 ngày.
- Đo thực tế độc lập 2026 (Google không công bố bảng rate): 100 CU ≈ 80–90 giờ T4, ≈ 18 giờ A100 40GB, ≈ 5–6 giờ H100.
- **Giới hạn free phải nói thẳng trong video:** quota động, Google không cam kết có GPU; session tối đa ~12 giờ, idle ~90 phút là ngắt; dùng nhiều có thể bị khóa GPU tạm thời 1 ngày trở lên; dữ liệu trên VM mất khi stop — phải download hoặc mount Drive.

---

## 2. T4 LÀM ĐƯỢC GÌ / KHÔNG LÀM ĐƯỢC GÌ?

### Làm được — và rất hợp với dân code Việt
1. **Whisper làm phụ đề tiếng Việt:** chạy `faster-whisper large-v3` transcribe video dài, xuất .srt — việc nặng về tính toán, nhẹ về "thông minh", đúng sở trường T4.
2. **Sinh ảnh SD 1.5 / SDXL + LoRA:** làm thumbnail, ảnh minh họa kênh, ComfyUI bản nhẹ (bản quantized).
3. **Fine-tune LLM nhỏ kiểu QLoRA:** model 7–9B (Qwen, Llama, Mistral) với 4-bit quantization — vừa 16GB VRAM.
4. **Chạy inference LLM 7–8B quantized:** GGUF / AWQ / 4-bit để test, làm demo, batch inference offline.
5. **Học & train model nhỏ:** PyTorch, YOLO, phân loại ảnh, train từ đầu model vừa/nhỏ, làm bài tập ML.
6. **Batch job tự động:** OCR hàng loạt, embedding, xử lý audio/video bằng ffmpeg + CUDA, render thử nghiệm.
7. **Cho AI agent dùng:** qua `colab-operator` skill + `colab run`, agent tự xin GPU, chạy xong tự tắt.

### Không làm được / đừng kỳ vọng
- Không thay được Claude Sonnet/Opus hay ChatGPT — T4 là *phần cứng*, nó chỉ chạy model open-source nhỏ mà bạn tự tải về.
- Không train nổi model 30B+ full precision, không multi-GPU, không train liên tục nhiều ngày.
- Không dùng làm server API production 24/7 — session bị ngắt, IP không cố định, muốn serve phải qua tunnel và vẫn bị giới hạn phiên.
- Không đào coin (vi phạm ToS Colab), không cam kết lúc nào xin cũng được T4 giờ cao điểm.

---

## 3. TIÊU ĐỀ + THUMBNAIL

**Tiêu đề chính (khuyên dùng):**
> Xin GPU T4 MIỄN PHÍ Từ Google Chỉ Bằng Terminal — Colab CLI Hướng Dẫn Từ A-Z

**Tiêu đề dự phòng:**
1. Đừng Mở Colab Bằng Trình Duyệt Nữa! Dùng Colab CLI Xin GPU Trong 30 Giây
2. GPU Free Cho Dân Code: Chạy Whisper, SDXL, Train AI Không Cần Card Màn Hình

**Text thumbnail (3 dòng, chữ to):**
```
GPU T4 FREE
1 DÒNG LỆNH
KHÔNG CẦN BROWSER
```

---

## 4. KỊCH BẢN CHI TIẾT THEO CẢNH

> Quy ước: **[VO]** = lời thoại đọc / nói trước camera, **[MÀN HÌNH]** = quay Terminal thật, **[CHỮ TRÊN HÌNH]** = text overlay.

### CẢNH 0 — HOOK (0:00–0:35)

**[VO]**
> Máy của bạn không có card màn hình? Vẫn train AI, vẫn làm phụ đề bằng Whisper, vẫn sinh ảnh SDXL được — vì Google cho bạn mượn hẳn một con GPU T4 miễn phí. Và từ năm nay, bạn không cần mở trình duyệt, bấm bấm Notebook nữa. Chỉ một dòng lệnh trong Terminal là xin được máy. Hôm nay mình hướng dẫn từ A đến Z: cài, xin GPU, chạy thử 3 demo thật, và lấy file về. Nhưng nói trước cho đỡ thất vọng: free thật chỉ có T4 thôi, còn A100, H100 thì phải trả tiền — cuối video mình nói rõ hết giới hạn.

**[MÀN HÌNH]** Terminal gõ `colab new --gpu T4` → hiện session, cắt nhanh sang `nvidia-smi` hiện Tesla T4.
**[CHỮ TRÊN HÌNH]** `GPU T4 = 0đ`

### CẢNH 1 — COLAB CLI LÀ GÌ? (0:35–1:20)

**[VO]**
> Đây là google-colab-cli, tool chính chủ của Google, mã nguồn mở Apache-2.0, công bố từ tháng 6 năm 2026 — trên mạng có bài nói "Google vừa ra mắt sáng nay", cái đó là tin cũ đào lại, đừng tin ngày tháng đó. Hiểu đơn giản: Colab cũ là bạn vào web, mở Notebook, bấm từng ô. Colab CLI là bạn ở yên trong Terminal, trong VS Code, ra lệnh: xin máy, ném file Python lên chạy, tải kết quả về, tắt máy. Rất hợp với script tự động và với AI agent.

**[MÀN HÌNH]** Mở repo GitHub, lướt README: Key Features, danh sách GPU T4/L4/G4/A100/H100, TPU.
**[CHỮ TRÊN HÌNH]** `Linux + macOS only — Windows chưa hỗ trợ`

### CẢNH 2 — CÀI ĐẶT (1:20–2:10)

**[VO]**
> Chuẩn bị: một tài khoản Google, máy Mac hoặc Linux, có Python. Cài bằng uv là cách Google khuyên, hoặc pip cũng được. Lần đầu chạy, nó sẽ mở trình duyệt để bạn đăng nhập Google và cấp quyền — bước này chỉ làm một lần.

**[MÀN HÌNH — gõ thật, để nguyên lệnh cho người xem copy]**
```bash
# Cách 1 — uv (khuyên dùng)
uv tool install google-colab-cli

# Cách 2 — pip
pip install google-colab-cli

# Kiểm tra
colab version
colab usage
```
**[VO tiếp]**
> Lệnh `colab usage` cho bạn xem tài khoản còn bao nhiêu compute unit và đang burn bao nhiêu một giờ. Tài khoản free thì cứ để ý lệnh này là biết mình còn quota hay không.

### CẢNH 3 — XIN GPU T4 (2:10–3:00) — PHẦN CỐT LÕI

**[VO]**
> Giờ là dòng lệnh trong tiêu đề video. Mình đặt tên session là `gpu-free` cho dễ quản lý.

**[MÀN HÌNH]**
```bash
# Xin 1 máy ảo GPU T4 miễn phí
colab new -s gpu-free --gpu T4

# Xem mình được cấp máy gì
colab status -s gpu-free
colab sessions

# Kiểm chứng GPU thật
echo 'import torch; print(torch.cuda.get_device_name(0))' | colab exec -s gpu-free
```
**[VO tiếp]**
> Nó in ra Tesla T4 là xong — bạn đã có một máy ảo 16GB VRAM trên mây của Google, mà không tốn một đồng. Nếu giờ cao điểm nó báo không có GPU, đừng cố spam lệnh, đợi lúc khác hoặc dùng tạm CPU, vì quota free là động, Google không cam kết lúc nào cũng có.

### CẢNH 4 — 3 CÁCH CHẠY CODE (3:00–4:20)

**[VO]**
> Có 3 cách chạy, tùy việc. Cách 1: có sẵn session, ném một file Python lên chạy bằng `exec`. Cách 2 — mình thích nhất — `colab run`: nó tự xin máy, chạy xong tự tắt, khỏi sợ quên tắt tốn quota. Cách 3: SSH hoặc REPL khi bạn muốn vào hẳn trong máy để mò.

**[MÀN HÌNH]**
```bash
# Cách 1: chạy file trên session đang có
colab exec -s gpu-free -f train.py

# Cách 2: ephemeral — xin máy, chạy, tự tắt (khuyên dùng cho job ngắn)
colab run --gpu T4 train.py

# Cách 3: vào máy / chạy lệnh shell
colab ssh -s gpu-free -- nvidia-smi
colab repl -s gpu-free

# Cài thêm thư viện trên máy ảo (dùng uv, nhanh hơn pip)
colab install -s gpu-free torch transformers
```

### CẢNH 5 — DEMO THẬT: WHISPER LÀM PHỤ ĐỀ TIẾNG VIỆT (4:20–5:50)

**[VO]**
> Lý thuyết đủ rồi, làm việc thật luôn. Đây là việc mình dùng T4 nhiều nhất: lấy một video tiếng Việt, dùng Whisper large-v3 để tự làm phụ đề .srt. Máy yếu ở nhà chạy cái này rất lâu, ném lên T4 thì khác hẳn. Quy trình chỉ có: upload file audio, chạy script, download file .srt về.

**[MÀN HÌNH]**
```bash
colab upload -s gpu-free video.mp3 ./video.mp3
colab install -s gpu-free faster-whisper

# file transcribe.py: load model large-v3, language="vi", xuất video.srt
colab exec -s gpu-free -f transcribe.py

colab download -s gpu-free video.srt ./video.srt
```
**[VO tiếp]**
> Ngoài Whisper, cùng một con T4 này bạn làm được ba việc nữa rất đáng tiền: một, sinh ảnh SDXL và train LoRA làm thumbnail; hai, fine-tune model 7 đến 9 tỷ tham số bằng QLoRA; ba, chạy thử một model LLM nhỏ bản quantized để test ý tưởng trước khi thuê GPU xịn. Nguyên tắc chọn việc cho T4 free là: việc nặng tính toán nhưng không cần model khổng lồ.

**[CHỮ TRÊN HÌNH]** `T4 hợp nhất: Whisper • SDXL/LoRA • QLoRA 7–9B`

### CẢNH 6 — LẤY DỮ LIỆU VỀ + TẮT MÁY (5:50–6:40)

**[VO]**
> Cảnh báo quan trọng nhất của video: máy này là máy tạm. Bạn tắt session là toàn bộ file trên máy mất hết. Cho nên làm xong phải download về, hoặc mount Google Drive vào mà ghi thẳng lên Drive. Và nhớ tắt máy khi xong việc, đừng treo session vô ích.

**[MÀN HÌNH]**
```bash
# Mount Drive (ghi file bền vững)
colab drivemount -s gpu-free

# Xem / tải / xóa file trên máy ảo
colab ls -s gpu-free
colab download -s gpu-free checkpoints/model.bin ./model.bin
colab rm -s gpu-free file-tam.txt

# Xem lại usage, rồi TẮT MÁY
colab usage
colab stop -s gpu-free
```

### CẢNH 7 — GIỚI HẠN PHẢI BIẾT + LỖI THƯỜNG GẶP (6:40–7:40)

**[VO]**
> Tổng kết phần không vui nhưng cần thiết. Một: free chỉ có T4, và không cam kết có máy — giờ cao điểm có thể chỉ được CPU. Hai: session tối đa khoảng 12 giờ, để idle tầm 90 phút là bị ngắt, dùng nhiều có khi bị khóa GPU tạm thời. Ba: A100, H100, L4 muốn dùng thì nạp compute unit, khoảng 9,99 đô cho 100 unit — 100 unit đó đo thực tế được khoảng 80 đến 90 giờ T4 nhưng chỉ khoảng 18 giờ A100 thôi. Bốn: Windows chưa chạy được CLI này. Năm: đừng dùng làm server chạy 24 trên 7, và tuyệt đối đừng đào coin, vi phạm điều khoản là khóa tài khoản.
>
> Lỗi hay gặp nhất: một là xin GPU đúng giờ cao điểm thì không có máy — chuyển sang chạy khuya hoặc sáng sớm; hai là quên download file rồi stop — mất sạch; ba là cài thư viện bằng pip chậm — cứ dùng lệnh `colab install`, nó ưu tiên uv nên nhanh hơn nhiều.

### CẢNH 8 — OUTRO / CTA (7:40–8:10)

**[VO]**
> Tóm lại: một dòng lệnh `colab new --gpu T4` là bạn có GPU miễn phí để học AI, làm phụ đề, sinh ảnh và fine-tune model nhỏ — không cần đầu tư card màn hình. Video Short 1 phút giới thiệu tool này mình đã để link dưới phần mô tả, còn nếu bạn muốn mình làm tiếp video riêng: lấy chính T4 này chạy Whisper làm phụ đề cho một video dài từ đầu đến cuối, thì comment chữ WHISPER nhé. Đăng ký kênh Lập trình là cuộc sống để không bỏ lỡ video đó. Hẹn gặp lại anh em ở video sau.

**[MÀN HÌNH]** Outro chuẩn v2 của kênh: hero `< Lập trình là cuộc sống />` + thẻ dưới chỉ có nút Subscribe ở giữa (không ảnh cá nhân, không lặp tên kênh).

---

## 5. MÔ TẢ YOUTUBE (bản nháp sẵn để dán)

```
Xin GPU T4 miễn phí từ Google ngay trong Terminal với Google Colab CLI — không cần mở trình duyệt, không cần card màn hình.

⚠️ Nói cho đúng: tool này Google công bố từ 05/06/2026. Free thật chỉ có T4 (quota động, session tối đa ~12h). A100/H100 cần Colab Pro/Pro+ hoặc compute units (~$9.99/100 CU).

Repo chính thức: https://github.com/googlecolab/google-colab-cli
Short 68s giới thiệu: https://www.youtube.com/shorts/M-NY6WnJoZw

⏱️ Chương:
00:00 GPU T4 free bằng 1 dòng lệnh
00:35 Colab CLI là gì?
01:20 Cài đặt
02:10 Xin GPU T4
03:00 3 cách chạy code: exec / run / ssh
04:20 Demo Whisper làm phụ đề tiếng Việt
05:50 Lấy file về + mount Drive + tắt máy
06:40 Giới hạn & lỗi thường gặp

Lệnh chính:
uv tool install google-colab-cli
colab new --gpu T4
colab run --gpu T4 train.py
colab usage
colab stop

#GoogleColab #ColabCLI #GPUFree #LapTrinhLaCuocSong
```

## 6. COMMENT GHIM (bản nháp)

```
📌 Toàn bộ lệnh trong video mình để ở phần mô tả, copy là chạy.
Anh em xin được T4 lúc mấy giờ? Comment giờ + khu vực để mọi người biết khung giờ nào dễ xin được GPU free nhất nhé 👇
Muốn mình làm video Whisper chi tiết thì comment "WHISPER".
```

---

## 7. LƯU Ý QUAY (cho Henry)

- Quay Terminal thật trên Mac: Muse không chạy shell trên Mac được, nên các lệnh ở Cảnh 2–6 cần Henry tự gõ/chạy trên Mac (giống dependency đã ghi ở Short).
- Nên chạy thử 1 vòng trước khi quay chính: `colab new --gpu T4` → `nvidia-smi` qua `colab ssh --` → `colab stop`, để tránh quay trúng lúc hết quota.
- Giữ khung giờ quay sáng sớm / khuya để dễ xin được T4.
- Không quay màn hình lúc đăng nhập Google (che/blur email + token ở `~/.config/colab-cli/`).
