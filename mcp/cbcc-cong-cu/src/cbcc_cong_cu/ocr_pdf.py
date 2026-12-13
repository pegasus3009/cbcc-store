"""MCP thêm lớp chữ cho PDF scan bằng OCRmyPDF (Tesseract, tiếng Việt), để tìm kiếm và trích dẫn được."""
from __future__ import annotations

import os
import shutil
from pathlib import Path

from mcp.server.fastmcp import FastMCP

from . import jobs, paths

INPUT = (".pdf", ".jpg", ".jpeg", ".png", ".tif", ".tiff")

mcp = FastMCP("cbcc-ocr-pdf")


def missing_tools() -> list[str]:
    return [t for t in ("tesseract", "gs") if not shutil.which(t)]


@mcp.tool()
def bat_dau_ocr(duong_dan: str, ngon_ngu: str = "vie+eng") -> dict:
    """Bắt đầu OCR một PDF scan (hoặc ảnh chụp văn bản): tạo bản `<tên>.ocr.pdf` có lớp chữ tìm kiếm được và
    `<tên>.ocr.txt` chứa toàn bộ chữ, đặt cạnh tệp gốc, KHÔNG ghi đè tệp gốc.

    Chạy nền; trả mã việc, gọi `xem_viec` để lấy kết quả. Trang đã có chữ thì giữ nguyên.
    """
    gone = missing_tools()
    if gone:
        return {"ok": False, "error": "Máy chưa có " + ", ".join(gone) + " (Tesseract, Ghostscript). Cần cập nhật "
                "CBCC OS lên bản có sẵn công cụ OCR, hoặc dùng kết nối Docling để đọc văn bản scan."}
    try:
        src = paths.input_file(duong_dan, INPUT)
    except ValueError as e:
        return {"ok": False, "error": str(e)}
    lang = ngon_ngu if ngon_ngu and all(p.isalpha() and len(p) <= 8 for p in ngon_ngu.split("+")) else "vie+eng"
    out = jobs.start("ocr", {"src": str(src), "lang": lang})
    if out.get("ok"):
        out["next"] = "Gọi xem_viec với mã việc này sau khoảng 1 phút mỗi 5 trang."
    return out


@mcp.tool()
def xem_viec(ma_viec: str) -> dict:
    """Xem tiến độ một việc OCR; khi xong trả chữ đọc được và đường dẫn tệp .ocr.pdf, .ocr.txt."""
    return jobs.view(ma_viec)


def run_job(params: dict, progress) -> dict:
    import shutil
    import tempfile

    import ocrmypdf

    src = paths.input_file(params["src"], INPUT)
    progress(5, "Đang nhận dạng chữ")
    kw = {}
    if src.suffix.lower() != ".pdf":
        kw["image_dpi"] = 300
    # OCRmyPDF ghi ra thư mục tạm riêng; chỉ khi xong mới chép vào chỗ đã giữ cạnh tệp gốc.
    with tempfile.TemporaryDirectory(prefix="cbcc-ocr-") as tmp:
        t_pdf, t_txt = Path(tmp) / "out.pdf", Path(tmp) / "out.txt"
        rc = ocrmypdf.ocr(str(src), str(t_pdf), language=params["lang"].split("+"), skip_text=True,
                          rotate_pages=True, deskew=True, sidecar=str(t_txt),
                          jobs=max(1, min(2, (os.cpu_count() or 2) - 1)), progress_bar=False, **kw)
        if rc != ocrmypdf.ExitCode.ok or not t_pdf.is_file():
            raise RuntimeError(f"OCRmyPDF dừng với mã {getattr(rc, 'name', rc)}")
        pdf = paths.free_output(src, "ocr.pdf")
        txt = paths.free_output(src, "ocr.txt")
        shutil.copyfile(t_pdf, pdf)
        shutil.copyfile(t_txt, txt)
    return {"pdf": str(pdf), "text": str(txt)}


def main() -> None:
    mcp.run()


if __name__ == "__main__":
    main()
