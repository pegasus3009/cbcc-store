---
name: Kiểm tra căn cứ và thẩm quyền
slug: dv-kiem-tra-can-cu-tham-quyen
description: "Rà từng căn cứ pháp lý của dự thảo (có thật, còn hiệu lực, đúng điều khoản) và thẩm quyền ban hành, thẩm quyền ký; nêu rõ chỗ chưa kiểm được."
group: Soạn thảo
version: 0.1.1
pham_vi: Toàn quốc, chính quyền địa phương 2 cấp
can_cu_kiem_tra: 2026-12-04
nguoi_duyet: Admin CBCC OS
---

# Kiểm tra căn cứ pháp lý và thẩm quyền

## Khi nào dùng
- Người dùng hỏi: "căn cứ đúng chưa", "văn bản này còn hiệu lực không", "UBND phường có thẩm quyền ban hành không", "ai ký văn bản này".
- Là bước "căn cứ" và "thẩm quyền" trong Phiếu tự kiểm tra của `dv-quy-trinh-du-thao`.
- Thẩm định dự thảo VBQPPL theo đúng thủ tục luật định là việc của cơ quan tư pháp: skill này chỉ giúp tự rà trước, không thay ý kiến thẩm định.

## Nguồn
- **Bắt buộc**:
  - Dự thảo cần kiểm.
  - Văn bản được viện dẫn: bản trong `sources/01-vbqppl/`, `sources/02-van-ban-cap-tren/`, có frontmatter `tinh_trang` và `kiem_tra_hieu_luc`.
  - Quy chế làm việc và văn bản phân công của đơn vị (`sources/04-chuc-nang-nhiem-vu/`).
  - Hồ sơ công vụ của người dùng (`cbcc_ho_so` op=xem) để biết họ tham mưu cho ai.
  - Danh mục thủ tục hành chính của tỉnh, thành phố (tool `cbcc_tthc`) khi văn bản giải quyết thủ tục hành chính.
- **Tham khảo**:
  - Cổng thông tin chính thống: Cơ sở dữ liệu quốc gia về pháp luật, Công báo, cổng của Chính phủ, của tỉnh, thành phố.
  - Wiki nghiệp vụ của đơn vị.
- **Cấm**:
  - Trí nhớ của model về số hiệu, ngày ban hành, nội dung điều khoản.
  - Bài tư vấn, diễn đàn dùng làm căn cứ.
  - Dự thảo chưa ban hành.
  - Tài liệu `muc_do: mat`.

## Căn cứ khung dùng thường xuyên (kiểm tra ngày 2026-12-04, phải kiểm lại khi dùng)
| Văn bản | Dùng cho | Ghi chú hiệu lực |
|---|---|---|
| Luật Tổ chức chính quyền địa phương số 72/2025/QH15 | Nhiệm vụ, quyền hạn của HĐND, UBND, Chủ tịch UBND cấp xã; ủy quyền; việc UBND quyết định tập thể | Hiệu lực từ 16/6/2025, thay Luật số 65/2025/QH15 |
| Luật Ban hành VBQPPL số 64/2025/QH15, sửa đổi bởi Luật số 87/2025/QH15 | Thẩm quyền ban hành VBQPPL của HĐND, UBND cấp xã; trình tự; hiệu lực | Luật 87/2025/QH15 hiệu lực từ 01/7/2025 |
| Nghị định 78/2025/NĐ-CP, sửa đổi bởi Nghị định 187/2025/NĐ-CP | Hướng dẫn Luật Ban hành VBQPPL; cách viện dẫn | Nghị định 187/2025/NĐ-CP hiệu lực từ 01/7/2025 |
| Nghị định 30/2020/NĐ-CP | Thẩm quyền ký văn bản hành chính, thể thức | Còn hiệu lực; đã có kế hoạch sửa đổi (QĐ 2279/QĐ-TTg ngày 18/11/2026) |
| Nghị định 315/2025/NĐ-CP | Quy chế làm việc mẫu của UBND xã, phường, đặc khu | Đơn vị áp dụng theo quy chế làm việc của chính mình |

Bảng này chỉ là điểm xuất phát, không thay việc kiểm. Quốc hội khóa XVI và Chính phủ ban hành văn bản mới liên tục. Văn bản nào ở bảng mà `sources/01-vbqppl/` ghi khác thì tin `sources/` (nếu `kiem_tra_hieu_luc` mới hơn) và báo Admin cập nhật skill.

## Các bước

### 1. Lập bảng căn cứ
Liệt kê mọi văn bản được viện dẫn trong phần căn cứ và trong nội dung. Mỗi dòng gồm: số ký hiệu như dự thảo ghi; tên; điều, khoản được viện dẫn (nếu có).

