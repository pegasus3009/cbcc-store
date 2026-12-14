---
name: Đọc văn bản trình ký lĩnh vực tài chính, ngân sách, kế hoạch, đầu tư
slug: dv-trinh-ky-tai-chinh-ke-hoach
description: "Rà văn bản tài chính, ngân sách, đầu tư công, tài sản công, hộ kinh doanh trình lãnh đạo UBND xã ký: dự toán, thẩm quyền, số liệu."
group: Lãnh đạo
version: 0.1.0
pham_vi: Toàn quốc, chính quyền địa phương 2 cấp; văn bản cấp tỉnh đọc từ hồ sơ công vụ
can_cu_kiem_tra: 2026-12-14
nguoi_duyet: Admin CBCC OS
---

# Đọc văn bản trình ký lĩnh vực tài chính, ngân sách, kế hoạch, đầu tư

Lĩnh vực theo điểm a khoản 2 Điều 15 (Lĩnh vực Tài chính - Kế hoạch) Nghị định 150/2025/NĐ-CP, sửa đổi, bổ sung bởi Nghị định 370/2025/NĐ-CP (hiệu lực 01/01/2026). Từ 01/01/2026, tỉnh quyết định số lượng và tên phòng chuyên môn cấp xã, nên tên phòng tham mưu ở đơn vị có thể khác; skill gắn với lĩnh vực, không gắn với tên phòng.

## Khi nào dùng
- Dự toán, phân bổ, điều chỉnh dự toán, quyết toán ngân sách xã; quyết định chi, tạm ứng, công khai ngân sách.
- Mua sắm, điều chuyển, thanh lý tài sản công; lựa chọn nhà thầu.
- Kế hoạch đầu tư công, chủ trương đầu tư, quyết định đầu tư dự án thuộc thẩm quyền xã.
- Đăng ký hộ kinh doanh, tổ hợp tác, hợp tác xã; báo cáo thống kê.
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
- Luật Ngân sách nhà nước, Luật Đầu tư công, Luật Quản lý, sử dụng tài sản công, Luật Đấu thầu và văn bản hướng dẫn
- Nghị quyết của HĐND tỉnh về phân cấp nguồn thu, nhiệm vụ chi, định mức phân bổ; nghị quyết dự toán của HĐND xã
- Quy định về chế độ, tiêu chuẩn, định mức chi và phân cấp quản lý tài sản công của tỉnh
- Quy định về đăng ký hộ kinh doanh, hợp tác xã

## Các bước

### 1. Mốc thời gian
Xác định ngày tiếp nhận hồ sơ hoặc ngày phát sinh sự việc, ngày dự kiến ban hành. Chọn văn bản còn hiệu lực tại mốc đó; hồ sơ chuyển tiếp thì đọc quy định chuyển tiếp của văn bản mới, không đọc được thì ghi "CẦN XÁC MINH CĂN CỨ".

### 2. Thẩm quyền
Việc này thuộc UBND xã, Chủ tịch UBND xã, HĐND xã hay cấp tỉnh, theo phân định thẩm quyền và phân cấp đang áp dụng. Không thuộc xã hoặc chưa xác định: dừng, đề xuất "Trả lại" hoặc "Chuyển cấp có thẩm quyền".

### 3. Bảng kiểm nội dung (mỗi dòng ghi tài liệu, trang)
| # | Điểm kiểm | Cách kiểm |
|---|---|---|
| 1 | Có trong dự toán | Khoản chi có trong dự toán đã được HĐND quyết định hoặc đã điều chỉnh đúng thẩm quyền |
| 2 | Thẩm quyền | Việc thuộc HĐND, UBND tập thể hay Chủ tịch UBND quyết định theo phân cấp |
| 3 | Nguồn và mục chi | Đúng nguồn vốn, đúng mục chi; không dùng nguồn có mục tiêu cho việc khác |
| 4 | Định mức, tiêu chuẩn | Mức chi trong định mức, tiêu chuẩn đang áp dụng; ghi rõ văn bản định mức |
| 5 | Số liệu | Cộng, trừ khớp; khớp số dư Kho bạc, sổ kế toán, biểu kèm theo; số tự tính gắn nhãn "tính toán, cần kiểm tra" |
| 6 | Trình tự đầu tư, mua sắm | Đủ bước: chủ trương, quyết định đầu tư, thẩm định, lựa chọn nhà thầu đúng hình thức |
| 7 | Công khai | Nội dung phải công khai theo quy định đã có kế hoạch công khai |
| 8 | Hộ kinh doanh | Hồ sơ đủ; ngành nghề có điều kiện đã có giấy tờ; tên không trùng |

### 4. Trả về cho agent
Kết quả từng dòng: `đạt` / `chưa đạt` / `chưa đủ dữ liệu`, kèm vị trí trong hồ sơ. Agent ghép vào Phiếu trình ký nhanh.

## Dấu hiệu phải nêu ngay trong "Điểm lãnh đạo cần biết"
- Chi ngoài dự toán hoặc sai nguồn.
- Tổng các khoản không khớp số tổng hoặc số Kho bạc.
- Quyết định đầu tư khi chưa có chủ trương đầu tư.
- Chia nhỏ gói thầu để chỉ định thầu.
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
