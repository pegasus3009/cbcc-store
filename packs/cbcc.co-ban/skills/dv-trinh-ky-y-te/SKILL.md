---
name: Đọc văn bản trình ký lĩnh vực y tế, bảo trợ xã hội, trẻ em, dân số, an toàn thực phẩm
slug: dv-trinh-ky-y-te
description: "Rà văn bản y tế, bảo trợ xã hội, trẻ em, dân số, an toàn thực phẩm, bảo hiểm y tế trình lãnh đạo UBND xã ký: đối tượng, mức hưởng, thẩm quyền."
group: Lãnh đạo
version: 0.1.0
pham_vi: Toàn quốc, chính quyền địa phương 2 cấp; văn bản cấp tỉnh đọc từ hồ sơ công vụ
can_cu_kiem_tra: 2026-12-14
nguoi_duyet: Admin CBCC OS
---

# Đọc văn bản trình ký lĩnh vực y tế, bảo trợ xã hội, trẻ em, dân số, an toàn thực phẩm

Lĩnh vực theo điểm d khoản 3 Điều 15 (Lĩnh vực Y tế) Nghị định 150/2025/NĐ-CP, sửa đổi, bổ sung bởi Nghị định 370/2025/NĐ-CP (hiệu lực 01/01/2026). Từ 01/01/2026, tỉnh quyết định số lượng và tên phòng chuyên môn cấp xã, nên tên phòng tham mưu ở đơn vị có thể khác; skill gắn với lĩnh vực, không gắn với tên phòng.

## Khi nào dùng
- Bảo trợ xã hội: trợ cấp xã hội hằng tháng, hỗ trợ mai táng, chăm sóc, nuôi dưỡng; bảo vệ trẻ em; bình đẳng, dân số.
- Phòng chống dịch, y tế dự phòng, trạm y tế; phòng chống tệ nạn xã hội (trừ cai nghiện ma túy).
- An toàn thực phẩm thuộc ngành y tế; bảo hiểm y tế (danh sách cấp thẻ cho đối tượng).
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
- Văn bản về chính sách trợ giúp xã hội cho đối tượng bảo trợ xã hội; Luật Trẻ em; Luật Dân số
- Luật Phòng, chống bệnh truyền nhiễm, Luật An toàn thực phẩm, Luật Bảo hiểm y tế, Luật Khám bệnh, chữa bệnh
- Nghị định phân định thẩm quyền chính quyền địa phương 2 cấp ngành y tế; quyết định mức trợ cấp của tỉnh

## Các bước

### 1. Mốc thời gian
Xác định ngày tiếp nhận hồ sơ hoặc ngày phát sinh sự việc, ngày dự kiến ban hành. Chọn văn bản còn hiệu lực tại mốc đó; hồ sơ chuyển tiếp thì đọc quy định chuyển tiếp của văn bản mới, không đọc được thì ghi "CẦN XÁC MINH CĂN CỨ".

### 2. Thẩm quyền
Việc này thuộc UBND xã, Chủ tịch UBND xã, HĐND xã hay cấp tỉnh, theo phân định thẩm quyền và phân cấp đang áp dụng. Không thuộc xã hoặc chưa xác định: dừng, đề xuất "Trả lại" hoặc "Chuyển cấp có thẩm quyền".

### 3. Bảng kiểm nội dung (mỗi dòng ghi tài liệu, trang)
| # | Điểm kiểm | Cách kiểm |
|---|---|---|
| 1 | Thẩm quyền | Việc thuộc Chủ tịch UBND xã theo quy định hiện hành |
| 2 | Đối tượng | Đúng diện hưởng; có hồ sơ xác nhận, biên bản họp xét duyệt |
| 3 | Mức và thời điểm hưởng | Mức lấy từ văn bản trong kho; thời điểm hưởng đúng quy định; không trùng chế độ khác |
| 4 | Trẻ em | Thông tin của trẻ được bảo mật; biện pháp can thiệp có kế hoạch, người chịu trách nhiệm |
| 5 | Dịch bệnh, an toàn thực phẩm | Có căn cứ chuyên môn, kết quả kiểm tra; biện pháp tương xứng |
| 6 | Danh sách bảo hiểm y tế | Không trùng thẻ; đúng nhóm đối tượng; tổng số khớp |

### 4. Trả về cho agent
Kết quả từng dòng: `đạt` / `chưa đạt` / `chưa đủ dữ liệu`, kèm vị trí trong hồ sơ. Agent ghép vào Phiếu trình ký nhanh.

## Dấu hiệu phải nêu ngay trong "Điểm lãnh đạo cần biết"
- Hưởng trùng chế độ hoặc sai thời điểm hưởng.
- Danh sách gửi rộng có thông tin trẻ em, sức khỏe.
- Biện pháp hạn chế quyền khi chưa có căn cứ chuyên môn.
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
