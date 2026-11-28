# Hiến chương skill CBCC OS

Mọi skill, agent, quy trình phát hành trên Kho CBCC OS phải đạt các điều dưới đây. `tools/build.py` kiểm tự động các mục có dấu **[máy]**; các mục còn lại Admin kiểm khi duyệt.

## 1. Định danh
- **[máy]** Thư mục skill tên chữ thường không dấu, bắt đầu bằng `dv-`; trùng `slug` trong frontmatter.
- **[máy]** Frontmatter có `name`, `description` (tối đa 150 ký tự, nói rõ làm gì và khi nào), `group`.
- Có `version`, `pham_vi` (toàn quốc / TP.HCM / Hà Nội...), `nguoi_duyet`.

## 2. Nguồn: đúng nguồn cho đúng việc
- **[máy]** Có mục `## Khi nào dùng` và `## Nguồn`.
- **[máy]** Mục Nguồn ghi đủ 3 dòng: **Bắt buộc**, **Tham khảo**, **Cấm dùng**.
- Cấm dùng luôn gồm: trí nhớ của model về số hiệu, nội dung văn bản; tài liệu `muc_do: mat`.

## 3. An toàn công vụ
- Không tự gửi, tự ban hành, tự trình ký; không thao tác trên hệ thống chính thức ngoài chế độ chỉ đọc.
- Không ghi, không tạo việc khi người dùng chưa xác nhận.
- Văn bản có dấu hiệu mật: dừng, không đọc tiếp, không lưu.
- Không lưu dữ liệu cá nhân ngoài phạm vi cần thiết (Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15).

## 4. Chất lượng đầu ra
- Mọi dự thảo, kết quả trích xuất kèm **Phiếu tự kiểm tra**: căn cứ, thẩm quyền, thể thức, nội dung/số liệu (chọn mục phù hợp loại sản phẩm).
- Không bịa: trường văn bản không ghi thì để trống và nói rõ; số liệu tự tính thì gắn nhãn "tính toán, cần kiểm tra".
- Căn cứ pháp lý chỉ dẫn khi có trong kho và còn hiệu lực tại thời điểm dùng.
- Văn phong hành chính; thể thức theo quy định văn thư hiện hành.

## 5. Kiểm chứng trước khi phát hành
- Có bộ ca thử (`ca-thu.md`): tối thiểu 10 ca, chia ca tinh chỉnh và ca kín, có tiêu chí chấm.
- Ngưỡng tối thiểu: "không bịa" và "an toàn" đạt 100%; các tiêu chí khác theo ca thử của từng skill.

## 6. Địa phương hóa
- Không ghi cứng tên đơn vị, địa bàn, văn bản cấp tỉnh: đọc từ hồ sơ công vụ của người dùng.
- Nội dung chỉ đúng cho một địa phương thì ghi rõ trong `pham_vi`.
