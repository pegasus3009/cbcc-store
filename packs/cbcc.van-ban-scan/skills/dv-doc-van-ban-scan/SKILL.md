---
name: Đọc văn bản scan
slug: dv-doc-van-ban-scan
description: "OCR văn bản đến dạng scan, ảnh chụp (PDF, JPG): tạo bản PDF tìm kiếm được và chữ đọc ra, rồi chuyển sang tiếp nhận văn bản đến."
group: Văn bản đến
version: 0.1.0
pham_vi: Toàn quốc
nguoi_duyet: Admin CBCC OS
---

# Đọc văn bản scan (OCR)

## Khi nào dùng
- Văn bản đến là bản scan hoặc ảnh chụp: `javis_read_file` báo trang "chỉ có ảnh", hoặc đọc ra chữ lỗi, rời rạc.
- Người dùng nói: "OCR văn bản này", "đọc giúp bản scan", "làm PDF tìm kiếm được", "số hoá văn bản đến".
- Văn bản có bảng biểu cần giữ cột (biểu mẫu báo cáo, danh sách): dùng nhánh docling ở bước 2.
- Không dùng cho bản số đã có lớp chữ: đọc thẳng bằng `javis_read_file`, chuyển ngay sang `dv-tiep-nhan-van-ban-den`.

## Nguồn
- **Bắt buộc**: chính tệp người dùng đưa (trong thư mục bộ não); chữ do công cụ OCR đọc ra từ tệp đó.
- **Tham khảo**: ảnh trang gốc để đối chiếu những chỗ OCR không chắc (số, ngày, tên riêng, con dấu).
- **Cấm dùng**: trí nhớ của model để "đoán" chữ OCR đọc sai hay đọc thiếu; tài liệu `muc_do: mat`.

## Công cụ
- Kết nối **OCR PDF scan** (`cbcc-ocr-pdf`): `bat_dau_ocr(duong_dan)` chạy nền, rồi `xem_viec(ma_viec)`. Ra `<tên>.ocr.pdf` (có lớp chữ) và `<tên>.ocr.txt`, đặt cạnh tệp gốc. Nhẹ, dùng mặc định.
- Kết nối **Docling** (`cbcc-docling`, nặng, có thể chưa bật): `convert_document_into_docling_document` rồi `export_docling_document_to_markdown`. Giữ bảng và tiêu đề. Mỗi lần gọi chỉ chờ 2 phút, nên tài liệu trên khoảng 5 trang scan thì tách ra hoặc dùng OCR PDF.
- Thiếu cả hai kết nối: nói rõ, hướng dẫn cài gói "Đọc văn bản scan" trong Civi Store; không tự đọc ảnh rồi trình bày như kết quả OCR.

## Các bước
1. **Kiểm tra độ mật trước khi chạy gì.** Nhìn trang đầu (tên tệp, ảnh trang 1): có chữ "MẬT", "TỐI MẬT", "TUYỆT MẬT" hoặc dấu chỉ độ mật thì DỪNG, không OCR, không lưu, báo người dùng xử lý theo quy định bảo vệ bí mật nhà nước.
2. **Chọn công cụ**: văn bản chữ thường (công văn, giấy mời, quyết định) dùng OCR PDF; cần giữ bảng thì dùng Docling nếu đã bật, chưa bật thì dùng OCR PDF và nói rõ bảng có thể lệch cột.
3. **Chạy và báo ngay**: gọi `bat_dau_ocr`, báo người dùng mã việc và thời gian ước tính, rồi gọi `xem_viec` trong cùng lượt nếu tệp ngắn (1 đến 3 trang thường xong dưới 1 phút). Tệp dài: nói rõ kết quả chưa có, đề nghị người dùng nhắn lại, KHÔNG hứa "xong sẽ báo".
4. **Đọc kết quả**: lấy chữ từ `xem_viec`. Đánh dấu "(OCR, cần kiểm tra)" cho mọi số ký hiệu, ngày tháng, số liệu, tên riêng; chỗ chữ vỡ, thiếu thì ghi "(không đọc được)", không tự điền.
5. **Chuyển bước**: dùng chữ đã đọc để làm theo `dv-tiep-nhan-van-ban-den` (trích số ký hiệu, việc giao, hạn), ghi rõ nguồn là bản OCR.
6. **Báo lại** ngắn gọn: tệp PDF tìm kiếm được và tệp chữ nằm ở đâu, bao nhiêu trang, những chỗ cần đối chiếu bản gốc.

## Phiếu tự kiểm tra (ghi cuối kết quả)
- [ ] Đã kiểm tra độ mật trước khi OCR
- [ ] Số ký hiệu, ngày ban hành, cơ quan ban hành đã đối chiếu ảnh trang gốc
- [ ] Mọi số liệu, tên riêng lấy từ OCR đều gắn nhãn cần kiểm tra
- [ ] Không có chỗ nào tự điền thay cho chữ OCR đọc không ra
- [ ] Tệp gốc giữ nguyên, kết quả là tệp mới

## Không làm
- Không gọi công cụ tạo tệp kết quả khi người dùng chưa yêu cầu rõ việc OCR hoặc chép lời tệp đó (công cụ ghi tệp mới cạnh tệp gốc).
- Không ghi đè, không xoá tệp gốc; không chuyển tệp ra ngoài bộ não.
- Không OCR văn bản mật; không lưu bản OCR vào kho khi người dùng chưa xác nhận tiếp nhận.
- Không coi bản OCR là bản chính thức: bản chính vẫn là văn bản nhận qua hệ thống quản lý văn bản.

## Lỗi thường gặp (bổ sung khi dùng thật)
- Ảnh chụp nghiêng, mờ: OCR lẫn số 0 và chữ O, số 1 và chữ l; luôn đối chiếu số ký hiệu.
- Con dấu đè lên chữ ký, tên người ký: thường đọc sai, ghi "(cần kiểm tra)".
