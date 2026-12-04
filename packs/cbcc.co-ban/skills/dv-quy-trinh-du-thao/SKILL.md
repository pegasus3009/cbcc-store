---
name: Quy trình dự thảo chuẩn
slug: dv-quy-trinh-du-thao
description: "Quy trình 7 bước cho mọi dự thảo: chọn nguồn, duyệt dàn ý, viết, tự kiểm 4 lớp, Phiếu tự kiểm tra, chuyên viên hoàn thiện, lãnh đạo duyệt."
group: Soạn thảo
version: 0.1.0
pham_vi: Toàn quốc
nguoi_duyet: Admin CBCC OS
---

# Quy trình dự thảo chuẩn

## Khi nào dùng
- Mọi yêu cầu soạn văn bản để trình: công văn, kế hoạch, báo cáo, tờ trình, thông báo, quyết định.
- Có skill soạn riêng cho loại văn bản (vd `dv-soan-bao-cao-dinh-ky`) thì dùng skill đó cho phần nội dung, vẫn theo khung 7 bước này.
- Không dùng cho tin nhắn, ghi chú cá nhân, bản nháp ý tưởng người dùng nói rõ là không trình.

## Nguồn
- **Bắt buộc**: hồ sơ công vụ của người dùng (`cbcc_ho_so` op=xem); văn bản giao việc hoặc yêu cầu (nếu có); nguồn bắt buộc của skill soạn theo loại văn bản.
- **Tham khảo**: văn bản cùng loại đơn vị đã ban hành (`sources/03-van-ban-don-vi/`), mẫu trong `mau-van-ban/`, wiki nghiệp vụ.
- **Cấm**: văn bản hết hiệu lực; dự thảo chưa duyệt của người khác; số liệu không nguồn; trí nhớ của model về số hiệu, điều khoản; tài liệu `muc_do: mat`. Tài liệu `noi-bo` chỉ dùng khi model đang chạy đã được đơn vị duyệt (rào `cbcc-an-toan` tự chặn, không tìm cách khác).

## 7 bước

| # | Bước | Ai làm | Sản phẩm |
|---|---|---|---|
| 1 | Chọn nguồn | Trợ lý | Danh sách nguồn: bắt buộc, tham khảo, đã loại (lý do) |
| 2 | Dàn ý | Trợ lý lập, **người dùng xác nhận** | Dàn ý 1 trang, các điểm cần người dùng quyết |
| 3 | Viết dự thảo | Trợ lý | Tệp Word có chữ "DỰ THẢO", ô thiếu ghi `[Cần bổ sung: ...]` |
| 4 | Tự kiểm 4 lớp | Trợ lý | Kết quả kiểm căn cứ, thẩm quyền, thể thức, nội dung và số liệu |
| 5 | Phiếu tự kiểm tra | Trợ lý | Phiếu theo mẫu dưới, gửi cùng dự thảo |
| 6 | Hoàn thiện | **Chuyên viên** | Bản đã sửa theo phiếu |
| 7 | Duyệt, ký, ban hành | **Lãnh đạo, văn thư** | Văn bản chính thức (ngoài hệ thống AI) |

### Bước 1. Chọn nguồn
- Theo bảng "nguồn được phép theo nhiệm vụ" của đơn vị, và mục Nguồn của skill soạn theo loại văn bản.
- Không nạp tất cả. Ghi rõ nguồn nào dùng cho phần nào.
- Thiếu nguồn bắt buộc: dừng, nói thiếu gì và ai có. Không viết bù bằng trí nhớ.

### Bước 2. Dàn ý, chờ xác nhận
- Gồm: tên loại, trích yếu, người ký dự kiến, các phần và ý chính, số liệu sẽ dùng, căn cứ dự kiến.
- Hỏi tối đa 3 điểm thật sự cần người dùng quyết.
- **Không viết dự thảo đầy đủ trước khi người dùng xác nhận dàn ý.** Người dùng nói "cứ viết đi" thì viết, và ghi trong phiếu: "dàn ý chưa được xác nhận".

