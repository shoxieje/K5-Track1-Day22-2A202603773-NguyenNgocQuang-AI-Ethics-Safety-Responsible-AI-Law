"""Kiểm môi trường cho Lab 22: Python 3.9+, đủ thư mục và file khung."""
import subprocess
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

goc = Path(__file__).resolve().parent
ok = True
if sys.version_info < (3, 9):
    print(f"✗ Cần Python 3.9+, đang dùng {sys.version.split()[0]}"); ok = False
for p in ["README.md", "ngay-22/2-industry-snapshot.md", "ngay-22/3-case-1.md", "ngay-22/4-case-2.md",
          "ngay-22/5-case-3.md", "ngay-22/6-bang-tong-hop-ban.md", "ngay-22/AI_SUPPORT_LOG.md",
          "scripts/kiem_nop_bai.py"]:
    if not (goc / p).exists():
        print(f"✗ Thiếu {p}"); ok = False
try:
    origin = subprocess.run(["git", "remote", "get-url", "origin"], cwd=goc, capture_output=True,
                            text=True, timeout=10).stdout
except (OSError, subprocess.SubprocessError):
    origin = ""
if any(ten in origin for ten in ["VinUni-AI20k/K5-Track1-Day22-AI-Ethics-Safety-Responsible-AI-Law",
                                 "VinUni-AI20k/K5-Track1-Day22-AI-Risk-Case-Study"]):
    print("! Đây là repo đề của lớp, bạn sẽ không push được. Tạo repo của bạn bằng "
          "Use this template theo SUBMISSION.md rồi clone repo đó.")
print("Sẵn sàng" if ok else "Chưa sẵn sàng: kiểm lại repo đã tạo từ template chưa")
sys.exit(0 if ok else 1)
