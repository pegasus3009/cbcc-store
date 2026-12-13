# cbcc-cong-cu

Ba máy chủ MCP nhỏ cho các gói Civi Store của CBCC OS. Chạy ngay trên máy CBCC OS, không gửi tệp ra ngoài.

| Lệnh | Gói phụ | Việc |
|---|---|---|
| `cbcc-ghi-am` | `ghi-am` | Chép lời ghi âm, video cuộc họp bằng faster-whisper (chạy nền, có mốc thời gian, ra .txt và .srt). |
| `cbcc-ocr-pdf` | `ocr` | Thêm lớp chữ cho PDF scan bằng OCRmyPDF và Tesseract tiếng Việt (chạy nền, ra .ocr.pdf và .ocr.txt). |
| `cbcc-tieng-viet` | `tieng-viet` | Chuẩn hoá dấu, tách câu, tách từ, tìm tên riêng bằng underthesea. |

Chạy thử:

```
uvx --from "cbcc-cong-cu[tieng-viet] @ git+https://github.com/pegasus3009/cbcc-store@<commit>#subdirectory=mcp/cbcc-cong-cu" cbcc-tieng-viet
```

- Chỉ đọc tệp trong `CBCC_CONG_CU_ROOTS` (mặc định `/brains`, `/data/vault`, `/data/brain`; ngoài Docker là thư mục nhà).
- Kết quả ghi cạnh tệp gốc, không ghi đè. Việc nền lưu ở `~/.cache/cbcc-cong-cu/jobs`, tự dọn sau 14 ngày, mỗi loại chạy một việc một lúc.
- `cbcc-ocr-pdf` cần `tesseract` (kèm dữ liệu `vie`) và `gs` trên máy.
- `CBCC_WHISPER_MODEL`: mô hình mặc định cho `cbcc-ghi-am` (tiny, base, small, medium, large-v3-turbo).
