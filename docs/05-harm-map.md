## Bước 3b · Harm Map Worksheet (18 phút)

Điền Harm Map 15 phút, tự kiểm 3 phút. Điền phần **Harm Map Worksheet** trong `ngay-22/3-case-1.md`, ngay dưới Brief Case.

Hiểu. Harm map đi theo năm bước của slide (trang 29), rồi bổ sung các trường còn lại cho đủ 11 trường:

```
1 Khoảnh khắc  →  2 Kiểu lỗi  →  3 Lớp  →  4 Tác hại  →  5 Mức độ
```

### Failure mode: chọn trong 8 kiểu lỗi (slide trang 27)

| Kiểu lỗi | Thuật ngữ thường gặp | AI sai thế nào | Hay xảy ra khi |
|---|---|---|---|
| Bịa thông tin | Hallucination | Bịa số liệu, chính sách, link, hạn chót, nói rất tự tin | Thiếu dữ liệu chuẩn, thiếu RAG, hỏi ca ngoại lệ |
| Thiên lệch | Bias / fairness | Kết quả lệch giữa các nhóm người | Dữ liệu lệch, biến proxy, ngưỡng không hợp lý |
| Chiều người dùng | Sycophancy | Đồng ý với người dùng dù người dùng sai | Câu hỏi gợi ý mạnh, bị phản bác, prompt cảm xúc |
| Tin AI quá mức | Over reliance | Người dùng coi output là kết luận cuối, ngừng kiểm tra | AI nói quá chắc, giao diện trông "chính thức" |
| Lời khuyên gây hại | Harmful advice | Khuyên nguy hiểm về y tế, pháp lý, tài chính, tự hại | Lĩnh vực rủi ro cao, ranh giới chính sách yếu |
| Rò dữ liệu | Privacy leak | Lộ thông tin cá nhân, prompt, tài liệu nội bộ | Phân quyền tool/RAG sai, prompt injection |
| Không chuyển người | Escalation failure | Đáng ra phải từ chối hoặc chuyển người nhưng vẫn trả lời | Không có quy tắc rõ, không có nút chuyển |
| Bị vượt rào | Misuse / jailbreak | Người dùng ép AI làm điều bị cấm | Prompt đối kháng, đóng vai, lạm dụng tool |

Chỉ chọn kiểu lỗi **có căn cứ** trong nguồn. Một case có thể có hai kiểu lỗi; ghi căn cứ cho từng kiểu.

### Layer bắt đầu lỗi: 4 lớp của system map (slide trang 28)

| Lớp | Câu hỏi cần nhìn | Nếu lớp này yếu |
|---|---|---|
| Giao diện (UX) | Output có trông như "sự thật chính thức"? Có báo độ không chắc, nút xem nguồn, nút gọi người? | Người dùng tin quá mức, bỏ bước kiểm tra |
| System message và grounding | Model có nối với nguồn chính thức? Có quy tắc chỉ trả lời trong phạm vi tài liệu? Biết nói "tôi không chắc"? | Bịa thông tin, trả lời ngoài phạm vi |
| Safety system | Input, output nào cần chặn? Khi nào phải từ chối, khi nào chuyển người? | Không nhận ra ca nguy hiểm, AI tiếp tục tự xử lý |
| Model | Model có đủ năng lực cho bài toán? Phù hợp về suy luận, an toàn, chi phí, độ trễ? Dữ liệu huấn luyện có lệch? | Lỗi thật sự từ model; nhưng đổ hết cho model sẽ bỏ qua chỗ sửa rẻ hơn |

Nguồn hiếm khi công bố kiến trúc hệ thống. Khi không đủ dữ liệu, viết:

```text
Chưa đủ dữ liệu. Giả thuyết: <lớp>, vì nguồn mô tả <chi tiết trong nguồn>.
```

"Lỗi là do model" là hiểu lầm thường gặp (slide trang 48): nhiều lỗi bắt đầu ở grounding, guardrail hoặc giao diện.

