# 4 · Case study 2 — Kiểm định độc lập cho thấy Epic Sepsis Model bỏ sót 67% ca nhiễm trùng huyết

> Brief Case theo [Bước 3a](../docs/04-brief-case.md), rồi Harm Map Worksheet theo [Bước 3b](../docs/05-harm-map.md). Cùng ngành với case 1, khác sự kiện.

## Brief Case

| Mục | Nội dung |
|---|---|
| 1. Tổ chức / sản phẩm AI | Epic Systems · Hệ thống dự đoán nhiễm trùng huyết Epic Sepsis Model (ESM) trong hồ sơ bệnh án điện tử |
| 2. Thời gian, địa điểm / bối cảnh | Dữ liệu 06/12/2018–20/10/2019, công bố 21/06/2021 · Mỹ (bệnh viện Michigan Medicine) · Kiểm định độc lập mô hình đang dùng tại hàng trăm bệnh viện ở Mỹ [1] |
| 3. AI được dùng để làm gì | Tính điểm nguy cơ mỗi 15 phút từ hồ sơ bệnh án để cảnh báo sớm bác sĩ, điều dưỡng khi bệnh nhân nằm viện có nguy cơ nhiễm trùng huyết [1] |
| 4. Vấn đề hoặc sự kiện đáng chú ý | **Đã xảy ra (qua kiểm định độc lập):** Mô hình hoạt động kém hơn nhiều so với công bố nội bộ của nhà cung cấp: bỏ sót 67% ca nhiễm trùng huyết thật, đồng thời đạt ngưỡng cảnh báo trên 18% lượt nhập viện với đa số là cảnh báo giả [1] |
| 5. Số liệu có nguồn | `38.455` lượt nhập viện của `27.697` bệnh nhân trưởng thành tại Michigan Medicine, gồm `2.552` ca nhiễm trùng huyết (`7%`) [1] <br> Bỏ sót `1.709 / 2.552` ca nhiễm trùng huyết (`67%`) ở ngưỡng cảnh báo từ 6 điểm trở lên (phát hiện đúng `33%`) [1] <br> Đạt ngưỡng cảnh báo (≥6 điểm) ở `6.971 / 38.455` lượt nhập viện (`18%`), nhưng chỉ `12%` là ca thật (tương đương `88%` cảnh báo giả) — ước tính phải kiểm tra `8` bệnh nhân bị báo động mới có `1` ca mắc bệnh [1] <br> Chỉ số phân biệt nguy cơ (AUC) thực tế đạt `0,63` (thang 0,5–1,0), thấp hơn mức `0,76–0,83` Epic công bố nội bộ [1] <br> Trong `2.552` ca nhiễm trùng huyết, chỉ có `183` ca (`7%`) đạt ngưỡng điểm ≥6 ở nhóm chưa nhận kháng sinh kịp trong 3 giờ theo chăm sóc thường quy (cho thấy lợi ích bổ sung tiềm năng của mô hình thấp) [1] |
| 6. Nguồn | [1] External Validation of a Widely Implemented Proprietary Sepsis Prediction Model in Hospitalized Patients · Andrew Wong và cộng sự, JAMA Internal Medicine (PubMed Central / NIH) · 21/06/2021 · https://pmc.ncbi.nlm.nih.gov/articles/PMC8218233/ |
| 7. Phân biệt bằng chứng và nhận định | **Đã xác nhận** [1]: Trên 38.455 lượt nhập viện (đánh giá hồi cứu, loại trừ nhóm đủ điều kiện nhận cảnh báo trực tiếp), ESM chỉ đạt chỉ số phân biệt nguy cơ (AUC) 0,63 (so với 0,76–0,83 nội bộ), bỏ sót 67% ca nhiễm trùng huyết và đạt ngưỡng báo động trên 18% lượt nhập viện (chỉ 12% là ca thật). <br> **Nhận định của tôi:** Dùng mô hình chưa qua kiểm định độc lập dễ tạo rủi ro kép: tin vào hệ thống thì bỏ lỡ ca bệnh nặng, còn nhận quá nhiều báo động giả khiến bác sĩ mệt mỏi và dễ bỏ qua cả cảnh báo thật (suy luận cá nhân). <br> **Chưa có bằng chứng:** Số ca tử vong trực tiếp do lỗi của ESM, hiệu năng cụ thể tại hàng trăm bệnh viện khác, và dữ liệu huấn luyện gốc do mô hình là độc quyền. |

