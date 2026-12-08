## Bước 3a · Tìm case thật và viết Brief Case (22 phút)

Tìm case 10 phút, điền Brief Case cho **case 1** 12 phút.

### Tìm case (10 phút)

1. Tìm theo từ khóa của ngành, ví dụ `AI hiring bias lawsuit`, `AI tutor incident`, `symptom checker accuracy study`, `autonomous vehicle crash investigation`, `AI deepfake election`, hoặc từ khóa tiếng Việt tương ứng.
2. Tra thêm cơ sở dữ liệu sự cố AI: [OECD AI Incidents Monitor](https://oecd.ai/en/incidents), [AI Incident Database](https://incidentdatabase.ai/). Hai trang này dùng để **tìm** case; ở mục 6, ghi bài gốc mà trang đó dẫn tới.
3. Mở **nguồn gốc**: báo cáo chính thức, bản án, nghiên cứu, bài báo có dẫn chứng. Không dừng ở bài tổng hợp lại hay bài chỉ trích dẫn bài khác.
4. Giữ case nếu nguồn có đủ ba thứ:
   - tên tổ chức hoặc sản phẩm cụ thể và bối cảnh rõ;
   - một vấn đề liên quan tới rủi ro AI, đủ thông tin để phân tích tác hại;
   - **ít nhất một con số** liên quan tới rủi ro đó.

   Tính là case AI khi nguồn mô tả hệ thống AI hoặc thuật toán tham gia quyết định, hoặc một trong hai cơ sở dữ liệu trên đã xếp sự việc là sự cố AI. Nguồn không nói rõ hệ thống có dùng machine learning thì ghi điều đó ở mục 7, phần "Chưa có bằng chứng".

Hai bài báo kể cùng một sự kiện vẫn là **một** case. Case trong slide là ví dụ để học cách phân tích. Chỉ dùng lại khi case thuộc đúng ngành bạn chọn: Amazon lọc CV thuộc HR; Air Canada chatbot và xác thực khuôn mặt không thuộc ngành nào trong 6 ngành của đề. Dùng lại thì vẫn phải tự đọc nguồn gốc và tự viết phân tích.

Prompt gợi ý nếu dùng AI để tìm hướng (dán vào chat riêng):

```text
Tôi đang phân tích rủi ro AI trong ngành [ngành đã chọn].
Gợi ý 5 sự cố hoặc nghiên cứu có thật về rủi ro của hệ thống AI trong ngành này.
Với mỗi gợi ý, cho: tên tổ chức/sản phẩm, năm, chuyện gì xảy ra, và tên nguồn gốc (báo cáo, bản án, nghiên cứu hoặc tờ báo) để tôi tự tìm.
Nếu không chắc một sự cố có thật, nói rõ là không chắc. Không bịa đường dẫn.
```

AI có thể bịa cả case, con số lẫn đường dẫn: đúng kiểu lỗi "bịa thông tin" bạn đang học. Chỉ dùng gợi ý của AI làm **từ khóa**; mọi case, con số và link phải được bạn tự mở và đối chiếu trước khi đưa vào bài. Ghi vào `AI_SUPPORT_LOG.md`.

### Điền Brief Case: 7 mục (12 phút)

Điền phần **Brief Case** trong `ngay-22/3-case-1.md`.

| Mục | Cần ghi |
|---|---|
| 1. Tổ chức / sản phẩm AI | Tên tổ chức và tên sản phẩm |
| 2. Thời gian, địa điểm / bối cảnh | Thời điểm, nơi xảy ra và hoàn cảnh sử dụng |
| 3. AI được dùng để làm gì | Chức năng của hệ thống AI trong case |
| 4. Vấn đề hoặc sự kiện đáng chú ý | Điều gì đã xảy ra, hoặc nguy cơ nào được phân tích |
| 5. Số liệu có nguồn | Các con số cụ thể, **mỗi số liệu gắn với một nguồn** |
| 6. Nguồn | Tên bài, đơn vị đăng, ngày đăng, đường dẫn. Không có ngày đăng (bản án, trang cơ sở dữ liệu) thì ghi ngày ban hành, ngày cập nhật, hoặc `truy cập dd/mm/yyyy` |
| 7. Phân biệt bằng chứng và nhận định | **Đã xác nhận** (nguồn nói gì) · **Nhận định của tôi** · **Chưa có bằng chứng** |

Cách ghi một số liệu ở mục 5:

```text
<con số> <đo điều gì>, <phạm vi / thời gian> — <Tên bài>, <đơn vị đăng>, <ngày đăng>
```

Nhiều nguồn thì đánh số `[1]`, `[2]` ở mục 6 và gắn số đó sau từng con số ở mục 5.

Viết trong ô bảng: không gõ dấu `|` (GitHub hiểu là sang cột mới và cắt mất phần sau), không bấm Enter giữa ô. Cần xuống dòng thì gõ `<br>`, ví dụ `[1] … <br> [2] …`. Nguồn có paywall thì dán kèm câu trích chứa con số.

Soát lại trước khi sang Bước 3b:

- Con số có đúng là nguồn đó nói không, hay bạn nhớ từ chỗ khác?
- Con số đo **điều gì**? "52 triệu" là số người dùng, số bản ghi hay số tiền?
- Mục 4 là chuyện **đã xảy ra** hay **nguy cơ** mà nguồn phân tích? Ghi đúng loại.
- Mục 7 có ít nhất một điều **chưa có bằng chứng** chưa? Gần như case nào cũng có.

Tránh: chọn case không có con số nào rồi điền mục 5 bằng số không liên quan cho đủ; dùng nguồn không mở được.

Xong khi: `ngay-22/3-case-1.md` có tên case và đủ 7 mục Brief Case; mỗi con số ở mục 5 có nguồn.
