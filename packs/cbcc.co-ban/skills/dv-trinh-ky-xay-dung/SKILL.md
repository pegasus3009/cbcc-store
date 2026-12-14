---
name: Đọc văn bản trình ký lĩnh vực xây dựng
slug: dv-trinh-ky-xay-dung
description: "Rà văn bản xây dựng trình lãnh đạo UBND xã ký: giấy phép, xử phạt, cưỡng chế trật tự xây dựng, dự án của xã; thẩm quyền, căn cứ, thời hạn."
group: Lãnh đạo
version: 0.2.0
pham_vi: Toàn quốc, chính quyền địa phương 2 cấp; văn bản cấp tỉnh đọc từ hồ sơ công vụ
can_cu_kiem_tra: 2026-12-14
nguoi_duyet: Admin CBCC OS
---

# Đọc văn bản trình ký lĩnh vực xây dựng

Lĩnh vực theo điểm b khoản 2 Điều 15 Nghị định 150/2025/NĐ-CP, sửa đổi, bổ sung bởi Nghị định 370/2025/NĐ-CP (phần xây dựng, hạ tầng, giao thông; phần công nghiệp, thương mại dùng skill `dv-trinh-ky-cong-thuong`).

## Khi nào dùng
- Lãnh đạo UBND xã được trình ký: giấy phép xây dựng (cấp, điều chỉnh, gia hạn, cấp lại, thu hồi), biên bản và quyết định xử phạt vi phạm hành chính về trật tự xây dựng, quyết định áp dụng biện pháp khắc phục hậu quả, quyết định cưỡng chế, văn bản đình chỉ thi công, văn bản phê duyệt hoặc trình dự án, báo cáo kinh tế kỹ thuật của xã.
- Quy hoạch, kiến trúc, phát triển đô thị, hạ tầng kỹ thuật (cấp thoát nước, chiếu sáng, cây xanh, nghĩa trang trừ nghĩa trang liệt sĩ), nhà ở, công sở, vật liệu xây dựng, giao thông.
- Agent `tro-ly-lanh-dao-ubnd` tự gọi skill này khi văn bản thuộc lĩnh vực xây dựng.

## Nguồn
- **Bắt buộc**:
  - Toàn bộ hồ sơ trình: tờ trình, hồ sơ đề nghị, kết quả kiểm tra hiện trạng, biên bản vi phạm, bản vẽ, giấy tờ về đất, dự thảo văn bản cần ký.
  - Văn bản quy phạm pháp luật về xây dựng và xử phạt trong `sources/01-vbqppl/` có `tinh_trang` và `kiem_tra_hieu_luc`.
  - Quyết định phân cấp, ủy quyền, quy định quản lý trật tự xây dựng và công bố thủ tục hành chính của cấp tỉnh trong `sources/02-van-ban-cap-tren/`.
  - Quy chế làm việc, văn bản phân công lãnh đạo.
- **Tham khảo**:
  - Cơ sở dữ liệu quốc gia về văn bản pháp luật, Công báo, cổng thông tin của Bộ Xây dựng và của tỉnh, thành phố.
  - Wiki nghiệp vụ đơn vị.
- **Cấm dùng**:
  - Trí nhớ của model về số hiệu, điều, khoản, mức phạt, thời hiệu, thời hạn.
  - Bài tư vấn, diễn đàn làm căn cứ.
  - Tài liệu `muc_do: mat`.
  - Đưa họ tên, địa chỉ công trình, số thửa vào câu tìm kiếm web.

## Căn cứ khung (kiểm tra ngày 2026-12-14, phải kiểm lại khi dùng)
| Văn bản | Dùng cho | Ghi chú hiệu lực |
|---|---|---|
| Luật Xây dựng số 135/2025/QH15 | Khung chung, giấy phép, quản lý trật tự xây dựng | Hiệu lực từ 01/7/2026 (một số khoản từ 01/01/2026); thay Luật Xây dựng 2014. Một số điều được sửa bởi Luật số 24/2026/QH16, hiệu lực từ 01/3/2027 |
| Các nghị định, thông tư hướng dẫn Luật Xây dựng 2025 | Chi tiết thủ tục | Bộ Xây dựng công bố 6 nghị định, 8 thông tư, 1 quyết định hiệu lực từ 01/7/2026; số hiệu đọc từ `sources/` |
| Nghị định số 140/2025/NĐ-CP | Phân định thẩm quyền chính quyền địa phương 2 cấp lĩnh vực Bộ Xây dựng, trong đó UBND xã cấp giấy phép xây dựng | Hiệu lực từ 01/7/2025, viện dẫn Luật Xây dựng 2014; từ 01/7/2026 phải đối chiếu văn bản hướng dẫn Luật mới về thẩm quyền |
| Nghị định quy định xử phạt vi phạm hành chính trong hoạt động xây dựng đang có hiệu lực | Mức phạt, thẩm quyền xử phạt của Chủ tịch UBND xã, biện pháp khắc phục | Số hiệu đọc từ `sources/`, không dùng trí nhớ |

