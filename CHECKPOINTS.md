# Các chặng và điểm tự kiểm · Ngày 22

Mỗi chặng có một điểm kiểm tra. Chưa qua thì gọi giảng viên trước khi sang chặng sau. Script chỉ dùng thư viện chuẩn Python 3.9+; trên Windows dùng `py` thay `python3` và chạy `$env:PYTHONUTF8 = "1"` trước.

| Giờ | Chặng | Ra được | Điểm kiểm tra |
|---|---|---|---|
| Trước buổi | Chuẩn bị | Repo của bạn đã tạo và clone | `python3 check_setup.py` in `Sẵn sàng` |
| 0:03–0:15 | [Bước 1–2 · Ngành và Snapshot](docs/03-industry-snapshot.md) | README mục 1 có ngành; `ngay-22/2-industry-snapshot.md` đủ 4 dòng | Mỗi dòng có **đánh giá** và **lý do**; dòng human review nói rõ ai review, lúc nào |
| 0:15–0:37 | [Bước 3a · Brief Case](docs/04-brief-case.md) | Phần Brief Case của `ngay-22/3-case-1.md` đủ 7 mục | Mỗi con số ở mục 5 có nguồn; mục 7 tách đủ **đã xác nhận**, **nhận định của tôi**, **chưa có bằng chứng** |
| 0:37–0:55 | [Bước 3b · Harm Map](docs/05-harm-map.md) | Phần Harm Map của `ngay-22/3-case-1.md` đủ 11 trường | `python3 scripts/kiem_nop_bai.py` không còn `✗` ở mục `3-case-1.md` (làm trên web: tab Preview đủ 2 cột, không ô trống); đã commit |
| 0:55–1:35 | [Bài tập 2 · Theo bàn](docs/06-table-pattern.md) | `ngay-22/6-bang-tong-hop-ban.md` có phần A (mỗi ngành một dòng) và phần B (4 kết luận) | Phần A đủ 5 cột; mỗi kết luận ở phần B có ít nhất một case dẫn chứng |
| Ở nhà | [Case 2–3 và nộp](docs/07-submission.md) | `4-case-2.md`, `5-case-3.md` (hoặc ghi không làm), `AI_SUPPORT_LOG.md` | `python3 scripts/kiem_nop_bai.py` in `Sẵn sàng nộp` (làm trên web: tự soát 8 câu ở RUBRIC) |

`kiem_nop_bai.py` chỉ kiểm **hình thức**: đủ file, không còn ô trống, đủ 7 mục và 11 trường, mục Nguồn có đường dẫn. Dòng `✗` là lỗi phải sửa; dòng `!` là cảnh báo dấu hiệu dễ mất điểm, đọc lại rồi quyết định. Script không biết case có thật hay không, nguồn có nói đúng điều bạn viết hay không. Phần đó bạn tự kiểm và giảng viên chấm.
