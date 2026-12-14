---
name: Đọc văn bản trình ký lĩnh vực đất đai
slug: dv-trinh-ky-dat-dai
description: "Rà văn bản đất đai trình lãnh đạo UBND xã ký: thẩm quyền, căn cứ theo ngày tiếp nhận, diện tích, chủ thể, nguồn gốc, công khai, rủi ro."
group: Lãnh đạo
version: 0.2.0
pham_vi: Toàn quốc, chính quyền địa phương 2 cấp; văn bản cấp tỉnh đọc từ hồ sơ công vụ
can_cu_kiem_tra: 2026-12-14
nguoi_duyet: Admin CBCC OS
---

# Đọc văn bản trình ký lĩnh vực đất đai

Lĩnh vực theo điểm c khoản 2 Điều 15 Nghị định 150/2025/NĐ-CP, sửa đổi, bổ sung bởi Nghị định 370/2025/NĐ-CP (phần đất đai; phần nông nghiệp, môi trường khác dùng skill `dv-trinh-ky-nong-nghiep-moi-truong`).

## Khi nào dùng
- Lãnh đạo UBND xã được trình ký văn bản đất đai: cấp Giấy chứng nhận lần đầu, đăng ký biến động thuộc thẩm quyền xã, thu hồi đất, giao đất, cho thuê đất, chuyển mục đích sử dụng đất, phương án bồi thường, hỗ trợ, tái định cư, quyết định xử phạt vi phạm hành chính về đất đai, biên bản hòa giải tranh chấp đất đai, văn bản xác nhận nguồn gốc, thời điểm sử dụng đất.
- Agent `tro-ly-lanh-dao-ubnd` tự gọi skill này khi văn bản thuộc lĩnh vực đất đai.
- Skill này giúp lãnh đạo đọc trước khi ký. Thẩm định hồ sơ đầy đủ là việc của công chức chuyên môn (agent thẩm định NN&MT nếu đơn vị có).

## Nguồn
- **Bắt buộc**:
  - Toàn bộ hồ sơ trình: tờ trình, phiếu thẩm tra hoặc thẩm định, biên bản xác minh, biên bản niêm yết và kết thúc niêm yết, bản đồ hoặc mảnh trích đo, đơn và giấy tờ của người sử dụng đất, dự thảo văn bản cần ký.
  - Văn bản quy phạm pháp luật về đất đai trong `sources/01-vbqppl/` có `tinh_trang` và `kiem_tra_hieu_luc`.
  - Quyết định phân cấp, ủy quyền, quyết định công bố thủ tục hành chính và quy định về hạn mức của cấp tỉnh trong `sources/02-van-ban-cap-tren/`.
  - Quy chế làm việc, văn bản phân công lãnh đạo trong `sources/04-chuc-nang-nhiem-vu/`.
- **Tham khảo**:
  - Cơ sở dữ liệu quốc gia về văn bản pháp luật, Công báo Chính phủ, Công báo của tỉnh, thành phố, Cổng dịch vụ công.
  - Kết quả thẩm định của agent chuyên ngành, wiki nghiệp vụ đơn vị.
- **Cấm dùng**:
  - Trí nhớ của model về số hiệu, điều, khoản, mức hạn mức, thời hạn niêm yết.
  - Bài tư vấn, diễn đàn làm căn cứ.
  - Tài liệu `muc_do: mat`.
  - Dữ liệu cá nhân của người khác ngoài hồ sơ đang xét; đưa họ tên, số thửa, địa chỉ vào câu tìm kiếm web.

## Căn cứ khung (kiểm tra ngày 2026-12-14, phải kiểm lại khi dùng)
| Văn bản | Dùng cho | Ghi chú hiệu lực |
|---|---|---|
| Luật Đất đai số 31/2024/QH15, đã sửa đổi, bổ sung nhiều lần (đến Luật số 147/2025/QH15) | Khung chung | Đọc bản hợp nhất mới nhất trong `sources/` |
| Nghị quyết số 254/2025/QH15 về tháo gỡ vướng mắc thi hành Luật Đất đai | Thu hồi đất, bảng giá đất và một số cơ chế đặc thù | Hiệu lực từ 01/01/2026 (một điểm hiệu lực từ 11/12/2025) |
| Nghị định số 49/2026/NĐ-CP hướng dẫn Nghị quyết 254/2025/QH15 | Phân cấp, phân quyền cho UBND cấp xã trong cấp Giấy chứng nhận | Hiệu lực từ 31/01/2026 |
| Nghị định số 151/2025/NĐ-CP | Phân định thẩm quyền chính quyền địa phương 2 cấp trong lĩnh vực đất đai | Đã được sửa đổi; đọc kèm văn bản sửa đổi |
| Luật Đất đai (sửa đổi) được Quốc hội thông qua ngày 21/11/2026 | Thay đổi khung từ 01/7/2027 | Chưa có hiệu lực; số hiệu cần cập nhật khi đăng Công báo. Quy định giá đất của Luật 2024 và Nghị quyết 254/2025/QH15 áp dụng đến hết 31/12/2027 |

