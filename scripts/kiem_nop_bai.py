"""Kiểm hình thức trước khi nộp Lab 22: đủ file, đủ mục, không còn ô trống, mục Nguồn có đường dẫn.

Script KHÔNG kiểm case có thật hay nguồn có nói đúng điều bạn viết. Phần đó bạn tự kiểm.
Dòng `✗` là lỗi phải sửa. Dòng `!` là cảnh báo: đọc lại, thấy đúng thì giữ nguyên.
"""
import re
import sys

from _chung import (BRIEF, CHUA_DU, GOC, HARM, NGANH, NGAY, URL, bo_comment, cac_dong_bang, chu_y,
                    co_tu, dat, doc, gia_tri_nhan, la_trong, loi, o_thu_hai, tim_hang)

CUM_MO_HO = ["nhiều case", "cả bàn", "theo slide", "như trên", "tất cả case", "các case"]
CUM_MUC_7 = ["đã xác nhận", "nhận định", "chưa có bằng chứng"]


def co_con_so(text):
    """Có chữ số ngoài các chỉ số trích dẫn [1], [2]."""
    return re.search(r"\d", re.sub(r"\[\d+\]", "", text)) is not None


def kiem_readme():
    print("README.md · mục 1 Thông tin đầu bài")
    p = GOC / "README.md"
    if not p.exists():
        loi("thiếu README.md"); return 1
    text = doc(p)
    so_loi = 0
    gia_tri = {}
    for nhan in ["Họ và tên", "Mã học viên", "Lớp", "Ngành đã chọn"]:
        gia_tri[nhan] = gia_tri_nhan(text, nhan) or ""
        if la_trong(gia_tri[nhan]):
            loi(f"chưa điền '{nhan}'"); so_loi += 1
    nganh = gia_tri["Ngành đã chọn"]
    if not la_trong(nganh):
        khop = [ten for ten, tu_khoa in NGANH.items() if any(co_tu(nganh, t) for t in tu_khoa)]
        if len(khop) != 1:
            loi("'Ngành đã chọn' phải là đúng một ngành trong danh sách của đề: " + " · ".join(NGANH))
            so_loi += 1
    if so_loi == 0:
        dat(f"đủ thông tin, ngành: {nganh}")
    return so_loi


def kiem_snapshot():
    print("\nngay-22/2-industry-snapshot.md · mục 2")
    p = NGAY / "2-industry-snapshot.md"
    if not p.exists():
        loi("thiếu file"); return 1
    text = doc(p)
    so_loi = 0
    for i, nhan in enumerate(["tác hại chính", "high stakes", "Dữ liệu nhạy cảm", "human review"], 1):
        h = tim_hang(text, i, nhan)
        if h is None:
            loi(f"thiếu dòng {i} ({nhan})"); so_loi += 1
        elif all(la_trong(o) for o in h[1:]):
            loi(f"dòng {i} ({nhan}) còn trống"); so_loi += 1
    if so_loi == 0:
        dat("đủ 4 dòng, đã điền")
        h2 = " ".join(bo_comment(o) for o in tim_hang(text, 2, "high stakes")[1:]).lower()
        if not any(m in h2 for m in ["thấp", "trung bình", "cao"]):
            chu_y("dòng 2 chưa ghi mức Thấp / Trung bình / Cao")
    return so_loi


def kiem_bang_hai_cot(text, nhan_list, ten_phan, bao):
    """Kiểm từng hàng '<i>. <nhãn>' của bảng 2 cột. Trả về số vấn đề đã báo bằng hàm `bao`."""
    so = 0
    for i, nhan in enumerate(nhan_list, 1):
        h = tim_hang(text, i, nhan)
        if h is None:
            bao(f"{ten_phan} thiếu {i}. {nhan}"); so += 1
        elif la_trong(o_thu_hai(h)):
            if len(h) > 2 and any(not la_trong(o) for o in h[2:]):
                bao(f"{ten_phan} {i}. {nhan}: nội dung bị tách sang cột khác. "
                    "Bỏ dấu | trong ô và không xuống dòng trong ô"); so += 1
            else:
                bao(f"{ten_phan} {i}. {nhan} còn trống"); so += 1
        elif len(h) > 2 and any(not la_trong(o) for o in h[2:]):
            chu_y(f"{ten_phan} {i}. {nhan}: ô có dấu |, GitHub sẽ cắt mất phần sau. Thay bằng · hoặc <br>")
    return so


