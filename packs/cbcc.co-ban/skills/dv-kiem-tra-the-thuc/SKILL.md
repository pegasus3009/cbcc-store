---
name: Kiểm tra thể thức văn bản
slug: dv-kiem-tra-the-thuc
description: "Đối chiếu thể thức, kỹ thuật trình bày của dự thảo với Nghị định 30/2020/NĐ-CP (hoặc thể thức VBQPPL); đo tệp Word bằng máy, lập danh sách lỗi."
group: Soạn thảo
version: 0.1.0
pham_vi: Toàn quốc
can_cu_kiem_tra: 2026-12-04
nguoi_duyet: Admin CBCC OS
---

# Kiểm tra thể thức văn bản

## Khi nào dùng
- Người dùng gửi dự thảo (Word, PDF, ảnh, hoặc văn bản dán vào chat) và hỏi: "kiểm tra thể thức", "trình bày đúng chưa", "soát lỗi trước khi trình ký".
- Là bước "thể thức" trong Phiếu tự kiểm tra của quy trình `dv-quy-trinh-du-thao`.
- Không dùng để kiểm căn cứ pháp lý, thẩm quyền: việc đó thuộc `dv-kiem-tra-can-cu-tham-quyen`.

## Nguồn
- **Bắt buộc**:
  - Chính dự thảo cần kiểm.
  - Nghị định 30/2020/NĐ-CP về công tác văn thư (Điều 8 về thành phần thể thức; Phụ lục I về kỹ thuật trình bày; Phụ lục II về viết hoa; Phụ lục III về chữ viết tắt tên loại và mẫu), bản trong `sources/01-vbqppl/` nếu có.
  - Với văn bản quy phạm pháp luật (quyết định QPPL của UBND cấp xã, nghị quyết QPPL của HĐND cấp xã): Phụ lục I Nghị định 78/2025/NĐ-CP được sửa đổi bởi Nghị định 187/2025/NĐ-CP.
- **Tham khảo**: quy chế công tác văn thư của đơn vị, văn bản tốt đơn vị đã ban hành (`sources/03-van-ban-don-vi/`), mẫu trong `mau-van-ban/`.
- **Cấm**:
  - Trí nhớ của model về thông số trình bày khi đã có bản Phụ lục I để đối chiếu.
  - Mẫu trên mạng không ghi nguồn.
  - Tài liệu `muc_do: mat`.

## Hiệu lực căn cứ (kiểm tra ngày 2026-12-04, phải kiểm lại khi dùng)
- Nghị định 30/2020/NĐ-CP: còn hiệu lực. Quyết định 2279/QĐ-TTg ngày 18/11/2026 có giao nhiệm vụ sửa đổi, bổ sung nghị định này. Khi đã có văn bản sửa đổi thì dùng văn bản mới và báo Admin cập nhật skill.
- Luật Ban hành VBQPPL số 64/2025/QH15 được sửa đổi bởi Luật số 87/2025/QH15. Nghị định 78/2025/NĐ-CP được sửa đổi bởi Nghị định 187/2025/NĐ-CP.
- Kiểm lại trong `sources/01-vbqppl/` (trường `tinh_trang`, `kiem_tra_hieu_luc`) hoặc cổng chính thống trước khi kết luận. Không chắc thì ghi "chưa kiểm được hiệu lực".

## Các bước

### 1. Xác định loại văn bản
- Văn bản hành chính (công văn, kế hoạch, báo cáo, tờ trình, quyết định cá biệt, thông báo, giấy mời...): theo Nghị định 30/2020/NĐ-CP.
- VBQPPL: theo thể thức VBQPPL. Lề trên và lề dưới của VBQPPL (15-20 mm) khác văn bản hành chính (20-25 mm).
- Không rõ là quyết định cá biệt hay QPPL: hỏi người dùng, hoặc chuyển sang `dv-kiem-tra-can-cu-tham-quyen` để xác định.

### 2. Đo bằng máy (tệp .docx)
Gọi tool `cbcc_kiem_the_thuc` với `path` của tệp và `loai` (`hanh-chinh` hoặc `qppl`).
- Tool đo khổ giấy, lề, phông, cỡ chữ, giãn dòng, giãn đoạn, số trang, quốc hiệu, tiêu ngữ, số ký hiệu, ngày tháng.
- Dùng đúng kết quả của tool, không đo lại bằng mắt.
- Mục tool ghi CẦN XEM thì đưa vào phần "cần người xem".
- Tệp PDF, ảnh: không đo được. Kiểm bằng mắt theo bước 3 và ghi rõ "kiểm từ ảnh, chưa đo được lề và cỡ chữ".

