"""Hàm dùng chung cho script kiểm Lab 22. Chỉ dùng thư viện chuẩn."""
import re
import sys
import unicodedata
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
NGAY = GOC / "ngay-22"

# Tên ngành theo đề, và các từ khóa dùng để nhận ra ngành học viên ghi.
NGANH = {
    "HR / tuyển dụng": ["hr", "tuyển dụng", "nhân sự", "recruitment", "recruiting", "hiring"],
    "Giáo dục / AI tutor": ["giáo dục", "ai tutor", "tutor", "education"],
    "Y tế / symptom checker / health assistant": ["y tế", "symptom checker", "health assistant",
                                                   "health", "healthcare"],
    "Mobility / autonomous driving": ["mobility", "autonomous driving", "xe tự lái", "tự lái", "giao thông"],
    "Media / news / social / political assistant": ["media", "news", "social", "political assistant",
                                                    "truyền thông", "tin tức", "mạng xã hội"],
    "Content creator": ["content creator", "creator", "nhà sáng tạo nội dung"],
}
BRIEF = [
    "Tổ chức / sản phẩm AI",
    "Thời gian, địa điểm / bối cảnh",
    "AI được dùng để làm gì",
    "Vấn đề hoặc sự kiện đáng chú ý",
    "Số liệu có nguồn",
    "Nguồn",
    "Phân biệt bằng chứng và nhận định",
]
HARM = [
    "High risk moment",
    "Stakeholder bị ảnh hưởng",
    "Failure mode",
    "Layer bắt đầu lỗi",
    "Harm xảy ra là gì?",
    "Harm lens",
    "Severity",
    "Scale",
    "Probability",
    "Frequency",
    "Vì sao?",
]
CHUA_DU = "Chưa đủ dữ liệu để đánh giá"
URL = re.compile(r"https?://[^\s|)>\]<]+")
O_TRONG = {"", "-", "—", "–", ".", "…", "...", "?"}

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def doc(duong_dan):
    """Đọc file văn bản, chuẩn hóa NFC. File không phải UTF-8 thì dừng với lời nhắc dễ hiểu."""
    p = Path(duong_dan)
    du_lieu = p.read_bytes()
    try:
        if du_lieu[:2] in (b"\xff\xfe", b"\xfe\xff"):
            text = du_lieu.decode("utf-16")
        else:
            text = du_lieu.decode("utf-8-sig")
    except UnicodeDecodeError:
        print(f"  ✗ {p.relative_to(GOC)} không lưu dạng UTF-8. Mở file, chọn Save As, "
              "chọn Encoding: UTF-8 rồi lưu lại và chạy lại script.")
        sys.exit(1)
    return unicodedata.normalize("NFC", text)


def bo_comment(text):
    """Bỏ comment HTML gợi ý để biết ô còn trống hay không."""
    return re.sub(r"<!--.*?-->", "", text, flags=re.S).strip()


def la_trong(o):
    """Ô coi là trống khi chỉ còn comment gợi ý, hoặc cả ô chỉ là '-', '.', '…'."""
    return bo_comment(o or "") in O_TRONG


def cac_dong_bang(text):
    """Trả về danh sách hàng của mọi bảng Markdown, mỗi hàng là list ô đã strip.

    Tách cột theo dấu | chưa escape, giống cách GitHub hiển thị.
    """
    hang = []
    for dong in text.splitlines():
        dong = dong.strip()
        if not dong.startswith("|") or set(dong) <= set("|-: "):
            continue
        dong = dong[1:]
        if dong.endswith("|") and not dong.endswith("\\|"):
            dong = dong[:-1]
        hang.append([o.strip() for o in re.split(r"(?<!\\)\|", dong)])
    return hang


def tim_hang(text, so, nhan):
    """Tìm hàng có ô đầu dạng '<so>. <nhan>'; trả về cả hàng (list ô) hoặc None."""
    for o in cac_dong_bang(text):
        dau = o[0].replace("*", "")
        if dau.startswith(f"{so}.") and nhan.lower() in dau.lower():
            return o
    return None


def o_thu_hai(hang):
    """Ô nội dung của một hàng bảng 2 cột; hàng thiếu cột thì trả về chuỗi rỗng."""
    return hang[1] if hang and len(hang) > 1 else ""


def gia_tri_nhan(text, nhan):
    """Giá trị sau '- <nhan>:' trong danh sách; nhận cả nhãn in đậm. Không có dòng thì trả về None."""
    for dong in text.splitlines():
        sach = dong.strip().replace("*", "")
        if sach.startswith(f"- {nhan}:"):
            return bo_comment(sach.split(":", 1)[1])
    return None


def co_tu(text, tu):
    """Từ hoặc cụm từ xuất hiện như một từ riêng (không nằm trong từ khác)."""
    return re.search(rf"(?<!\w){re.escape(tu)}(?!\w)", text, flags=re.I) is not None


def loi(msg):
    print(f"  ✗ {msg}")


def dat(msg):
    print(f"  ✓ {msg}")


def chu_y(msg):
    print(f"  ! {msg}")