def co_noi_dung(text):
    """Đã điền ít nhất một ô trong Brief Case hoặc Harm Map."""
    return any(not la_trong(o_thu_hai(tim_hang(text, i, n)))
               for nhom in (BRIEF, HARM) for i, n in enumerate(nhom, 1) if tim_hang(text, i, n))


def kiem_case(ten, bat_buoc):
    print(f"\nngay-22/{ten}")
    p = NGAY / ten
    if not p.exists():
        loi("thiếu file"); return 1, None
    text = doc(p)
    if not bat_buoc:
        khong_trich = "\n".join(d for d in text.splitlines() if not d.lstrip().startswith(">"))
        bo_qua = re.search(r"không\s+làm\s+case\s*3", bo_comment(khong_trich), flags=re.I)
        if not co_noi_dung(text):
            if bo_qua:
                dat("ghi không làm case 3")
            else:
                chu_y("case 3 chưa làm. Không làm thì ghi 'Không làm case 3.' (case 3 không tính điểm)")
            return 0, None
        if bo_qua:
            chu_y("file ghi 'không làm case 3' nhưng vẫn có nội dung: bỏ một trong hai")
    # Case 1–2 thiếu là lỗi; case 3 làm dở chỉ cảnh báo vì không tính điểm.
    bao = loi if bat_buoc else chu_y
    so = 0
    tieu_de = text.splitlines()[0] if text else ""
    if la_trong(tieu_de.split("—", 1)[-1]):
        bao("chưa điền tên case ở dòng tiêu đề"); so += 1
    so += kiem_bang_hai_cot(text, BRIEF, "Brief Case mục", bao)
    nguon = bo_comment(o_thu_hai(tim_hang(text, 6, "Nguồn")))
    urls = {u.rstrip(".,;:") for u in URL.findall(nguon)}
    if nguon and not urls:
        bao("mục 6. Nguồn chưa có đường dẫn http(s)"); so += 1
    so += kiem_bang_hai_cot(text, HARM, "Harm Map trường", bao)
    if so == 0:
        dat(f"đủ 7 mục Brief Case, 11 trường Harm Map, {len(urls)} đường dẫn nguồn")
        so_lieu = bo_comment(o_thu_hai(tim_hang(text, 5, "Số liệu có nguồn")))
        if not co_con_so(so_lieu):
            chu_y("mục 5 chưa có con số nào: mỗi case cần ít nhất một con số liên quan tới rủi ro")
        muc7 = bo_comment(o_thu_hai(tim_hang(text, 7, "Phân biệt"))).lower()
        thieu = [c for c in CUM_MUC_7 if c not in muc7]
        if thieu:
            chu_y(f"mục 7 chưa thấy: {', '.join(thieu)}")
        chua_du = 0
        for i, nhan in enumerate(HARM[6:10], 7):
            o = bo_comment(o_thu_hai(tim_hang(text, i, nhan)))
            if CHUA_DU.lower() in o.lower():
                chua_du += 1
            elif i >= 8 and not co_con_so(o):
                chu_y(f"trường {i}. {nhan} không có con số: phải dẫn được câu trong nguồn [n], "
                      f"hoặc ghi '{CHUA_DU}'")
        if chua_du:
            chu_y(f"{chua_du}/4 trường Severity–Frequency ghi '{CHUA_DU}': nhớ giải thích ở trường 11")
    return (so if bat_buoc else 0), urls