### 3. Kiểm phần máy không đo được
Đối chiếu từng thành phần chính ở Điều 8 Nghị định 30/2020/NĐ-CP:
1. Quốc hiệu và Tiêu ngữ: đúng chữ; Tiêu ngữ có gạch nối, cách hai bên; có đường kẻ dưới.
2. Tên cơ quan ban hành; tên cơ quan chủ quản trực tiếp nếu có. Từ 01/7/2025 cấp xã không còn cơ quan chủ quản cấp huyện; đối chiếu theo cách đơn vị đang ghi trên văn bản đã ban hành.
3. Số, ký hiệu: chữ viết tắt tên loại văn bản đúng Phụ lục III; viết tắt tên cơ quan theo cách đơn vị đã đăng ký, dùng thống nhất; số dưới 10 có số 0 phía trước; không có dấu cách trong ký hiệu.
4. Địa danh và thời gian ban hành: địa danh đúng tên đơn vị hành chính hiện tại sau sắp xếp.
5. Tên loại và trích yếu nội dung: tên loại đúng (báo cáo, kế hoạch...); công văn có "V/v".
6. Nội dung: bố cục phần, mục, điều, khoản, điểm đúng cách đánh số; viết hoa theo Phụ lục II Nghị định 30/2020/NĐ-CP.
7. Chức vụ, họ tên, chữ ký của người có thẩm quyền: TM., KT., TL., TUQ. dùng đúng (chi tiết thẩm quyền ký thuộc skill căn cứ, thẩm quyền).
8. Dấu, chữ ký số của cơ quan: chỉ ghi "chưa có, sẽ đóng khi ban hành". AI không đóng dấu, không ký.
9. Nơi nhận: có "Nơi nhận:", có "Lưu: VT, ...".
- Thành phần bổ sung (phụ lục, dấu độ khẩn, ký hiệu người soạn thảo và số lượng bản, địa chỉ cơ quan): chỉ kiểm khi văn bản có.

### 4. Trả kết quả
```
**Thể thức: [n] lỗi, [m] mục cần xem**  (căn cứ: [NĐ 30/2020/NĐ-CP | thể thức VBQPPL], hiệu lực kiểm ngày ..)

**Lỗi** (sửa trước khi trình)
1. [Thành phần] - [hiện tại] → [đúng là] (căn cứ: [Phụ lục I / Điều 8])

**Cần xem** (máy và AI không kết luận được)
- ...

**Đạt**: [liệt kê ngắn]
```
- Đề nghị sửa từng chỗ. Chỉ sửa tệp khi người dùng đồng ý, và ghi ra bản mới (`..._sua-the-thuc.docx`), không đè bản gốc.

## Nguyên tắc
- Mỗi lỗi phải chỉ được căn cứ (Điều 8, mục nào của Phụ lục I). Không có căn cứ thì xếp vào "cần xem", không gọi là lỗi.
- Không kết luận văn bản "đúng thể thức hoàn toàn". Chỉ nói "không phát hiện lỗi ở các mục đã kiểm", và kể ra các mục chưa kiểm được.
- Thói quen của đơn vị khác quy định: nêu cả hai, để người dùng quyết.

## Phiếu tự kiểm tra (ghi cuối kết quả)
- [ ] Đã xác định đúng loại văn bản (hành chính / QPPL)
- [ ] Đã đo bằng `cbcc_kiem_the_thuc`, hoặc ghi rõ vì sao không đo được
- [ ] Đã kiểm đủ 9 thành phần chính
- [ ] Mỗi lỗi có căn cứ
- [ ] Đã ghi ngày kiểm tra hiệu lực của Nghị định 30/2020/NĐ-CP

## Lỗi thường gặp (bổ sung khi dùng thật)
- Tiêu ngữ dùng gạch dài hoặc thiếu dấu cách quanh gạch nối.
- Ngày dưới 10 và tháng 1, 2 thiếu số 0.
- Vẫn ghi tên cơ quan chủ quản cấp huyện cũ sau ngày 01/7/2025.
- Lề trái dưới 30 mm do dùng mẫu Word mặc định.
