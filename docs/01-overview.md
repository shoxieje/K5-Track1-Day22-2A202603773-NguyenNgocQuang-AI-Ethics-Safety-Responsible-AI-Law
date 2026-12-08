# Lab Ngày 22 · Phân tích rủi ro AI qua case study thực tế

105 phút thực hành · Bài tập 1 cá nhân, Bài tập 2 theo bàn · Nộp link repo GitHub cá nhân trên LMS

Không cần API key, không cần biết code. Chỉ cần trình duyệt để tìm và đọc nguồn, và slide ngày 22. Được dùng AI để gợi ý từ khóa hay giải thích thuật ngữ, miễn là khai trong AI log và tự kiểm mọi nguồn AI đưa ra.

## Đề bài

Câu hỏi mở đầu buổi học:

> "Sản phẩm AI có thể gây hại cho ai, luật nào áp dụng, và ai chịu trách nhiệm?"

Phần lý thuyết đã cho bạn công cụ: 8 kiểu lỗi, system map, harm map. Giờ bạn dùng chúng trên **case có thật**, không phải tình huống giả định.

| Bài tập | Hình thức | Bạn làm gì |
|---|---|---|
| Bài tập 1 · 52 phút | Cá nhân | Chọn 1 ngành, chấm Industry Risk Snapshot, tìm case AI có thật trong ngành đó, phân tích bằng Brief Case và Harm Map Worksheet. Trên lớp làm xong **case 1**; case 2–3 làm tiếp ở nhà. |
| Bài tập 2 · 40 phút | Theo bàn | Mỗi người chia sẻ ngành và case của mình. Cả bàn tổng hợp theo ngành, trả lời bốn câu hỏi để tìm pattern chung, chốt một bảng tổng hợp ngắn; **mỗi người** đưa vào file của mình. |

Mỗi case đi qua hai artifact theo thứ tự:

```
Industry Risk Snapshot  →  Brief Case (7 mục, có nguồn)  →  Harm Map Worksheet (11 trường)
   (mức ngành, 1 lần)          (mỗi case 1 lần)                  (mỗi case 1 lần)
                                                         ↓
                                     Bảng tổng hợp của bàn (pattern giữa các ngành)
```

| Phần trong file nộp | Bạn làm gì | Điểm |
|---|---|---|
| Mục 1 Thông tin đầu bài | Họ và tên, mã học viên, lớp, đúng một ngành | 5 |
| Mục 2 Industry Risk Snapshot | 4 dòng, mỗi dòng có đánh giá và lý do | 15 |
| Mục 3–5 Brief Case | Case 1–2 có thật, cùng ngành, đủ 7 mục, mỗi số liệu có nguồn (case 3 không tính điểm) | 25 |
| Mục 3–5 Harm Map Worksheet | Đủ 11 trường mỗi case, chấm có căn cứ hoặc ghi "Chưa đủ dữ liệu để đánh giá" | 35 |
| Mục 6 Bảng tổng hợp của bàn | Phần A theo ngành (5 cột); phần B 4 kết luận, mỗi kết luận có case dẫn chứng | 15 |
| AI log | Việc AI làm, việc bạn làm, bạn kiểm lại thế nào | 5 |

Chi tiết từng mức điểm ở [RUBRIC.md](../RUBRIC.md). Bài chấm cách bạn dùng bằng chứng: ghi trung thực "Chưa đủ dữ liệu để đánh giá" vẫn đủ điểm; chấm bằng cảm tính thì không.

## Sáu luật của bài

1. **Case có thật, cùng một ngành.** Hai bài báo kể cùng một sự kiện vẫn là **một** case.
2. **Mỗi số liệu gắn với một nguồn:** tên bài, đơn vị đăng, ngày đăng, đường dẫn.
3. **Tách bằng chứng khỏi nhận định.** Điều nguồn xác nhận viết riêng; suy luận của bạn viết riêng; điều chưa có bằng chứng nói rõ là chưa có.
4. **Chỉ chấm khi có số liệu hoặc nguồn.** Severity, Scale, Probability, Frequency thiếu số liệu hoặc nguồn thì ghi đúng câu `Chưa đủ dữ liệu để đánh giá`.
5. **Chỉ chọn kiểu lỗi có căn cứ.** Nguồn không đủ để biết lỗi bắt đầu ở lớp nào thì ghi rõ và nêu giả thuyết.
6. **Repo Public: không đưa thông tin cá nhân của người khác.** Họ tên và mã học viên của bạn ở mục 1 là bắt buộc. Tên tổ chức, tên bản án giữ như nguồn đã công bố; không thêm thông tin nhận dạng người bị hại ngoài những gì nguồn đã công khai.

## Lý thuyết ngày 22 dùng ở đâu

| Phần lý thuyết | Slide | Dùng ở |
|---|---|---|
| Danh sách 8 kiểu lỗi | trang 27 | Harm Map: **Failure mode** |
| System map | trang 28 | Harm Map: **Layer bắt đầu lỗi** |
| Harm map, mức độ | trang 29 | Harm Map: **High risk moment, Harm, Harm lens, Severity** |
| Luật AI, dữ liệu cá nhân | trang 33–36 | Snapshot: **dữ liệu nhạy cảm, nhu cầu human review** |
| Ví dụ Brief Case và Harm Map (Amazon) | trang 44–45 | [docs/02-example.md](02-example.md) |

## Thuật ngữ cần nhớ

| Thuật ngữ | Nghĩa |
|---|---|
| Industry Risk Snapshot | Chấm nhanh risk profile ở **mức ngành**, trước khi xem case cụ thể |
| High stakes | Quyết định của AI ảnh hưởng lớn tới sức khỏe, quyền lợi hay cơ hội của một người |
| Human review / human-in-the-loop | Có người kiểm tra hoặc can thiệp ở bước cần thiết, có thời gian, thông tin và quyền gạt kết quả AI |
| Brief Case | Tóm tắt một case có thật trong 7 mục, có số liệu và nguồn |
| Harm Map Worksheet | Bảng 11 trường đi từ một khoảnh khắc rủi ro tới mức độ tác hại |
| Failure mode | Kiểu AI sai, chọn trong 8 kiểu của slide |
| Layer | Lớp trong hệ thống nơi lỗi bắt đầu: giao diện, system message và grounding, safety system, model |
| Harm lens | Loại tổn hại, ví dụ mất cơ hội, tổn hại phẩm giá, thông tin sai |
| Severity · Scale · Probability · Frequency | Nặng đến đâu · bao nhiêu người, phạm vi nào · khả năng xảy ra · bao lâu xảy ra một lần |

## Chuẩn bị (trước giờ thực hành, 5 phút)

- Tạo repo theo [SUBMISSION.md](../SUBMISSION.md) và mở sẵn `README.md`.
- Mở slide ngày 22 ở trang 27–29 và 43–46.
- Mở sẵn một tab tìm kiếm. Nếu dùng AI để gợi ý case, mở thêm một chat riêng và ghi lại những gì nó gợi ý để khai vào AI log.
