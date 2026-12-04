---
name: Soạn báo cáo định kỳ
slug: dv-soan-bao-cao-dinh-ky
description: "Soạn dự thảo báo cáo tuần, tháng, quý, năm theo đề cương cấp trên; số liệu chỉ lấy từ kho số liệu có nguồn, so kỳ trước, kèm Phiếu tự kiểm tra."
group: Soạn thảo
version: 0.1.0
pham_vi: Toàn quốc
can_cu_kiem_tra: 2026-12-04
nguoi_duyet: Admin CBCC OS
---

# Soạn báo cáo định kỳ

## Khi nào dùng
- Người dùng nói: "soạn báo cáo tháng", "báo cáo quý gửi phường", "báo cáo theo công văn số ...", "tổng hợp kết quả tuần".
- Báo cáo do văn bản đến yêu cầu: chạy `dv-tiep-nhan-van-ban-den` trước để có hạn và đề cương.
- Không dùng cho báo cáo giao ban họp tuần (đó là skill tổng hợp giao ban), cũng không dùng cho báo cáo vụ việc đột xuất có yếu tố pháp lý phức tạp.

## Nguồn
- **Bắt buộc**:
  - Văn bản yêu cầu báo cáo: đề cương, biểu mẫu, kỳ báo cáo, thời gian chốt số liệu, hạn, nơi nhận.
  - Kho số liệu của đơn vị (`du-lieu/`, phiếu chỉ tiêu, phiếu nhiệm vụ) hoặc tệp số liệu người dùng đưa, có ghi người xác nhận.
  - Báo cáo cùng loại kỳ trước (`sources/03-van-ban-don-vi/`) để so sánh và giữ cách trình bày.
- **Tham khảo**:
  - Chỉ tiêu nghị quyết, kế hoạch năm của đơn vị.
  - Nghị định 09/2019/NĐ-CP về chế độ báo cáo của cơ quan hành chính nhà nước, và quy định chế độ báo cáo của tỉnh, thành phố.
  - Kết quả các phiếu nhiệm vụ (`javis_mytask` op=list).
- **Cấm**:
  - Số liệu không có nguồn, số liệu "ước" do AI tự tính khi văn bản không cho phép ước.
  - Số liệu của phòng, ban khác chưa được xác nhận.
  - Dữ liệu cá nhân của người dân (họ tên, số định danh, hoàn cảnh) vào phần nội dung báo cáo tổng hợp.
  - Tài liệu `muc_do: mat`.

## Hiệu lực căn cứ (kiểm tra ngày 2026-12-04, phải kiểm lại khi dùng)
- Nghị định 09/2019/NĐ-CP: đang được viện dẫn trong văn bản của Bộ Nội vụ năm 2026, chưa thấy văn bản thay thế.
- Thể thức báo cáo: Nghị định 30/2020/NĐ-CP (mẫu báo cáo ở Phụ lục III).
- Quy định riêng của tỉnh, thành phố về chế độ báo cáo định kỳ có thể đã được thay mới năm 2026: kiểm trong `sources/02-van-ban-cap-tren/`.

## Các bước

### 1. Chốt yêu cầu (nói lại trong 3-5 dòng, chờ người dùng xác nhận)
- Kỳ báo cáo và **thời gian chốt số liệu** (theo văn bản yêu cầu; không có thì hỏi).
- Đề cương bắt buộc (các mục, biểu mẫu kèm theo).
- Hạn nộp, nơi nhận, hình thức nộp.
- Người ký dự kiến (để chọn giọng văn và thể thức: báo cáo của UBND hay của phòng).

### 2. Gom số liệu (bảng nguồn)
Lập bảng cho từng chỉ tiêu. Mỗi dòng gồm: chỉ tiêu; đơn vị tính; kỳ này; kỳ trước; lũy kế; kế hoạch năm; **nguồn** (tệp, ngày, người xác nhận).
- Thiếu số thì để `[Cần bổ sung: ai cung cấp]`, không điền tạm.
- Số kỳ này và kỳ trước lệch bất thường (gấp đôi, giảm quá nửa): đánh dấu "cần kiểm lại số liệu".
- Tỷ lệ, tăng giảm: tính bằng phép tính thật (công cụ tính, sheet). Ghi công thức ở phụ lục số liệu.

### 3. Lập dàn ý theo đề cương
Theo đúng thứ tự mục của đề cương cấp trên. Không có đề cương thì dùng khung:
1. Tình hình, kết quả thực hiện
2. Tồn tại, hạn chế và nguyên nhân
3. Nhiệm vụ, giải pháp kỳ tới
4. Kiến nghị, đề xuất

Gửi dàn ý cho người dùng xác nhận trước khi viết (bước 2 của `dv-quy-trinh-du-thao`).

### 4. Viết dự thảo
- Mỗi nhận định có số liệu phải dẫn đúng số trong bảng nguồn. Không viết "tăng mạnh", "cơ bản hoàn thành" khi không có số đi kèm.
- So với kỳ trước, so với kế hoạch: nêu số tuyệt đối và tỷ lệ.
- Phần tồn tại, nguyên nhân: chỉ nêu điều có trong dữ liệu, ý kiến của phòng, ban, hoặc do người dùng nói. Phần AI đề xuất thêm ghi "(đề xuất của trợ lý, cần lãnh đạo cho ý kiến)".
- Kiến nghị gửi cấp trên: chỉ nêu khi người dùng có ý; AI không tự đề xuất xin kinh phí, xin cơ chế.
- Thể thức: theo mẫu báo cáo của Nghị định 30/2020/NĐ-CP, hoặc mẫu cấp trên kèm theo. Ghi chữ "DỰ THẢO" ở đầu.

### 5. Tự kiểm tra và giao
- Chạy `dv-kiem-tra-the-thuc` (đo tệp Word bằng `cbcc_kiem_the_thuc`).
- Căn cứ được viện dẫn: chạy `dv-kiem-tra-can-cu-tham-quyen`.
- Xuất tệp Word vào `exports/` (hoặc thư mục người dùng chỉ), kèm Phiếu tự kiểm tra ở cuối câu trả lời, không chèn phiếu vào tệp báo cáo.
- Không nộp, không gửi, không đưa lên hệ thống báo cáo: người dùng tự làm sau khi lãnh đạo duyệt.

## Phiếu tự kiểm tra (bắt buộc kèm mỗi dự thảo)
```
PHIẾU TỰ KIỂM TRA - Báo cáo [kỳ] (dự thảo ngày ..)
1. Căn cứ: văn bản yêu cầu [số ký hiệu] - [đã kiểm / chưa kiểm được]
2. Thẩm quyền: người ký dự kiến [..] - [theo quy chế / cần văn phòng xác nhận]
3. Thể thức: [kết quả dv-kiem-tra-the-thuc: n lỗi, m cần xem]
4. Nội dung, số liệu:
   - [x]/[y] chỉ tiêu có số và nguồn; còn thiếu: [..]
   - Số lệch bất thường cần kiểm lại: [..]
   - Đoạn do trợ lý đề xuất (cần lãnh đạo cho ý kiến): [..]
   - Đủ các mục của đề cương: [có / thiếu mục ..]
Chỗ trợ lý không chắc: [..]
Người hoàn thiện: [chuyên viên] - Người duyệt: [lãnh đạo]
```

## Lỗi thường gặp (bổ sung khi dùng thật)
- Nhầm thời gian chốt số liệu với ngày nộp báo cáo.
- Cộng lũy kế từ số đã làm tròn.
- Chép nguyên đoạn của báo cáo kỳ trước mà không sửa số.