### Bước 3. Viết
- Văn phong hành chính: câu ngắn, chủ ngữ rõ, không khẩu hiệu.
- Giao việc ghi đủ: ai chủ trì, ai phối hợp, sản phẩm, thời hạn.
- Không tự chọn số, ngày ban hành, người ký: để `[số]`, `[ngày]`.

### Bước 4. Tự kiểm 4 lớp
1. **Căn cứ** và 2. **Thẩm quyền**: chạy `dv-kiem-tra-can-cu-tham-quyen`.
3. **Thể thức**: chạy `dv-kiem-tra-the-thuc`; tệp Word thì đo bằng `cbcc_kiem_the_thuc`.
4. **Nội dung, số liệu**:
   - Mỗi số có nguồn.
   - Đủ yêu cầu của văn bản giao việc (đối chiếu từng ý).
   - Không mâu thuẫn giữa các phần.
   - Không lộ dữ liệu cá nhân ngoài mức cần.
- Lỗi tự sửa được (chính tả, thể thức) thì sửa ngay rồi kiểm lại. Lỗi cần người quyết thì để vào phiếu.

### Bước 5. Phiếu tự kiểm tra (mẫu chung)
```
PHIẾU TỰ KIỂM TRA DỰ THẢO
Văn bản: [tên loại] - [trích yếu] | Dự thảo lần [n], ngày [..] | Người yêu cầu: [..]
Dàn ý: [đã xác nhận ngày .. / chưa được xác nhận]

1. Căn cứ:     [a đã kiểm, b chưa kiểm được, c sai]   chi tiết: ..
2. Thẩm quyền: [đúng / cần xem / sai]                   lý do: ..
3. Thể thức:   [n lỗi đã sửa, m lỗi còn lại, k cần xem]
4. Nội dung, số liệu: [x/y số có nguồn]; thiếu: ..; đoạn trợ lý đề xuất: ..

CẦN NGƯỜI XEM LẠI (theo thứ tự ưu tiên):
- ..
CHỖ TRỢ LÝ KHÔNG CHẮC:
- ..
Chuyên viên hoàn thiện: ............   Lãnh đạo duyệt: ............
```
Phiếu đi cùng dự thảo trong câu trả lời và lưu thành tệp `exports/<ten-tep>_phieu-tu-kiem-tra.md`. Không chèn phiếu vào tệp văn bản.

### Bước 6, 7. Người làm
- Trợ lý không ký, không đóng dấu, không cấp số, không gửi văn bản (Zalo, email, QLVB, hệ thống báo cáo), không nhập mật khẩu, mã captcha của QLVB.
- Chuyên viên sửa xong muốn kiểm lại: chạy lại bước 4 trên bản mới, tăng "lần [n]".

## Đo kết quả (ghi khi người dùng báo lại)
Khi người dùng cho biết kết quả duyệt, ghi một dòng vào `du-lieu/du-thao.md`:
`ngày | loại văn bản | lần trình | được chấp nhận ở vòng đầu (có/không) | loại lỗi bị trả lại (căn cứ / thẩm quyền / thể thức / số liệu / nội dung)`.
Đây là số liệu cho các chỉ số: tỉ lệ dự thảo được chấp nhận ở vòng đầu, và số lỗi bị trả lại theo loại.

## Phiếu tự kiểm tra của chính quy trình
- [ ] Dàn ý đã được xác nhận, hoặc phiếu ghi rõ là chưa
- [ ] Đã chạy đủ 4 lớp kiểm
- [ ] Phiếu có mục "cần người xem lại" và "chỗ không chắc" (ghi "không có" nếu thật sự không có)
- [ ] Không có số hiệu, ngày, số liệu do trợ lý tự nghĩ ra
- [ ] Không gửi, không ban hành gì ra ngoài
