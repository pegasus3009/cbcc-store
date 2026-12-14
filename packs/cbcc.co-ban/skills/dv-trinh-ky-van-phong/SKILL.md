---
name: Đọc văn bản trình ký lĩnh vực văn phòng, tiếp công dân, khiếu nại, tố cáo
slug: dv-trinh-ky-van-phong
description: "Rà văn bản văn phòng, tiếp công dân, khiếu nại, tố cáo, phòng chống tham nhũng trình lãnh đạo UBND xã ký: thẩm quyền, thời hạn, chứng cứ."
group: Lãnh đạo
version: 0.1.0
pham_vi: Toàn quốc, chính quyền địa phương 2 cấp; văn bản cấp tỉnh đọc từ hồ sơ công vụ
can_cu_kiem_tra: 2026-12-14
nguoi_duyet: Admin CBCC OS
---

# Đọc văn bản trình ký lĩnh vực văn phòng, tiếp công dân, khiếu nại, tố cáo

Lĩnh vực theo điểm a khoản 1 Điều 15 (Lĩnh vực Văn phòng, đã sửa đổi bởi NĐ 370/2025/NĐ-CP) Nghị định 150/2025/NĐ-CP, sửa đổi, bổ sung bởi Nghị định 370/2025/NĐ-CP (hiệu lực 01/01/2026). Từ 01/01/2026, tỉnh quyết định số lượng và tên phòng chuyên môn cấp xã, nên tên phòng tham mưu ở đơn vị có thể khác; skill gắn với lĩnh vực, không gắn với tên phòng.

## Khi nào dùng
- Chương trình, kế hoạch công tác, lịch công tác, thông báo kết luận cuộc họp của UBND, Chủ tịch UBND.
- Quyết định thụ lý hoặc không thụ lý, quyết định giải quyết khiếu nại, kết luận nội dung tố cáo, văn bản trả lời, hướng dẫn, chuyển đơn.
- Kế hoạch, báo cáo phòng chống tham nhũng, tiêu cực; văn bản về kê khai, công khai tài sản, thu nhập.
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
- Luật Tiếp công dân, Luật Khiếu nại, Luật Tố cáo, Luật Phòng, chống tham nhũng và các nghị định hướng dẫn (bản đang có hiệu lực)
- Quy chế làm việc của UBND xã và quy chế tiếp công dân của đơn vị
- Văn bản của tỉnh về tiếp công dân, xử lý đơn, phân cấp giải quyết khiếu nại, tố cáo

## Các bước

### 1. Mốc thời gian
Xác định ngày tiếp nhận hồ sơ hoặc ngày phát sinh sự việc, ngày dự kiến ban hành. Chọn văn bản còn hiệu lực tại mốc đó; hồ sơ chuyển tiếp thì đọc quy định chuyển tiếp của văn bản mới, không đọc được thì ghi "CẦN XÁC MINH CĂN CỨ".

### 2. Thẩm quyền
Việc này thuộc UBND xã, Chủ tịch UBND xã, HĐND xã hay cấp tỉnh, theo phân định thẩm quyền và phân cấp đang áp dụng. Không thuộc xã hoặc chưa xác định: dừng, đề xuất "Trả lại" hoặc "Chuyển cấp có thẩm quyền".

### 3. Bảng kiểm nội dung (mỗi dòng ghi tài liệu, trang)
| # | Điểm kiểm | Cách kiểm |
|---|---|---|
| 1 | Thẩm quyền giải quyết | Đơn thuộc thẩm quyền Chủ tịch UBND xã hay cơ quan khác; nội dung đã được giải quyết trước đó chưa |
| 2 | Thời hiệu, thời hạn | Đơn còn thời hiệu không; thời hạn thụ lý, giải quyết tính đúng theo luật đang áp dụng (đọc từ kho) |
| 3 | Đối thoại, xác minh | Khiếu nại: đã đối thoại chưa, có biên bản; tố cáo: có kế hoạch, kết quả xác minh, chứng cứ kèm theo |
| 4 | Xung đột lợi ích | Người giải quyết, người xác minh không phải người bị khiếu nại, tố cáo hoặc người có liên quan |
| 5 | Bảo vệ người tố cáo | Văn bản không làm lộ họ tên, địa chỉ, bút tích người tố cáo ở nơi không cần thiết |
| 6 | Kết luận khớp chứng cứ | Mỗi kết luận dẫn về tài liệu xác minh cụ thể; không kết luận vượt phạm vi đơn |
| 7 | Quyền tiếp theo | Quyết định ghi quyền khiếu nại tiếp hoặc khởi kiện, nơi nhận đúng (người khiếu nại, cơ quan liên quan) |

### 4. Trả về cho agent
Kết quả từng dòng: `đạt` / `chưa đạt` / `chưa đủ dữ liệu`, kèm vị trí trong hồ sơ. Agent ghép vào Phiếu trình ký nhanh.

## Dấu hiệu phải nêu ngay trong "Điểm lãnh đạo cần biết"
- Đơn không thuộc thẩm quyền xã mà dự thảo vẫn giải quyết.
- Quá thời hạn giải quyết hoặc hết thời hiệu.
- Người giải quyết có liên quan đến nội dung đơn.
- Văn bản gửi rộng làm lộ danh tính người tố cáo.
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
