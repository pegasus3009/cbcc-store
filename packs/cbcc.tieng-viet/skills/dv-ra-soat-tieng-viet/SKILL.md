---
name: Rà soát tiếng Việt trong dự thảo
slug: dv-ra-soat-tieng-viet
description: "Rà dự thảo: thống nhất cách bỏ dấu, mã chữ; tìm câu quá dài; liệt kê tên người, cơ quan, địa danh để soát viết thống nhất. Không tự sửa nội dung."
group: Soạn thảo
version: 0.1.0
pham_vi: Toàn quốc
nguoi_duyet: Admin CBCC OS
---

# Rà soát tiếng Việt trong dự thảo

## Khi nào dùng
- Trước khi trình một dự thảo: "rà chính tả", "soát dấu", "kiểm tên riêng có thống nhất không", "câu nào dài quá".
- Văn bản ghép từ nhiều nguồn (chép từ PDF, Zalo, bản OCR) hay lẫn kiểu bỏ dấu ("hoà"/"hòa") và mã chữ tổ hợp làm tìm kiếm trượt.
- Không dùng để viết lại nội dung hay đổi ý văn bản: việc đó thuộc skill soạn thảo.

## Nguồn
- **Bắt buộc**: chính văn bản người dùng đưa; kết quả của kết nối Xử lý tiếng Việt trên văn bản đó.
- **Tham khảo**: quy định về thể thức, kỹ thuật trình bày văn bản hành chính hiện hành và quy ước chính tả riêng của đơn vị, nếu có trong `sources/`; danh sách tên cơ quan, địa danh chuẩn của đơn vị trong hồ sơ công vụ.
- **Cấm dùng**: trí nhớ của model để "sửa" tên người, tên cơ quan, địa danh; tài liệu `muc_do: mat`.

## Công cụ (kết nối `cbcc-tieng-viet`, chỉ đọc)
- `chuan_hoa_dau(van_ban)`: đưa về một kiểu bỏ dấu, trả danh sách từ đã đổi.
- `tach_cau(van_ban)`: từng câu kèm số từ.
- `tim_ten_rieng(van_ban)`: tên người, tổ chức, địa danh kèm số lần (máy có thể nhận sai).
- `tach_tu(van_ban)`: tách từ, dùng khi cần đếm từ khoá.
- Văn bản trên 50.000 ký tự: chia theo mục rồi gọi từng phần. Thiếu kết nối: nói rõ, hướng dẫn cài gói "Xử lý tiếng Việt".

## Các bước
1. Lấy văn bản (tệp hoặc nội dung dán vào). Có dấu hiệu mật: dừng.
2. **Dấu và mã chữ**: gọi `chuan_hoa_dau`. Báo số từ đã đổi và vài ví dụ. Đơn vị đã có quy ước bỏ dấu khác (trong `sources/`) thì theo quy ước đó và chỉ báo chỗ lệch, không áp kiểu của công cụ.
3. **Câu dài**: gọi `tach_cau`; liệt kê câu trên 60 từ (số thứ tự, 10 từ đầu) để người soạn cân nhắc tách. Không tự viết lại.
4. **Tên riêng**: gọi `tim_ten_rieng`; tìm các cặp gần giống nhau (khác dấu, khác viết hoa, viết tắt và viết đủ, ví dụ "UBND phường" và "Ủy ban nhân dân Phường"), đối chiếu với tên chuẩn trong hồ sơ công vụ nếu có. Chỉ nêu, không sửa.
5. **Trình kết quả** theo mẫu:
```
**Dấu, mã chữ:** đã thống nhất [n] từ (ví dụ: ...). Bản đã sửa: [đường dẫn hoặc nội dung]
**Câu dài cần cân nhắc:** [danh sách]
**Tên viết chưa thống nhất:** [cặp tên, số lần mỗi cách]
**Cần người soạn quyết:** [những chỗ công cụ không chắc]
```
6. Ghi bản đã sửa dấu thành tệp mới trong `drafts/` chỉ khi người dùng đồng ý; không ghi đè bản gốc.

## Phiếu tự kiểm tra (ghi cuối kết quả)
- **Nội dung**: chỉ đổi cách bỏ dấu và mã chữ, không đổi từ, số, dấu câu, ý văn bản.
- **Tên riêng**: không tên nào bị tự sửa; mọi đề xuất thống nhất tên để người soạn quyết.
- **Thể thức**: chưa kiểm thể thức trong skill này; dùng skill kiểm tra thể thức nếu cần.
- Danh sách tên riêng do máy nhận ra, có thể sót hoặc nhầm.

## Không làm
- Không đổi tên người, tên văn bản, số hiệu, số liệu.
- Không áp kiểu bỏ dấu của công cụ khi đơn vị đã quy định kiểu khác.
- Không lưu tên người dân trong văn bản vào trí nhớ dài hạn.

## Lỗi thường gặp (bổ sung khi dùng thật)
- Công cụ nhận nhầm chữ viết hoa đầu câu là tên người ("Ủy" đứng một mình): bỏ qua mục một chữ.
- Từ nước ngoài, viết tắt (UBND, QLVB) giữ nguyên; công cụ không đổi chúng.