## Harm Map Worksheet

| Trường | Phân tích của tôi |
|---|---|
| 1. High risk moment | Khi ESM tính điểm mỗi 15 phút và phát (hoặc không phát) cảnh báo nhiễm trùng huyết để bác sĩ, điều dưỡng quyết định thăm khám và dùng kháng sinh [1] |
| 2. Stakeholder bị ảnh hưởng | Bệnh nhân nằm viện (không trực tiếp dùng phần mềm); gia đình bệnh nhân; bác sĩ, điều dưỡng; bệnh viện và Epic Systems |
| 3. Failure mode | **Tin AI quá mức (Over reliance)** — có căn cứ [1]: triển khai rộng ở hàng trăm bệnh viện dựa trên số liệu nội bộ chưa kiểm định độc lập. <br> **Không chuyển người / cảnh báo kém hiệu quả (Escalation failure)** — có căn cứ [1]: bỏ sót 67% ca nhiễm trùng huyết và chỉ 12% cảnh báo là ca thật (tương đương 88% cảnh báo giả) |
| 4. Layer bắt đầu lỗi | **Model** — có căn cứ [1]: nghiên cứu xác định chỉ số phân biệt nguy cơ (AUC) của mô hình ESM thấp trên dữ liệu thực tế (0,63 so với 0,76–0,83). <br> **Giao diện (UX) và ngưỡng cảnh báo** — giả thuyết dựa trên [1]: mô hình tính điểm mỗi 15 phút và đạt ngưỡng cảnh báo ở 18% lượt nhập viện, dễ tạo gánh nặng quá tải cảnh báo khi vận hành thực tế |
| 5. Harm xảy ra là gì? | Kết quả kiểm định **đã xác nhận** mô hình bỏ sót 67% ca nhiễm trùng huyết và đạt ngưỡng báo động trên 18% lượt nhập viện với chỉ 12% là ca thật [1]. Khi triển khai thực tế tại hàng trăm bệnh viện: Bệnh nhân: **nguy cơ** chậm chẩn đoán, chậm dùng kháng sinh và biến chứng/tử vong do tỷ lệ bỏ sót cao [1]. Bác sĩ/điều dưỡng: **nguy cơ** quá tải cảnh báo (ước tính phải kiểm tra 8 ca mới có 1 ca thật) [1], làm giảm thời gian chăm sóc ca khác. Gia đình: **nguy cơ** tổn thương tinh thần và chi phí điều trị. Bệnh viện/Epic: **nguy cơ** mất uy tín và pháp lý |
| 6. Harm lens | Injury · Opportunity loss |
| 7. Severity | **Nghiêm trọng:** nhiễm trùng huyết đe dọa trực tiếp tính mạng và cần kháng sinh kịp thời, nhưng mô hình bỏ sót tới 67% ca bệnh [1] |
| 8. Scale | **Rộng:** đo trực tiếp trên 38.455 lượt nhập viện (27.697 bệnh nhân) tại Michigan Medicine và đang triển khai ở hàng trăm bệnh viện khắp nước Mỹ [1] |
| 9. Probability | **Cao:** tỷ lệ bỏ sót là 67% (1.709/2.552 ca) và chỉ 12% cảnh báo là ca thật (tương đương 88% cảnh báo giả) [1] |
| 10. Frequency | **Thường xuyên:** tính điểm mỗi 15 phút, đạt ngưỡng cảnh báo ở 6.971 lượt nhập viện (18% toàn viện) trong hơn 10 tháng [1] |
| 11. Vì sao? | Cả 4 trường đều có số liệu trực tiếp từ nghiên cứu kiểm định trên 38.455 lượt nhập viện [1] (bệnh đe dọa tính mạng, quy mô hàng trăm bệnh viện, bỏ sót 67%, đạt ngưỡng cảnh báo ở 18% lượt nhập viện). Riêng số ca tử vong trực tiếp do lỗi mô hình thì nguồn [1] chưa có số liệu |
