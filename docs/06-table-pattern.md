## Bài tập 2 · Theo bàn: tìm pattern chung (40 phút)

Hiểu. Mỗi người chỉ thấy một ngành. Ghép case của cả bàn lại mới thấy lỗi nào lặp lại giữa các ngành, ngành nào cần con người kiểm tra chặt hơn. Sản phẩm là **một** bảng tổng hợp ngắn của cả bàn, gồm hai phần: **A** tổng hợp theo ngành, **B** kết luận bốn câu hỏi rút ra từ phần A. **Mỗi người** chép cả hai phần vào `ngay-22/6-bang-tong-hop-ban.md` của mình.

| Phút | Việc |
|---|---|
| 12 | Lần lượt mỗi người chia sẻ ngành và case đã làm: chuyện gì xảy ra, failure mode, layer, harm. Khoảng 2 phút một người. Cả bàn điền phần A trong lúc nghe |
| 15 | Cả bàn nhìn phần A, thảo luận bốn câu hỏi, chốt phần B |
| 10 | 2–3 bàn trình bày |
| 3 | Giảng viên chốt |

### Phần A · Tổng hợp theo ngành (điền trong 12 phút chia sẻ)

Mỗi ngành trong bàn một dòng; hai người cùng ngành thì gộp chung một dòng. Mọi ô chép từ bài cá nhân của người mang ngành đó, không cần nghĩ thêm:

| Ngành | Mức độ high stakes | Harm hay lặp lại | Layer hay bắt đầu lỗi | Human in the loop hoặc guardrail |
|---|---|---|---|---|
| README, mục 1 | Snapshot dòng 2 | Harm lens trong case đã làm | Harm Map trường 4; là giả thuyết thì ghi "giả thuyết" | Snapshot dòng 4 |

Trên lớp mỗi người mới có case 1, nên phần A chốt theo case 1. Làm thêm case 2–3 ở nhà thì không cần sửa phần A.

### Phần B · Bốn câu hỏi cần chốt (15 phút thảo luận)

Trả lời từ phần A: so cột high stakes, đếm cột harm và cột layer, so cột human in the loop.

| Câu hỏi | Kết luận của bàn | Case dẫn chứng |
|---|---|---|
| Ngành nào high stakes hơn? | | |
| Harm nào hay lặp lại? | | |
| Layer nào hay bắt đầu lỗi? | | |
| Ngành nào cần human-in-the-loop hoặc guardrail chặt hơn? | | |

Cột **Case dẫn chứng** ghi tên case và người mang case, ví dụ `Amazon lọc CV (An — HR)`.

Gợi ý khi thảo luận:

- **High stakes:** so cột high stakes ở phần A, rồi đọc lý do ở dòng 2 Snapshot của từng người. Lý do của ai thuyết phục hơn, vì sao?
- **Harm lặp lại:** đếm harm lens ở cột harm của phần A. Lens nào xuất hiện ở nhiều ngành?
- **Layer:** đếm riêng layer **có căn cứ** và layer chỉ là **giả thuyết**. Nếu hầu hết là giả thuyết, kết luận của bàn cũng chỉ là giả thuyết; ghi đúng mức độ chắc chắn.
- **Human-in-the-loop:** so cột cuối của phần A, đối chiếu trường "Harm xảy ra là gì?" trong case. Ở đâu sai một lần là khó sửa lại?

Một kết luận không có case dẫn chứng là ý kiến, chưa phải pattern. Nếu bàn không thống nhất, ghi cả hai quan điểm và case của từng quan điểm.

### Câu hỏi khép buổi (slide trang 51)

> Với sản phẩm của nhóm bạn: quy luật do ai đặt, ai được dừng hệ thống, và bằng chứng nằm ở đâu?

Không cần nộp câu trả lời; mang câu hỏi này về sản phẩm của nhóm dự án.

Xong khi: `ngay-22/6-bang-tong-hop-ban.md` có số bàn, thành viên và ngành của từng người; phần A có một dòng đủ 5 cột cho mỗi ngành trong bàn; phần B có kết luận cho cả 4 câu hỏi, mỗi kết luận có ít nhất một case dẫn chứng.