Bảng là điểm xuất phát, không thay việc kiểm. `sources/` ghi khác và có `kiem_tra_hieu_luc` mới hơn thì theo `sources/` và báo Admin cập nhật skill.

## Các bước

### 1. Xác định loại việc và mốc thời gian
- Loại thủ tục, người nộp là cá nhân, hộ gia đình hay tổ chức, ngày tiếp nhận hồ sơ.
- Mốc chuyển tiếp: hồ sơ tiếp nhận trước khi văn bản mới có hiệu lực thì áp dụng quy định chuyển tiếp của chính văn bản mới (ví dụ hồ sơ tiếp nhận trước 31/01/2026 khi đối chiếu Nghị định 49/2026/NĐ-CP; hồ sơ còn dở dang qua 01/7/2027). Chỉ dẫn điều khoản chuyển tiếp khi đã đọc được.

### 2. Thẩm quyền
- Việc này thuộc UBND xã, Chủ tịch UBND xã, hay cấp tỉnh; căn cứ phân định, phân cấp và quyết định ủy quyền của tỉnh (nếu có).
- Không thuộc xã hoặc chưa xác định: dừng, đề xuất "Trả lại" hoặc "Chuyển cấp có thẩm quyền".

### 3. Bảng kiểm nội dung (mỗi dòng ghi tài liệu, trang)
| # | Điểm kiểm | Cách kiểm |
|---|---|---|
| 1 | Diện tích | Cộng các phần có bằng tổng không; tổng đề nghị khớp mảnh trích đo, biên bản, dự thảo; giải thích chênh lệch so với giấy tờ cũ |
| 2 | Chủ thể sử dụng đất | Cá nhân hay hộ gia đình, sử dụng riêng hay chung; tên trên mọi tài liệu thống nhất |
| 3 | Nguồn gốc, thời điểm sử dụng | Có giấy tờ hay xác nhận; mốc thời điểm khớp giữa các tài liệu; phần đất giáp ranh có nguồn gốc riêng không |
| 4 | Quy hoạch, tranh chấp | Phù hợp quy hoạch sử dụng đất; có đơn tranh chấp, khiếu nại đang giải quyết không |
| 5 | Công khai | Có biên bản niêm yết và kết thúc niêm yết; thời gian niêm yết đủ theo quy định đang áp dụng; có ý kiến phản ánh không |
| 6 | Giấy chứng nhận đã cấp trước | Có Giấy chứng nhận cấp nhầm, chồng lấn với thửa liền kề không; đã thu hồi, chỉnh lý chưa |
| 7 | Hạn mức, nghĩa vụ tài chính | Áp dụng hạn mức của tỉnh đúng thời điểm; nghĩa vụ tài chính đã xác định hoặc ghi nợ |
| 8 | Biên bản | Đủ chữ ký, họ tên người tham gia thống nhất giữa bản ký và bản đánh máy, ngày tháng hợp lý |

### 4. Trả về cho agent
Kết quả từng dòng: `đạt` / `chưa đạt` / `chưa đủ dữ liệu`, kèm vị trí trong hồ sơ. Agent ghép vào Phiếu trình ký nhanh.

## Dấu hiệu phải nêu ngay trong "Điểm lãnh đạo cần biết"
- Tổng diện tích không khớp phép cộng hoặc không khớp mảnh trích đo.
- Từng có Giấy chứng nhận cấp nhầm hoặc chồng lấn ranh giới thửa liền kề.
- Họ tên, ngày tháng trong biên bản không thống nhất; mốc xác minh trước ngày của văn bản được viện dẫn.
- Hồ sơ chuyển tiếp mà dự thảo viện dẫn văn bản đã hết hiệu lực hoặc chưa có hiệu lực.
- Có tranh chấp, khiếu nại đang giải quyết.

## Nguyên tắc
- Không kết luận "đủ điều kiện" khi còn dòng "chưa đủ dữ liệu" ở mục 1, 2, 3 hoặc 6.
- "Chưa kiểm được" là kết quả hợp lệ, phải nói thẳng.
- Không bịa số hiệu, điều, khoản, mức hạn mức, số ngày niêm yết.

## Phiếu tự kiểm tra
- [ ] Đã xác định thẩm quyền trước khi xét nội dung
- [ ] Mỗi căn cứ ghi rõ còn hiệu lực tại ngày tiếp nhận, kiểm ở đâu
- [ ] Mọi phép cộng diện tích đã ghi rõ và gắn nhãn "tính toán, cần kiểm tra"
- [ ] Mỗi nhận định có tài liệu, trang
- [ ] Không có dữ liệu cá nhân trong câu tìm kiếm web

## Lỗi thường gặp (bổ sung khi dùng thật)
- Lấy ngày hiện tại thay cho ngày tiếp nhận hồ sơ để chọn văn bản áp dụng.
- Chỉ viện dẫn Nghị định 151/2025/NĐ-CP mà bỏ sót văn bản sửa đổi.