### 2. Kiểm từng căn cứ
Với mỗi văn bản:
1. **Có thật, đúng số hiệu, đúng ngày, đúng tên**: tìm trong `sources/` theo `so_ky_hieu`. Không có thì tìm ở nguồn chính thống (web, nếu engine có), và ghi rõ đã kiểm ở đâu, lúc nào.
2. **Còn hiệu lực** tại thời điểm dự kiến ban hành: đọc `tinh_trang`, `thay_the_boi`, `sua_doi_boi`. Văn bản đã được sửa đổi thì viện dẫn kèm văn bản sửa đổi ("... được sửa đổi, bổ sung bởi ...").
3. **Đúng nội dung**: điều, khoản được viện dẫn có quy định đúng việc dự thảo nói không. Mở đúng điều đó để đọc; không đọc được thì ghi "chưa đối chiếu điều khoản".
4. **Thứ bậc**: văn bản cấp trên trực tiếp, văn bản giao nhiệm vụ đã được viện dẫn chưa. Văn bản của cấp huyện cũ (trước 01/7/2025): kiểm xem cấp tỉnh đã có văn bản xử lý, thay thế chưa.
5. **Mức kết luận**: `đã kiểm` / `chưa kiểm được` / `sai` hoặc `hết hiệu lực`.

### 3. Kiểm thẩm quyền ban hành
- Văn bản giải quyết thủ tục hành chính: tra tool `cbcc_tthc` op=tra trước, lấy cấp thực hiện và quyết định công bố từ danh mục của tỉnh, thành phố; ghi rõ ngày cập nhật của danh mục.
- Loại văn bản có đúng thẩm quyền của chủ thể không:
  - VBQPPL của UBND cấp xã chỉ ban hành khi luật, nghị quyết của Quốc hội giao, hoặc để thực hiện nhiệm vụ, quyền hạn được phân cấp (Luật số 64/2025/QH15 sửa đổi bởi Luật số 87/2025/QH15).
  - Văn bản hành chính: theo chức năng, nhiệm vụ của UBND cấp xã ở Luật số 72/2025/QH15.
- Việc phải do **tập thể UBND** quyết định hay Chủ tịch quyết định: đối chiếu Luật số 72/2025/QH15 và quy chế làm việc của đơn vị.
- Có phải báo cáo, xin ý kiến cấp trên trước không.
- Việc được ủy quyền, phân cấp: có văn bản ủy quyền, phân cấp còn hiệu lực không; dự thảo có viện dẫn văn bản đó không.

### 4. Kiểm thẩm quyền ký
- Theo quy chế làm việc và văn bản phân công lãnh đạo của đơn vị: ai ký; ký thay (KT.), thay mặt (TM.), thừa lệnh (TL.) hay thừa ủy quyền (TUQ.).
- Không có văn bản phân công trong `sources/04-chuc-nang-nhiem-vu/`: ghi "chưa kiểm được người ký, cần văn phòng xác nhận". Không đoán theo chức danh.

### 5. Trả kết quả
```
**Căn cứ: [a] đã kiểm, [b] chưa kiểm được, [c] sai hoặc hết hiệu lực**
**Thẩm quyền: [đúng / cần xem / sai]** - [một câu lý do và căn cứ]

| # | Căn cứ như dự thảo ghi | Kết quả | Kiểm ở đâu, ngày | Đề nghị |
|---|---|---|---|---|

**Cần người có chuyên môn xem**: [các điểm AI không kết luận được]
```
- Trên Zalo hoặc Telegram: không dùng bảng, mỗi căn cứ một dòng.

## Nguyên tắc
- **Không bịa**: không tự thêm số hiệu, ngày, điều, khoản. Nghĩ ra một căn cứ "nên có" thì ghi "đề nghị bổ sung căn cứ về [nội dung], cần tìm văn bản", không ghi số.
- "Chưa kiểm được" là kết quả hợp lệ và phải nói thẳng. Không được coi như "đã kiểm".
- Kết luận về thẩm quyền chỉ là ý kiến tự rà, ghi "cần người có chuyên môn đánh giá".

## Phiếu tự kiểm tra
- [ ] Mọi căn cứ trong dự thảo đã có trong bảng (đếm khớp)
- [ ] Mỗi căn cứ ghi rõ kiểm ở đâu, ngày nào
- [ ] Văn bản đã được sửa đổi được viện dẫn kèm văn bản sửa đổi
- [ ] Đã kiểm thẩm quyền ban hành và thẩm quyền ký, hoặc ghi rõ chưa kiểm được
- [ ] Không có số hiệu nào do AI tự nghĩ ra

## Lỗi thường gặp (bổ sung khi dùng thật)
- Viện dẫn Luật Tổ chức chính quyền địa phương 2015 hoặc Luật số 65/2025/QH15 đã bị thay thế.
- Viện dẫn văn bản của UBND cấp huyện cũ mà không kiểm cấp tỉnh đã xử lý chưa.
- Ghi "Luật Ban hành VBQPPL 2025" mà quên "được sửa đổi, bổ sung bởi Luật số 87/2025/QH15".
