# Ví dụ mẫu · Case Amazon (HR / tuyển dụng)

Ví dụ từ slide trang 44–45, để thấy định dạng và mức độ cẩn thận cần có. Phần in nghiêng ghi *(repo thêm)* không có trên slide; repo thêm vào để ví dụ đạt đủ tiêu chí ở [RUBRIC](../RUBRIC.md). Đây là ví dụ để đối chiếu cấu trúc, không phải đáp án để sao chép. Nếu bạn chọn ngành HR và dùng lại case này, bạn vẫn phải tự mở nguồn gốc và tự viết phân tích của mình.

## Brief Case

| Mục | Ví dụ |
|---|---|
| 1. Tổ chức / sản phẩm AI | Amazon · công cụ chấm CV nội bộ |
| 2. Thời gian, địa điểm / bối cảnh | Bắt đầu 2014, nhóm dự án giải tán khoảng đầu 2017 · Mỹ · thử nghiệm trong tuyển dụng |
| 3. AI được dùng để làm gì | Chấm CV từ 1 đến 5 sao để xếp hạng ứng viên |
| 4. Vấn đề hoặc sự kiện đáng chú ý | Model hạ điểm CV có chữ "women's" và CV của người tốt nghiệp hai trường nữ sinh; dự án bị dừng |
| 5. Số liệu có nguồn | Model học từ CV nộp vào công ty trong 10 năm, phần lớn là của nam (Reuters) |
| 6. Nguồn | Reuters · "Amazon scraps secret AI recruiting tool that showed bias against women" · 10/10/2018 · https://www.reuters.com/article/us-amazon-com-jobs-automation-insight-idUSKCN1MK08G |
| 7. Phân biệt bằng chứng và nhận định | **Đã xác nhận** (nguồn tin của Reuters): model hạ điểm "women's". *(repo thêm)* **Nhận định của tôi:** nếu công cụ được dùng rộng mà không ai kiểm kết quả theo giới, recruiter sẽ nhận danh sách đã lệch mà không biết; đây là suy luận, nguồn không nói công cụ từng được dùng như vậy. **Chưa có bằng chứng:** ứng viên cụ thể nào bị loại vì công cụ; theo Reuters, recruiter có xem gợi ý nhưng không chỉ dựa vào xếp hạng. |

## Harm Map Worksheet

| Trường | Ví dụ |
|---|---|
| 1. High risk moment | CV được AI chấm sao trước khi recruiter xem |
| 2. Stakeholder bị ảnh hưởng | Ứng viên nữ; recruiter; Amazon |
| 3. Failure mode | Thiên lệch (bias / fairness) — có căn cứ: model hạ điểm "women's" |
| 4. Layer bắt đầu lỗi | Model và dữ liệu huấn luyện (giả thuyết, dựa trên mô tả của Reuters) |
| 5. Harm xảy ra là gì? | Ứng viên nữ: bị xếp hạng thấp hơn, có thể mất cơ hội phỏng vấn (nguy cơ; nguồn không xác nhận ai bị loại). *(repo thêm)* Recruiter: dựa vào danh sách đã lệch mà không biết (nguy cơ). Amazon: rủi ro pháp lý và uy tín (nguy cơ) |
| 6. Harm lens | Opportunity loss · Dignity loss |
| 7. Severity | Cao: Reuters mô tả model hạ điểm CV có chữ "women's", tức chạm tới cơ hội việc làm |
| 8. Scale | Chưa đủ dữ liệu để đánh giá |
| 9. Probability | Chưa đủ dữ liệu để đánh giá |
| 10. Frequency | Chưa đủ dữ liệu để đánh giá |
| 11. Vì sao? | Nguồn mô tả rõ kiểu thiên lệch nhưng không công bố số ứng viên đã được chấm hay bị ảnh hưởng |

## Điều đáng học từ ví dụ

- **Ba dòng "Chưa đủ dữ liệu để đánh giá" là câu trả lời đúng**, không phải bài làm thiếu. Reuters không công bố số ứng viên bị ảnh hưởng, nên không ai chấm được Scale.
- **Layer ghi rõ là giả thuyết.** Amazon không công bố kiến trúc; "model và dữ liệu huấn luyện" là suy luận từ mô tả của nguồn.
- **Harm tính cả bên không dùng sản phẩm.** Ứng viên không phải người dùng công cụ, nhưng là người chịu hại chính. Mỗi bên ở trường 2 đều có harm riêng ở trường 5, ghi rõ đã xảy ra hay nguy cơ.
- **Severity dẫn về câu trong nguồn**, không chỉ ghi nhãn "Cao".
- **Mục 7 có đủ ba phần.** Nhận định là phần của bạn: viết bằng suy luận của mình và nói rõ đó là suy luận. Chép nguyên văn nhận định ở đây vào bài thì phần đó không được điểm.
- **"Phần lớn là của nam" là số liệu định tính.** Nếu tìm được nguồn có con số cụ thể hơn, ghi con số đó kèm nguồn.
