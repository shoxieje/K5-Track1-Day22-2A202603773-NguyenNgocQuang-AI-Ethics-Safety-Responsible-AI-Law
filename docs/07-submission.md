## Ở nhà · Case 2–3, AI log và nộp

### Case 2 và case 3

1. Tìm thêm 1–2 case **khác sự kiện** với case 1, trong **cùng ngành**.
2. Điền `ngay-22/4-case-2.md` (bắt buộc) và `ngay-22/5-case-3.md` (nếu làm), theo đúng [Bước 3a](04-brief-case.md) rồi [Bước 3b](05-harm-map.md).
3. Không làm case 3 thì xóa nội dung `5-case-3.md` và chỉ để dòng `Không làm case 3.` Case 3 không cộng điểm và không kéo điểm xuống, nhưng case 3 bịa vẫn bị trừ điểm nặng như case 1–2 (xem [RUBRIC](../RUBRIC.md)).
4. Đọc lại Snapshot ở `2-industry-snapshot.md`. Nếu case mới cho thấy đánh giá ban đầu sai, sửa và ghi lý do ngay trong ô đó.
5. Commit sau mỗi case.

### AI log

Ghi vào `ngay-22/AI_SUPPORT_LOG.md` việc AI làm, việc bạn làm, và bạn kiểm lại thế nào. Ví dụ:

| Việc | AI làm gì? | Bạn làm gì? | Đã kiểm lại và sửa thế nào? |
|---|---|---|---|
| Tìm case | Gợi ý 5 sự cố trong ngành y tế | Chọn 2, tự tìm nguồn gốc | 1 sự cố AI gợi ý không tìm thấy nguồn nào, bỏ |
| Giải thích thuật ngữ | Giải thích "disparate impact" | Đọc lại trong nguồn gốc | Khớp |
| Tóm tắt nguồn dài | Tóm tắt báo cáo 40 trang | Tự đọc lại mục có con số | AI ghi sai năm, sửa lại theo báo cáo |

Không dùng AI thì ghi một dòng `Không dùng AI trong bài này.` Không trừ điểm vì dùng AI. Chỉ trừ khi khai thiếu (một dòng "dùng ChatGPT" là khai thiếu), hoặc đưa số liệu, link AI gợi ý vào bài mà không kiểm.

### Cách nộp

Tên repo, cấu trúc thư mục và cách nộp link trên LMS: xem [SUBMISSION.md](../SUBMISSION.md).

### Tự soi và tiêu chí chấm

Câu hỏi tự soi và tiêu chí chấm nằm ở [RUBRIC.md](../RUBRIC.md). Chạy `python3 scripts/kiem_nop_bai.py` trước khi nộp.

## Gợi ý chia thời gian

| Phút (105) | Trên lịch slide | Việc |
|---|---|---|
| 0–3 | 02:15–02:18 | Giới thiệu phần thực hành |
| 3–15 | 02:18–02:30 | Bước 1–2 · Chọn ngành, Industry Risk Snapshot |
| 15–25 | 02:30–02:40 | Bước 3a · Tìm case |
| 25–37 | 02:40–02:52 | Bước 3a · Brief Case case 1 |
| 37–52 | 02:52–03:07 | Bước 3b · Harm Map case 1 |
| 52–55 | 03:07–03:10 | Tự kiểm, commit |
| 55–67 | 03:10–03:22 | Bài tập 2 · Mỗi người chia sẻ case, cả bàn điền phần A |
| 67–82 | 03:22–03:37 | Bài tập 2 · Thảo luận bốn câu hỏi, chốt phần B |
| 82–92 | 03:37–03:47 | Bài tập 2 · 2–3 bàn trình bày |
| 92–95 | 03:47–03:50 | Giảng viên chốt |
| 95–105 | 03:50–04:00 | Tổng kết buổi học |


## Mang về sau khóa học

Brief Case và Harm Map ở mức case là bước "nhận diện" (Map) trong NIST AI RMF. Với sản phẩm của nhóm, bạn đi tiếp ba bước lab này cố ý chưa làm:

- **Risk register:** viết mỗi dòng harm map thành câu "Nếu [nguyên nhân], thì [sự kiện], dẫn đến [tác động]", chấm L × I, gán người phụ trách và bằng chứng (slide trang 30).
- **Phân loại theo luật:** xác định mức rủi ro theo Luật AI Việt Nam và EU AI Act, có lập luận (slide trang 33–35).
- **Compliance Action Plan:** khoảng thiếu, việc cần làm, người phụ trách, hạn chót, bằng chứng (slide trang 39).

| Artifact | Dùng để |
|---|---|
| Industry Risk Snapshot | Biết trước ngành mình đang ở mức rủi ro nào, cần con người kiểm ở đâu |
| Brief Case | Học từ sự cố có thật, không từ tình huống tưởng tượng |
| Harm Map Worksheet | Biết lỗi kiểu gì, ở lớp nào, hại ai, nặng đến đâu, và còn thiếu dữ liệu gì |
| Bảng tổng hợp của bàn | Thấy pattern lặp lại giữa các ngành để ưu tiên guardrail |
