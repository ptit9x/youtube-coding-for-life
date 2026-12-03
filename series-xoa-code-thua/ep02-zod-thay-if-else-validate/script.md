# EP02 — Xóa 50 Dòng if-else Validate Bằng 6 Dòng Zod — Bản Dài Chi Tiết

> **Trạng thái:** ✅ Đã đăng YouTube — 2026-11-25
> **YouTube:** https://www.youtube.com/watch?v=LW3nVuTP_ys
> **Short liên quan:** https://youtube.com/shorts/Ot2UqPZyF_I (47 giây)
> **Playlist:** [Xóa Code Thừa — Viết Ít, Làm Nhiều](https://www.youtube.com/playlist?list=PLKTnfAn_Wq6w)
> **Thời lượng:** 4:01 (241s)
> **Thumbnail:** [thumbnail.jpg](file:///Users/richard/freelancer_videos/youtube-coding-for-life/series-xoa-code-thua/ep02-zod-thay-if-else-validate/assets/thumbnail.jpg) (clean base: [thumbnail-base.jpg](file:///Users/richard/freelancer_videos/youtube-coding-for-life/series-xoa-code-thua/ep02-zod-thay-if-else-validate/assets/thumbnail-base.jpg))

---

## PART 1 — SCRIPT

Năm mươi dòng if else chỉ để kiểm tra một cái form đăng ký. Mày có đang viết code kiểu này không? Video này tao xóa năm mươi dòng đó, thay bằng đúng sáu dòng Zod — và giải thích kĩ từng dòng một.

Chương một: vì sao kiểm tra dữ liệu bằng if else lại đau? Nhìn lại cái form đăng ký quen thuộc này đã. Đây là nửa đầu của bản viết tay, tao đếm thật từng dòng: tổng cộng năm mươi dòng. Mở đầu là hàm validateUser nhận input và một object errors rỗng.

Kiểm tra tên thôi đã bốn nhánh: trống, không phải chuỗi, ngắn hơn hai ký tự, dài hơn năm mươi ký tự. Email thêm ba nhánh nữa, có cả regex tự viết. Sang tuổi: thiếu, không phải số, không phải số nguyên — và vẫn còn tiếp ở nửa sau. Nửa sau đây: tuổi phải từ mười tám đến một trăm hai mươi. Rồi mật khẩu thêm bốn nhánh: trống, không phải chuỗi, ngắn hơn tám ký tự, thiếu chữ hoa, thiếu chữ số. Cuối hàm mới gom lỗi: có lỗi thì trả về object errors, không có thì trả data.

Bốn trường dữ liệu, năm mươi dòng — và đây mới chỉ là một cái form đăng ký đơn giản nhất. Tóm lại nỗi đau: mỗi trường là một chuỗi if else dài, thông báo lỗi rải rác khắp nơi, và chỉ cần sót một nhánh là dữ liệu rác lọt thẳng vào hệ thống. Và phần tệ nhất: thêm một trường mới, ví dụ số điện thoại, là viết thêm khoảng mười hai dòng if else nữa. Thêm một form khác là copy cả cục này sang chỗ mới. Sửa một quy tắc, ví dụ mật khẩu tối thiểu tám ký tự thành mười hai, là phải đi tìm sửa ở mọi nơi đã copy.

Chương hai: khai báo schema một lần duy nhất. Đây là sáu dòng thay cho năm mươi dòng vừa rồi. Cài bằng lệnh npm install zod. Sau đó khai báo schema như này: z.object, mỗi trường đúng một dòng. Tên là string, tối thiểu hai, tối đa năm mươi ký tự. Email là string dạng email. Tuổi là number, số nguyên, từ mười tám đến một trăm hai mươi. Mật khẩu tối thiểu tám ký tự, có chữ hoa và chữ số bằng regex. Sáu dòng khai báo — toàn bộ quy tắc của năm mươi dòng cũ nằm gọn ở đây, đọc một lượt là hiểu hết.

Chương ba: dùng schema để kiểm tra dữ liệu — parse và safeParse, hai cách, hai tình huống khác nhau. Cách một: parse. Dữ liệu đúng thì trả về data đã kiểm chứng, sai thì ném ra ZodError ngay — nên luôn bọc trong try catch, và err.issues liệt kê từng lỗi cụ thể để hiện lên form.

Cách hai: safeParse, không ném lỗi. Nó trả về object kết quả: success là true thì lấy result.data mà dùng, false thì đọc result.error.issues. Nhận dữ liệu từ form hay ây-pi-ai thì tao khuyên dùng safeParse — không bao giờ làm sập app vì một input xấu. Nhớ kĩ ba điểm này về safeParse: một, nó không bao giờ ném lỗi. Hai, lỗi trả về là danh sách issues, mỗi issue có path là trường nào sai và message là sai cái gì — map thẳng lên form được ngay. Ba, data qua được safeParse thì chắc chắn đúng kiểu, phía sau cứ yên tâm dùng.

Chương bốn: phần lời nhất của Zod — type TypeScript tự sinh từ schema, khỏi viết interface hai lần. Nhìn dòng khai báo type User bằng z.infer của userSchema. Zod tự suy ra type: name là string, email là string, age là number, password là string — đúng y hệt schema, không cần viết lại một cái interface nào nữa. Sau này thêm một trường vào schema, type User tự cập nhật theo. Một nguồn sự thật duy nhất cho cả kiểm tra lúc chạy lẫn kiểm tra kiểu lúc biên dịch.

Chương năm: mẹo hay, lỗi thường gặp — và quan trọng nhất, khi nào thì không nên dùng Zod. Bốn lỗi người mới hay dính nhất. Một: dùng parse ở biên nhận dữ liệu mà quên try catch — input xấu đầu tiên là app sập. Hai: để nguyên thông báo lỗi mặc định tiếng Anh cho người dùng Việt — hãy tùy biến message ngay trong schema. Ba: viết schema một nơi, interface một nơi khác — quay lại bệnh hai nguồn sự thật, cứ z.infer mà dùng. Bốn: tưởng validate qua Zod là xong phần bảo mật — Zod chỉ kiểm tra hình dạng dữ liệu, còn kiểm tra quyền và logic nghiệp vụ ở server vẫn phải làm riêng.

Chốt lại con số thật, đếm được trên màn hình: năm mươi dòng if else viết tay, giờ còn sáu dòng khai báo schema. Kèm theo miễn phí: danh sách lỗi chi tiết từng trường, và type TypeScript tự sinh. Đây là con số tao đã đếm từng dòng, không phóng đại. Lưu video này lại để ôn dần, và xem bản Short bốn mươi bảy giây trên kênh để nhớ nhanh con số năm mươi xuống sáu. Đăng ký kênh Lập trình là cuộc sống để xem tiếp các mẹo xóa code kiểu này. Hẹn gặp lại ở video sau.

---

## PART 2 — CHAPTERS & METADATA YOUTUBE

### Chapters

| Thời gian | Chương |
|---|---|
| 00:00 | Mở đầu — 50 dòng → 6 dòng |
| 00:10 | Chương 1: Vì sao validate bằng if-else lại đau? |
| 01:18 | Chương 2: Khai báo schema 1 lần với Zod |
| 01:46 | Chương 3: parse() vs safeParse() |
| 02:33 | Chương 4: z.infer — TypeScript type miễn phí |
| 03:01 | Chương 5: Lỗi thường gặp & khi nào KHÔNG dùng Zod |

### Mô tả đã đăng YouTube

```text
50 dòng if-else chỉ để validate 1 form đăng ký (tên, email, tuổi, mật khẩu) — video này thay bằng 6 dòng khai báo Zod schema, đếm thật từng dòng trên màn hình: validate form, parse() vs safeParse(), và z.infer để TypeScript tự sinh type.

▶️ Xem bản Short 47 giây: https://youtube.com/shorts/Ot2UqPZyF_I

⏱ Chương:
00:00 Mở đầu — 50 dòng → 6 dòng
00:10 Chương 1: Vì sao validate bằng if-else lại đau?
01:18 Chương 2: Khai báo schema 1 lần với Zod
01:46 Chương 3: parse() vs safeParse()
02:33 Chương 4: z.infer — TypeScript type miễn phí
03:01 Chương 5: Lỗi thường gặp & khi nào KHÔNG dùng Zod

🔗 Tài liệu Zod: https://zod.dev
📺 Xem trọn series "Xóa Code Thừa — Viết Ít, Làm Nhiều": https://www.youtube.com/playlist?list=PLKTnfAn_Wq6w

Lưu ý trung thực: con số 6 dòng là phần khai báo schema (cả file userSchema.ts là 8 dòng tính cả dòng import) — bản Short trước đây làm tròn là 5 dòng.
```