def kiem_bang_ban():
    print("\nngay-22/6-bang-tong-hop-ban.md · mục 6")
    p = NGAY / "6-bang-tong-hop-ban.md"
    if not p.exists():
        loi("thiếu file"); return 1
    text = doc(p)
    so_loi = 0
    for nhan in ["Bàn số", "Thành viên và ngành"]:
        if la_trong(gia_tri_nhan(text, nhan)):
            loi(f"chưa điền '{nhan}'"); so_loi += 1
    # Phần A (theo ngành) nằm trước tiêu đề "## B", phần B (bốn câu hỏi) nằm sau.
    tach = re.split(r"^##\s*B\b.*$", text, maxsplit=1, flags=re.M)
    phan_a, phan_b = (tach[0], tach[1]) if len(tach) == 2 else (text, text)
    cot_a = ["Ngành", "Mức độ high stakes", "Harm hay lặp lại", "Layer hay bắt đầu lỗi",
             "Human in the loop hoặc guardrail"]
    dong_a = [h for h in cac_dong_bang(phan_a) if len(h) >= 5 and h[0].replace("*", "") != "Ngành"]
    da_dien = [h for h in dong_a if any(not la_trong(o) for o in h[:5])]
    if not da_dien:
        loi("phần A (tổng hợp theo ngành) chưa có dòng nào"); so_loi += 1
    for h in da_dien:
        thieu = [cot_a[i] for i in range(5) if la_trong(h[i])]
        if thieu:
            ten = bo_comment(h[0]) or "(chưa ghi ngành)"
            loi(f"phần A, dòng {ten}: thiếu {', '.join(thieu)}"); so_loi += 1
    cau_hoi = ["high-stakes hơn", "hay lặp lại", "hay bắt đầu lỗi", "human-in-the-loop"]
    hang = cac_dong_bang(phan_b)
    for ch in cau_hoi:
        h = next((o for o in hang if ch.replace("-", " ") in o[0].replace("-", " ").lower()), None)
        if h is None:
            loi(f"thiếu câu hỏi '{ch}'"); so_loi += 1
        elif len(h) < 3 or la_trong(h[1]) or la_trong(h[2]):
            loi(f"câu '{h[0]}' thiếu kết luận hoặc case dẫn chứng"); so_loi += 1
        elif any(c in bo_comment(h[2]).lower() for c in CUM_MO_HO):
            chu_y(f"câu '{h[0]}': ghi tên case cụ thể, không ghi chung chung như "
                  "'nhiều case', 'theo slide'")
    if so_loi == 0:
        dat(f"phần A {len(da_dien)} ngành đủ 5 cột; phần B đủ 4 câu, đã điền kết luận và case dẫn chứng "
            "(script không kiểm nội dung)")
        if len(da_dien) == 1:
            chu_y("phần A chỉ có một ngành: kiểm lại đã ghi ngành của mọi thành viên chưa")
    return so_loi


def kiem_ai_log():
    print("\nngay-22/AI_SUPPORT_LOG.md")
    p = NGAY / "AI_SUPPORT_LOG.md"
    if not p.exists():
        loi("thiếu file"); return 1
    text = doc(p)
    if any(re.fullmatch(r"`?không dùng ai trong bài này\.?`?", d.strip().lower())
           for d in bo_comment(text).splitlines()):
        dat("ghi không dùng AI"); return 0
    hang = [h for h in cac_dong_bang(text) if h and h[0].replace("*", "") != "Việc"]
    co_dong = [h for h in hang if not la_trong(h[0]) and sum(not la_trong(o) for o in h[1:]) >= 2]
    if not co_dong:
        loi("chưa có dòng nào đủ việc, AI làm gì và bạn kiểm lại thế nào; "
            "không dùng AI thì ghi 'Không dùng AI trong bài này.'")
        return 1
    dat(f"{len(co_dong)} dòng đã điền")
    return 0


def main():
    so_loi = kiem_readme() + kiem_snapshot()
    url_theo_case = {}
    for ten, bat_buoc in [("3-case-1.md", True), ("4-case-2.md", True), ("5-case-3.md", False)]:
        l, urls = kiem_case(ten, bat_buoc)
        so_loi += l
        if urls:
            url_theo_case[ten] = urls
    ten_case = list(url_theo_case)
    if len(ten_case) > 1:
        print("\nKiểm các case là sự kiện khác nhau")
    trung = False
    for i, a in enumerate(ten_case):
        for b in ten_case[i + 1:]:
            chung = url_theo_case[a] & url_theo_case[b]
            if chung:
                chu_y(f"{a} và {b} dùng chung nguồn {', '.join(sorted(chung))}: "
                      "kiểm lại đây có phải hai sự kiện khác nhau không")
                trung = True
    if len(ten_case) > 1 and not trung:
        dat("các case không dùng chung đường dẫn nguồn")
    so_loi += kiem_bang_ban() + kiem_ai_log()
    print("\nSẵn sàng nộp" if so_loi == 0 else f"\nCòn {so_loi} lỗi, sửa trước khi nộp")
    print("Script chỉ kiểm hình thức. Đọc lại các dòng `!`, rồi tự trả lời 8 câu tự soi ở RUBRIC.md.")
    return 1 if so_loi else 0


if __name__ == "__main__":
    sys.exit(main())
