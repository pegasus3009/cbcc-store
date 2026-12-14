---
name: Đọc văn bản trình ký lĩnh vực nội vụ, cán bộ, thi đua, tôn giáo, lao động, người có công
slug: dv-trinh-ky-noi-vu
description: "Rà văn bản nội vụ trình lãnh đạo UBND xã ký: cán bộ, công chức, thi đua khen thưởng, tôn giáo, lao động, người có công; thẩm quyền, quy trình."
group: Lãnh đạo
version: 0.1.0
pham_vi: Toàn quốc, chính quyền địa phương 2 cấp; văn bản cấp tỉnh đọc từ hồ sơ công vụ
can_cu_kiem_tra: 2026-12-14
nguoi_duyet: Admin CBCC OS
---

# Đọc văn bản trình ký lĩnh vực nội vụ, cán bộ, thi đua, tôn giáo, lao động, người có công

Lĩnh vực theo điểm a khoản 3 Điều 15 (Lĩnh vực Nội vụ) Nghị định 150/2025/NĐ-CP, sửa đổi, bổ sung bởi Nghị định 370/2025/NĐ-CP (hiệu lực 01/01/2026). Từ 01/01/2026, tỉnh quyết định số lượng và tên phòng chuyên môn cấp xã, nên tên phòng tham mưu ở đơn vị có thể khác; skill gắn với lĩnh vực, không gắn với tên phòng.

## Khi nào dùng
- Tuyển dụng, nâng lương, điều động, bổ nhiệm, đánh giá, xếp loại, kỷ luật cán bộ, công chức, viên chức theo phân cấp.
- Thi đua, khen thưởng: giấy khen của Chủ tịch UBND xã, tờ trình đề nghị cấp trên khen thưởng.
- Tổ chức bộ máy, cải cách hành chính, văn thư, lưu trữ, hội, thanh niên, bình đẳng giới.
- Lao động, việc làm, bảo hiểm xã hội, người có công; dân tộc, tôn giáo (đăng ký, thông báo hoạt động tôn giáo).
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
- Luật Cán bộ, công chức, Luật Viên chức và nghị định về tuyển dụng, đánh giá, xử lý kỷ luật
- Luật Thi đua, khen thưởng và nghị định hướng dẫn; quy chế thi đua, khen thưởng của tỉnh và của xã
- Luật Tín ngưỡng, tôn giáo; pháp lệnh và nghị định về ưu đãi người có công; văn bản về lao động, việc làm
- Quyết định phân cấp quản lý cán bộ, công chức, viên chức của tỉnh

## Các bước

### 1. Mốc thời gian
Xác định ngày tiếp nhận hồ sơ hoặc ngày phát sinh sự việc, ngày dự kiến ban hành. Chọn văn bản còn hiệu lực tại mốc đó; hồ sơ chuyển tiếp thì đọc quy định chuyển tiếp của văn bản mới, không đọc được thì ghi "CẦN XÁC MINH CĂN CỨ".

### 2. Thẩm quyền
Việc này thuộc UBND xã, Chủ tịch UBND xã, HĐND xã hay cấp tỉnh, theo phân định thẩm quyền và phân cấp đang áp dụng. Không thuộc xã hoặc chưa xác định: dừng, đề xuất "Trả lại" hoặc "Chuyển cấp có thẩm quyền".

### 3. Bảng kiểm nội dung (mỗi dòng ghi tài liệu, trang)
| # | Điểm kiểm | Cách kiểm |
|---|---|---|
| 1 | Thẩm quyền theo phân cấp | Chủ tịch UBND xã có thẩm quyền quyết định việc này theo phân cấp của tỉnh không |
| 2 | Tiêu chuẩn, điều kiện | Người được bổ nhiệm, nâng lương, khen thưởng đủ tiêu chuẩn, thời gian; có hồ sơ chứng minh |
| 3 | Quy trình | Có họp, biểu quyết tập thể, lấy ý kiến khi quy định yêu cầu; biên bản đủ |
| 4 | Kỷ luật | Còn thời hiệu; có hội đồng kỷ luật khi bắt buộc; người bị kỷ luật đã được giải trình; hình thức đúng khung |
| 5 | Khen thưởng | Đúng đối tượng, tiêu chuẩn, tỷ lệ; không khen trùng một thành tích; hồ sơ đề nghị đủ |
| 6 | Người có công, lao động | Hồ sơ đủ, đã xác minh; mức hưởng, thời điểm hưởng lấy từ văn bản trong kho |
| 7 | Tôn giáo | Đúng loại thủ tục (đăng ký hay thông báo), còn trong thời hạn trả lời; lý do từ chối có căn cứ |
| 8 | Dữ liệu cá nhân | Không đưa thông tin sức khỏe, gia đình, kỷ luật vào phần gửi rộng |

### 4. Trả về cho agent
Kết quả từng dòng: `đạt` / `chưa đạt` / `chưa đủ dữ liệu`, kèm vị trí trong hồ sơ. Agent ghép vào Phiếu trình ký nhanh.

## Dấu hiệu phải nêu ngay trong "Điểm lãnh đạo cần biết"
- Quyết định nhân sự vượt phân cấp.
- Kỷ luật khi đã hết thời hiệu hoặc chưa cho giải trình.
- Khen thưởng trùng thành tích hoặc vượt tỷ lệ.
- Quá thời hạn trả lời việc tôn giáo.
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