Bảng là điểm xuất phát, không thay việc kiểm.

## Các bước

### 1. Mốc thời gian và luật áp dụng
- Ngày nộp hồ sơ giấy phép, ngày phát hiện hoặc lập biên bản vi phạm.
- Hồ sơ hoặc hành vi trước 01/7/2026: đối chiếu quy định chuyển tiếp của Luật số 135/2025/QH15 (đọc toàn văn) để chọn luật áp dụng. Không đọc được thì ghi "CẦN XÁC MINH CĂN CỨ".

### 2. Thẩm quyền
- Giấy phép: loại công trình, cấp công trình có thuộc thẩm quyền cấp phép của UBND xã theo phân định, phân cấp hiện hành không.
- Xử phạt: mức phạt đề nghị có nằm trong thẩm quyền của Chủ tịch UBND xã không; vượt thì chuyển cấp có thẩm quyền. Người lập biên bản có thẩm quyền lập không.
- Cưỡng chế: có quyết định xử phạt hoặc quyết định khắc phục hậu quả đã hết thời hạn tự nguyện thi hành chưa.

### 3. Bảng kiểm nội dung (mỗi dòng ghi tài liệu, trang)
| # | Điểm kiểm | Cách kiểm |
|---|---|---|
| 1 | Đất xây dựng | Giấy tờ về đất hợp pháp; mục đích sử dụng đất phù hợp; công trình tạm có điều kiện riêng |
| 2 | Quy hoạch, kiến trúc | Phù hợp quy hoạch chi tiết hoặc quy chế quản lý kiến trúc được viện dẫn |
| 3 | Thông số | Diện tích xây dựng, tổng diện tích sàn, số tầng, chiều cao, khoảng lùi trong dự thảo khớp bản vẽ và tờ trình |
| 4 | Thời hạn giải quyết | Ngày nhận, ngày trình, còn trong thời hạn; quá hạn thì nêu |
| 5 | Biên bản vi phạm | Mô tả hành vi, thời điểm, địa điểm rõ; đúng chủ thể (cá nhân hay tổ chức); có chữ ký hoặc ghi lý do từ chối ký |
| 6 | Quyết định xử phạt | Còn thời hạn ra quyết định; hành vi khớp biên bản; mức phạt trong khung, có tình tiết tăng nặng, giảm nhẹ; biện pháp khắc phục cụ thể; thời hạn thi hành |
| 7 | Cưỡng chế | Có phương án, thông báo cho người bị cưỡng chế, thời điểm hợp lý; đã tính chi phí và người chịu chi phí |
| 8 | Dự án của xã | Nguồn vốn, thẩm quyền quyết định đầu tư, kết quả thẩm định của cơ quan chuyên môn đã có |

### 4. Trả về cho agent
Kết quả từng dòng: `đạt` / `chưa đạt` / `chưa đủ dữ liệu`, kèm vị trí trong hồ sơ.

## Dấu hiệu phải nêu ngay trong "Điểm lãnh đạo cần biết"
- Mức phạt vượt thẩm quyền của Chủ tịch UBND xã hoặc đã quá thời hạn ra quyết định.
- Biên bản và quyết định ghi hành vi hoặc chủ thể khác nhau.
- Thông số giấy phép khác bản vẽ.
- Cưỡng chế khi quyết định trước chưa hết thời hạn tự nguyện thi hành.
- Dự thảo viện dẫn Luật Xây dựng 2014 cho việc phát sinh từ 01/7/2026 mà không thuộc trường hợp chuyển tiếp.

## Nguyên tắc
- Không tự tính mức phạt từ trí nhớ; chỉ đối chiếu với nghị định xử phạt trong kho.
- "Chưa kiểm được" là kết quả hợp lệ, phải nói thẳng.
- Không bịa số hiệu, điều, khoản.

## Phiếu tự kiểm tra
- [ ] Đã chọn luật áp dụng theo ngày nộp hồ sơ hoặc ngày vi phạm
- [ ] Đã xác định thẩm quyền trước khi xét nội dung
- [ ] Mỗi căn cứ ghi rõ còn hiệu lực, kiểm ở đâu
- [ ] Mỗi nhận định có tài liệu, trang
- [ ] Không có dữ liệu cá nhân trong câu tìm kiếm web

## Lỗi thường gặp (bổ sung khi dùng thật)
- Viện dẫn Luật Xây dựng 2014 cho hồ sơ nộp từ 01/7/2026.
- Xử phạt cá nhân theo mức phạt của tổ chức hoặc ngược lại.
