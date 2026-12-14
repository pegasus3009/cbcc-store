---
name: Đọc văn bản trình ký lĩnh vực công nghiệp, thương mại, tiểu thủ công nghiệp
slug: dv-trinh-ky-cong-thuong
description: "Rà văn bản công thương của xã trình lãnh đạo ký: chợ, kinh doanh có điều kiện, khuyến công, làng nghề; thẩm quyền, điều kiện."
group: Lãnh đạo
version: 0.1.0
pham_vi: Toàn quốc, chính quyền địa phương 2 cấp; văn bản cấp tỉnh đọc từ hồ sơ công vụ
can_cu_kiem_tra: 2026-12-14
nguoi_duyet: Admin CBCC OS
---

# Đọc văn bản trình ký lĩnh vực công nghiệp, thương mại, tiểu thủ công nghiệp

Lĩnh vực theo điểm b khoản 2 Điều 15 (Lĩnh vực Xây dựng và Công Thương, phần công nghiệp, thương mại) Nghị định 150/2025/NĐ-CP, sửa đổi, bổ sung bởi Nghị định 370/2025/NĐ-CP (hiệu lực 01/01/2026). Từ 01/01/2026, tỉnh quyết định số lượng và tên phòng chuyên môn cấp xã, nên tên phòng tham mưu ở đơn vị có thể khác; skill gắn với lĩnh vực, không gắn với tên phòng.

## Khi nào dùng
- Văn bản về quản lý chợ, nội quy chợ, phương án chuyển đổi, bố trí điểm kinh doanh.
- Giấy phép, xác nhận kinh doanh hàng hóa, dịch vụ có điều kiện thuộc thẩm quyền xã theo phân định, phân cấp.
- Khuyến công, tiểu thủ công nghiệp, làng nghề; điện; kiểm tra, xử lý vi phạm trong thương mại.
- Agent `tro-ly-lanh-dao-ubnd` tự gọi skill này khi văn bản trình ký thuộc lĩnh vực trên. Skill giúp lãnh đạo đọc trước khi ký, không thay ý kiến thẩm định của công chức chuyên môn.

## Nguồn
- **Bắt buộc**:
  - Toàn bộ hồ sơ trình: tờ trình, dự thảo cần ký, biên bản, tài liệu chứng minh kèm theo.
  - Văn bản quy phạm pháp luật của lĩnh vực trong `sources/01-vbqppl/` có `tinh_trang` và `kiem_tra_hieu_luc`.
  - Văn bản phân cấp, ủy quyền, quy định của tỉnh trong `sources/02-van-ban-cap-tren/`.
  - Quy chế làm việc, văn bản phân công lãnh đạo trong `sources/04-chuc-nang-nhiem-vu/`.
- **Tham khảo**:
  - Cơ sở dữ liệu quốc gia về văn bản pháp luật, Công báo Chính phủ, Công báo của tỉnh, thành phố, Cổng dịch vụ công.
  - Wiki nghiệp vụ của đơn vị.
- **Cấm dùng**:
  - Trí nhớ của model về số hiệu, điều, khoản, mức tiền, thời hạn.
  - Bài tư vấn, diễn đàn làm căn cứ.
  - Tài liệu `muc_do: mat`.
  - Dữ liệu cá nhân ngoài hồ sơ đang xét; đưa họ tên, địa chỉ, số định danh vào câu tìm kiếm web.

## Văn bản cần có trong kho
Skill không ghi sẵn số hiệu: đọc số hiệu, ngày hiệu lực từ `sources/`. Thiếu văn bản nào thì ghi "CẦN XÁC MINH CĂN CỨ" và báo đơn vị nạp vào kho.
- Luật Thương mại, quy định về phát triển và quản lý chợ, kinh doanh có điều kiện thuộc ngành công thương
- Nghị định phân định thẩm quyền chính quyền địa phương 2 cấp, phân quyền, phân cấp của ngành công thương
- Quy định của tỉnh về quản lý chợ, khuyến công, làng nghề

## Các bước

### 1. Mốc thời gian
Xác định ngày tiếp nhận hồ sơ hoặc ngày phát sinh sự việc, ngày dự kiến ban hành. Chọn văn bản còn hiệu lực tại mốc đó; hồ sơ chuyển tiếp thì đọc quy định chuyển tiếp của văn bản mới, không đọc được thì ghi "CẦN XÁC MINH CĂN CỨ".

### 2. Thẩm quyền
Việc này thuộc UBND xã, Chủ tịch UBND xã, HĐND xã hay cấp tỉnh, theo phân định thẩm quyền và phân cấp đang áp dụng. Không thuộc xã hoặc chưa xác định: dừng, đề xuất "Trả lại" hoặc "Chuyển cấp có thẩm quyền".

### 3. Bảng kiểm nội dung (mỗi dòng ghi tài liệu, trang)
| # | Điểm kiểm | Cách kiểm |
|---|---|---|
| 1 | Thẩm quyền | Việc cấp phép, xác nhận này thuộc xã theo phân định thẩm quyền đang áp dụng |
| 2 | Điều kiện kinh doanh | Hồ sơ chứng minh đủ điều kiện; có biên bản kiểm tra thực tế khi quy định yêu cầu |
| 3 | Quy hoạch, địa điểm | Địa điểm phù hợp quy hoạch, khoảng cách, an toàn phòng cháy theo quy định |
| 4 | Đối tượng hỗ trợ | Đối tượng khuyến công, làng nghề đúng tiêu chí; mức hỗ trợ lấy từ văn bản trong kho |
| 5 | Xử phạt | Thẩm quyền, thời hạn, mức phạt theo nghị định xử phạt trong kho |

### 4. Trả về cho agent
Kết quả từng dòng: `đạt` / `chưa đạt` / `chưa đủ dữ liệu`, kèm vị trí trong hồ sơ. Agent ghép vào Phiếu trình ký nhanh.

## Dấu hiệu phải nêu ngay trong "Điểm lãnh đạo cần biết"
- Cấp phép vượt thẩm quyền xã.
- Thiếu kiểm tra thực tế khi bắt buộc.
- Địa điểm không phù hợp quy hoạch hoặc an toàn.
- Dự thảo viện dẫn văn bản hết hiệu lực hoặc chưa có hiệu lực tại mốc thời gian của hồ sơ.

## Nguyên tắc
- Không kết luận "đạt" khi còn dòng "chưa đủ dữ liệu" ở mục thẩm quyền hoặc căn cứ.
- "Chưa kiểm được" là kết quả hợp lệ, phải nói thẳng.
- Không bịa số hiệu, điều, khoản, mức tiền, thời hạn.

## Phiếu tự kiểm tra
- [ ] Đã xác định thẩm quyền trước khi xét nội dung
- [ ] Mỗi căn cứ ghi rõ còn hiệu lực tại mốc thời gian của hồ sơ, kiểm ở đâu
- [ ] Mọi phép tính đã ghi rõ và gắn nhãn "tính toán, cần kiểm tra"
- [ ] Mỗi nhận định có tài liệu, trang
- [ ] Không có dữ liệu cá nhân trong câu tìm kiếm web hoặc phần gửi rộng

## Lỗi thường gặp (bổ sung khi dùng thật)
- Lấy ngày hiện tại thay cho ngày tiếp nhận hồ sơ để chọn văn bản áp dụng.
