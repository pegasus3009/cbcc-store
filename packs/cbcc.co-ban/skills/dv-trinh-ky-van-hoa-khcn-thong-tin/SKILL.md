---
name: Đọc văn bản trình ký lĩnh vực văn hóa, thể thao, du lịch, khoa học, thông tin, chuyển đổi số
slug: dv-trinh-ky-van-hoa-khcn-thong-tin
description: "Rà văn bản văn hóa, thể thao, du lịch, quảng cáo, thông tin cơ sở, khoa học, chuyển đổi số trình lãnh đạo UBND xã ký: thẩm quyền, nội dung."
group: Lãnh đạo
version: 0.1.0
pham_vi: Toàn quốc, chính quyền địa phương 2 cấp; văn bản cấp tỉnh đọc từ hồ sơ công vụ
can_cu_kiem_tra: 2026-12-14
nguoi_duyet: Admin CBCC OS
---

# Đọc văn bản trình ký lĩnh vực văn hóa, thể thao, du lịch, khoa học, thông tin, chuyển đổi số

Lĩnh vực theo điểm c khoản 3 Điều 15 (Lĩnh vực Văn hóa, Khoa học và Thông tin, đã sửa đổi bởi NĐ 370/2025/NĐ-CP) Nghị định 150/2025/NĐ-CP, sửa đổi, bổ sung bởi Nghị định 370/2025/NĐ-CP (hiệu lực 01/01/2026). Từ 01/01/2026, tỉnh quyết định số lượng và tên phòng chuyên môn cấp xã, nên tên phòng tham mưu ở đơn vị có thể khác; skill gắn với lĩnh vực, không gắn với tên phòng.

## Khi nào dùng
- Lễ hội, biểu diễn, hoạt động văn hóa, thể thao; di tích; gia đình; danh hiệu văn hóa.
- Quảng cáo ngoài trời, băng rôn, biển hiệu; in ấn; thông tin cơ sở, đài truyền thanh, bản tin.
- Du lịch; khoa học, công nghệ, đổi mới sáng tạo; sở hữu trí tuệ; tiêu chuẩn, đo lường, chất lượng.
- Bưu chính, ứng dụng công nghệ thông tin, chính quyền số, chuyển đổi số, hạ tầng thông tin (an toàn thông tin, an ninh mạng không thuộc lĩnh vực này).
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
- Luật Di sản văn hóa, Luật Quảng cáo, Luật Thể dục, thể thao, Luật Du lịch, Luật Báo chí và văn bản hướng dẫn về lễ hội, biểu diễn
- Luật Khoa học, công nghệ và đổi mới sáng tạo, Luật Chuyển đổi số và văn bản hướng dẫn
- Quy hoạch quảng cáo ngoài trời, quy định về danh hiệu văn hóa của tỉnh

## Các bước

### 1. Mốc thời gian
Xác định ngày tiếp nhận hồ sơ hoặc ngày phát sinh sự việc, ngày dự kiến ban hành. Chọn văn bản còn hiệu lực tại mốc đó; hồ sơ chuyển tiếp thì đọc quy định chuyển tiếp của văn bản mới, không đọc được thì ghi "CẦN XÁC MINH CĂN CỨ".

### 2. Thẩm quyền
Việc này thuộc UBND xã, Chủ tịch UBND xã, HĐND xã hay cấp tỉnh, theo phân định thẩm quyền và phân cấp đang áp dụng. Không thuộc xã hoặc chưa xác định: dừng, đề xuất "Trả lại" hoặc "Chuyển cấp có thẩm quyền".

### 3. Bảng kiểm nội dung (mỗi dòng ghi tài liệu, trang)
| # | Điểm kiểm | Cách kiểm |
|---|---|---|
| 1 | Thẩm quyền | Việc thuộc xã theo phân định thẩm quyền; lễ hội, biểu diễn phải đăng ký hay thông báo |
| 2 | Nội dung | Nội dung chương trình, quảng cáo, bản tin không vi phạm điều cấm; có duyệt nội dung khi bắt buộc |
| 3 | Địa điểm, thời gian | Phù hợp quy hoạch quảng cáo; có phương án an ninh trật tự, phòng cháy, giao thông khi tổ chức đông người |
| 4 | Danh hiệu | Đúng tiêu chuẩn, có biên bản bình xét; không công nhận trùng |
| 5 | Chuyển đổi số, công nghệ thông tin | Có trong kế hoạch, dự toán; an toàn thông tin phối hợp cơ quan có thẩm quyền |

### 4. Trả về cho agent
Kết quả từng dòng: `đạt` / `chưa đạt` / `chưa đủ dữ liệu`, kèm vị trí trong hồ sơ. Agent ghép vào Phiếu trình ký nhanh.

## Dấu hiệu phải nêu ngay trong "Điểm lãnh đạo cần biết"
- Tổ chức sự kiện đông người thiếu phương án an ninh, phòng cháy.
- Quảng cáo ngoài quy hoạch.
- Danh hiệu văn hóa không qua bình xét.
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
