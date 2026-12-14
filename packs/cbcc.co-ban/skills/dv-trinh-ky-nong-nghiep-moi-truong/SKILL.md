---
name: Đọc văn bản trình ký lĩnh vực nông nghiệp, môi trường, thiên tai, giảm nghèo
slug: dv-trinh-ky-nong-nghiep-moi-truong
description: "Rà văn bản nông nghiệp, môi trường, thủy lợi, thiên tai, giảm nghèo trình lãnh đạo UBND xã ký: đối tượng, mức hỗ trợ, thẩm quyền."
group: Lãnh đạo
version: 0.1.0
pham_vi: Toàn quốc, chính quyền địa phương 2 cấp; văn bản cấp tỉnh đọc từ hồ sơ công vụ
can_cu_kiem_tra: 2026-12-14
nguoi_duyet: Admin CBCC OS
---

# Đọc văn bản trình ký lĩnh vực nông nghiệp, môi trường, thiên tai, giảm nghèo

Lĩnh vực theo điểm c khoản 2 Điều 15 (Lĩnh vực Nông nghiệp và Môi trường, trừ đất đai) Nghị định 150/2025/NĐ-CP, sửa đổi, bổ sung bởi Nghị định 370/2025/NĐ-CP (hiệu lực 01/01/2026). Từ 01/01/2026, tỉnh quyết định số lượng và tên phòng chuyên môn cấp xã, nên tên phòng tham mưu ở đơn vị có thể khác; skill gắn với lĩnh vực, không gắn với tên phòng.

## Khi nào dùng
- Môi trường: đăng ký môi trường, thu gom rác, xử lý vi phạm; tài nguyên nước, bảo vệ khoáng sản chưa khai thác.
- Nông, lâm, thủy sản, thủy lợi, phát triển nông thôn, nông thôn mới, an toàn thực phẩm nông, lâm, thủy sản.
- Phòng chống thiên tai, hỗ trợ thiệt hại do thiên tai, dịch bệnh cây trồng, vật nuôi.
- Giảm nghèo: danh sách hộ nghèo, cận nghèo, hộ thoát nghèo; kinh tế hộ, trang trại, làng nghề.
- Đất đai dùng skill `dv-trinh-ky-dat-dai`.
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
- Luật Bảo vệ môi trường, Luật Tài nguyên nước, Luật Khoáng sản, Luật Phòng, chống thiên tai, Luật Thủy lợi, Luật Trồng trọt, Luật Chăn nuôi, Luật Thủy sản, Luật Lâm nghiệp và văn bản hướng dẫn
- Quy định về chuẩn nghèo và quy trình rà soát hộ nghèo, cận nghèo giai đoạn hiện hành
- Nghị định phân định thẩm quyền chính quyền địa phương 2 cấp ngành nông nghiệp và môi trường; quyết định mức hỗ trợ của tỉnh

## Các bước

### 1. Mốc thời gian
Xác định ngày tiếp nhận hồ sơ hoặc ngày phát sinh sự việc, ngày dự kiến ban hành. Chọn văn bản còn hiệu lực tại mốc đó; hồ sơ chuyển tiếp thì đọc quy định chuyển tiếp của văn bản mới, không đọc được thì ghi "CẦN XÁC MINH CĂN CỨ".

### 2. Thẩm quyền
Việc này thuộc UBND xã, Chủ tịch UBND xã, HĐND xã hay cấp tỉnh, theo phân định thẩm quyền và phân cấp đang áp dụng. Không thuộc xã hoặc chưa xác định: dừng, đề xuất "Trả lại" hoặc "Chuyển cấp có thẩm quyền".

### 3. Bảng kiểm nội dung (mỗi dòng ghi tài liệu, trang)
| # | Điểm kiểm | Cách kiểm |
|---|---|---|
| 1 | Thẩm quyền | Việc thuộc UBND xã hay Chủ tịch xã, hay cấp tỉnh |
| 2 | Đối tượng | Từng hộ, từng cơ sở đúng tiêu chí; có biên bản đánh giá thiệt hại hoặc phiếu rà soát |
| 3 | Bình xét, công khai | Danh sách đã qua họp bình xét, niêm yết công khai, xử lý ý kiến |
| 4 | Mức hỗ trợ | Mức lấy từ văn bản trong kho, đúng thời điểm áp dụng; tổng tiền cộng khớp |
| 5 | Đăng ký môi trường | Cơ sở thuộc đối tượng đăng ký tại xã; nội dung đăng ký đủ |
| 6 | Xử phạt môi trường | Thẩm quyền, thời hạn, mức phạt theo nghị định trong kho; biện pháp khắc phục cụ thể |

### 4. Trả về cho agent
Kết quả từng dòng: `đạt` / `chưa đạt` / `chưa đủ dữ liệu`, kèm vị trí trong hồ sơ. Agent ghép vào Phiếu trình ký nhanh.

## Dấu hiệu phải nêu ngay trong "Điểm lãnh đạo cần biết"
- Danh sách hỗ trợ có hộ không đủ tiêu chí hoặc trùng chế độ.
- Chưa niêm yết công khai danh sách.
- Mức hỗ trợ không có căn cứ trong kho.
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