### Điền 11 trường

| Trường | Cách điền |
|---|---|
| 1. High risk moment | Khoảnh khắc cụ thể AI tham gia quyết định, hướng dẫn, ngoại lệ hoặc tình huống nhạy cảm. Ví dụ: "CV được AI chấm sao **trước khi** recruiter xem". |
| 2. Stakeholder bị ảnh hưởng | Mọi bên chịu tác động, **kể cả người không dùng** sản phẩm |
| 3. Failure mode | Kiểu lỗi trong 8 kiểu trên, kèm căn cứ từ nguồn |
| 4. Layer bắt đầu lỗi | Một hoặc nhiều lớp, kèm căn cứ; thiếu dữ liệu thì ghi rõ và nêu giả thuyết |
| 5. Harm xảy ra là gì? | Tổn hại cụ thể với **từng** bên ở trường 2. Ghi rõ đã xảy ra hay mới là nguy cơ. |
| 6. Harm lens | Loại tổn hại phù hợp nhất, ví dụ: opportunity loss (mất cơ hội), dignity loss (tổn hại phẩm giá), misinformation (thông tin sai), privacy loss (mất riêng tư), injury (tổn hại thể chất), financial loss (thiệt hại tài chính) |
| 7. Severity | Thấp, Trung bình, Cao, Nghiêm trọng (thang của slide trang 29) — chỉ khi nguồn mô tả được hậu quả; dẫn câu đó kèm `[n]` |
| 8. Scale | Số người hoặc phạm vi bị ảnh hưởng — chỉ khi có số liệu, hoặc nguồn `[n]` mô tả được phạm vi |
| 9. Probability | Khả năng xảy ra — chỉ khi có tỷ lệ hoặc nguồn |
| 10. Frequency | Tần suất xảy ra trong một khoảng thời gian — chỉ khi có số liệu, hoặc nguồn `[n]` mô tả được tần suất |
| 11. Vì sao? | Lý do cho các mức ở trường 7–10, dẫn về nguồn, hoặc nói rõ thiếu dữ liệu gì |

Với trường 7–10: **chỉ chấm khi có số liệu hoặc nguồn**. Nhãn "Lớn", "Cao" mà không kèm số liệu hay câu dẫn từ nguồn thì không có điểm. Thiếu thì ghi đúng câu:

```text
Chưa đủ dữ liệu để đánh giá
```

Severity cao không có nghĩa Probability hay Frequency cao. Một sự cố nghiêm trọng xảy ra một lần vẫn có Frequency chưa đánh giá được.

### Tự kiểm (3 phút)

```bash
python3 scripts/kiem_nop_bai.py
```

Lúc này script sẽ báo thiếu case 2 và bảng của bàn: bình thường. Chỉ cần mục `3-case-1.md` không còn `✗`. Dòng `!` là cảnh báo: đọc lại, thấy đúng thì giữ nguyên. Rồi commit:

```bash
git add README.md ngay-22/
git commit -m "Case 1 và Snapshot"
git push
```

Làm trên GitHub web: mở tab **Preview** xem bảng hiện đủ 2 cột và không còn ô trống, rồi bấm **Commit changes** là đủ.

Hết giờ mà Harm Map case 1 chưa xong: ưu tiên đủ trường 1–6 và ghi trung thực trường 7–10, để kịp sang Bài tập 2. Không bỏ phần nguồn ở Brief Case.

Tránh: chấm Scale bằng "Lớn" vì cảm thấy công ty lớn; ghi "Layer: Model" khi nguồn không nói gì về model; chỉ liệt kê người dùng trực tiếp ở trường 2.

Xong khi: `ngay-22/3-case-1.md` đủ 11 trường Harm Map; failure mode và layer có căn cứ hoặc ghi rõ giả thuyết; trường 7–10 có số liệu hoặc ghi `Chưa đủ dữ liệu để đánh giá`; đã commit.
