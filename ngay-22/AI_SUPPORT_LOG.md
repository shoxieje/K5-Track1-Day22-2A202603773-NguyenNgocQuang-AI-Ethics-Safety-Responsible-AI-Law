# Nhật ký hỗ trợ AI

Ghi rõ việc AI làm, bạn làm và bạn đã kiểm lại thế nào. Không dùng AI thì thay bảng bằng dòng `Không dùng AI trong bài này.` Xem [hướng dẫn](../docs/07-submission.md#ai-log).

| Việc | AI làm gì? | Bạn làm gì? | Đã kiểm lại và sửa thế nào? |
|---|---|---|---|
| Tìm 2 case ngành Y tế | Gợi ý các sự cố và nghiên cứu công khai trong ngành y tế | Chọn 2 case khác sự kiện, có nguồn mở không tường phí: chatbot Tessa (NEDA) và nghiên cứu Epic Sepsis Model | Mở trực tiếp từng link gốc (The Guardian, PubMed Central/NIH) để kiểm tra; bỏ link NPR bị lỗi 403 |
| Trích và đối chiếu số liệu | Tóm tắt bài gốc và biên tập lại bằng tiếng Việt gọn, dễ hiểu | Đối chiếu từng con số trực tiếp trên bài gốc trước khi đưa vào Brief Case | Khớp 100% số liệu gốc; làm rõ chỉ số phân biệt nguy cơ (AUC), tỷ lệ 88% suy ra từ 12% ca thật, và sửa lại diễn đạt nhóm 183 ca / quá tải cảnh báo ở Case 2 theo đúng thiết kế đánh giá hồi cứu của PMC8218233 |
| Rà soát RUBRIC và hình thức | Kiểm tra đủ 4 dòng Snapshot, 7 mục Brief Case, 11 trường Harm Map, bảng tổng hợp của bàn và đối chiếu 8 câu tự soi | Tự kiểm lại phần phân biệt bằng chứng/nhận định, tách rõ đã xác nhận vs. nguy cơ, ghi `Chưa đủ dữ liệu để đánh giá` cho 3 trường thiếu dữ liệu ở Case 1 và chạy `kiem_nop_bai.py` | Script báo `Sẵn sàng nộp` (0 lỗi), đã bổ sung ghi chú về machine learning ở Case 1 và rút gọn câu chữ cho súc tích |
