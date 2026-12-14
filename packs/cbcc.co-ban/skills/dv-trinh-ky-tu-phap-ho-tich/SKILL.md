---
name: Đọc văn bản trình ký lĩnh vực tư pháp, hộ tịch, chứng thực
slug: dv-trinh-ky-tu-phap-ho-tich
description: "Rà văn bản tư pháp, hộ tịch, chứng thực, xử lý vi phạm hành chính, văn bản QPPL của xã trình lãnh đạo ký: thẩm quyền, điều kiện, giấy tờ."
group: Lãnh đạo
version: 0.1.0
pham_vi: Toàn quốc, chính quyền địa phương 2 cấp; văn bản cấp tỉnh đọc từ hồ sơ công vụ
can_cu_kiem_tra: 2026-12-14
nguoi_duyet: Admin CBCC OS
---

# Đọc văn bản trình ký lĩnh vực tư pháp, hộ tịch, chứng thực

Lĩnh vực theo điểm b khoản 1 Điều 15 (Lĩnh vực Tư pháp) Nghị định 150/2025/NĐ-CP, sửa đổi, bổ sung bởi Nghị định 370/2025/NĐ-CP (hiệu lực 01/01/2026). Từ 01/01/2026, tỉnh quyết định số lượng và tên phòng chuyên môn cấp xã, nên tên phòng tham mưu ở đơn vị có thể khác; skill gắn với lĩnh vực, không gắn với tên phòng.

## Khi nào dùng
- Giấy tờ hộ tịch: khai sinh, kết hôn, khai tử, nhận cha, mẹ, con, thay đổi, cải chính, bổ sung hộ tịch, xác nhận tình trạng hôn nhân.
- Chứng thực bản sao, chữ ký, hợp đồng, giao dịch; nuôi con nuôi; hòa giải ở cơ sở; trợ giúp pháp lý.
- Dự thảo nghị quyết của HĐND, quyết định của UBND xã là văn bản quy phạm pháp luật; văn bản kiểm tra, xử lý văn bản.
- Quyết định xử phạt vi phạm hành chính nói chung (trình tự, thẩm quyền) khi chưa có skill lĩnh vực riêng.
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
- Luật Hộ tịch, Luật Hôn nhân và gia đình, Luật Nuôi con nuôi và văn bản hướng dẫn
- Nghị định về chứng thực; Luật Hòa giải ở cơ sở; Luật Trợ giúp pháp lý
- Luật Ban hành văn bản quy phạm pháp luật và nghị định hướng dẫn
- Luật Xử lý vi phạm hành chính và nghị định xử phạt của từng lĩnh vực

## Các bước

### 1. Mốc thời gian
Xác định ngày tiếp nhận hồ sơ hoặc ngày phát sinh sự việc, ngày dự kiến ban hành. Chọn văn bản còn hiệu lực tại mốc đó; hồ sơ chuyển tiếp thì đọc quy định chuyển tiếp của văn bản mới, không đọc được thì ghi "CẦN XÁC MINH CĂN CỨ".

### 2. Thẩm quyền
Việc này thuộc UBND xã, Chủ tịch UBND xã, HĐND xã hay cấp tỉnh, theo phân định thẩm quyền và phân cấp đang áp dụng. Không thuộc xã hoặc chưa xác định: dừng, đề xuất "Trả lại" hoặc "Chuyển cấp có thẩm quyền".

### 3. Bảng kiểm nội dung (mỗi dòng ghi tài liệu, trang)
| # | Điểm kiểm | Cách kiểm |
|---|---|---|
| 1 | Thẩm quyền theo nơi | Việc hộ tịch thuộc UBND xã nơi cư trú hoặc nơi xảy ra sự kiện; việc có yếu tố nước ngoài thuộc cấp nào |
| 2 | Giấy tờ đầu vào | Đủ giấy tờ theo thủ tục; thông tin khớp Cơ sở dữ liệu quốc gia về dân cư (không chép số định danh vào phiếu) |
| 3 | Điều kiện | Điều kiện kết hôn, nhận cha mẹ con, cải chính... đối chiếu đúng điều luật trong kho |
| 4 | Khớp sổ và giấy | Nội dung giấy tờ khớp sổ hộ tịch, tờ khai; họ tên, ngày tháng, quê quán không sai chính tả |
| 5 | Người ký, người thực hiện | Người ký giấy tờ hộ tịch, người thực hiện chứng thực đúng thẩm quyền, có ký thay hợp lệ |
| 6 | Văn bản QPPL | Có thẩm quyền ban hành, đã qua thẩm định hoặc tham mưu tư pháp, lấy ý kiến, đúng trình tự |
| 7 | Xử phạt | Người lập biên bản có thẩm quyền; còn thời hạn ra quyết định; mức phạt trong thẩm quyền Chủ tịch UBND xã |

### 4. Trả về cho agent
Kết quả từng dòng: `đạt` / `chưa đạt` / `chưa đủ dữ liệu`, kèm vị trí trong hồ sơ. Agent ghép vào Phiếu trình ký nhanh.

## Dấu hiệu phải nêu ngay trong "Điểm lãnh đạo cần biết"
- Việc hộ tịch không thuộc thẩm quyền UBND xã.
- Thông tin trên giấy khác tờ khai hoặc sổ.
- Dự thảo văn bản QPPL chưa qua thẩm định hoặc lấy ý kiến.
- Quyết định xử phạt quá thời hạn hoặc vượt thẩm quyền.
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
