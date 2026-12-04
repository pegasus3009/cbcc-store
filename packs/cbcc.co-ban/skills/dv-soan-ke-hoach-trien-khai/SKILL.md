---
name: Soạn kế hoạch triển khai
slug: dv-soan-ke-hoach-trien-khai
description: "Soạn dự thảo kế hoạch triển khai văn bản cấp trên: tách từng nhiệm vụ được giao thành bảng phân công chủ trì, phối hợp, sản phẩm, thời hạn."
group: Soạn thảo
version: 0.1.0
pham_vi: Toàn quốc, UBND cấp xã
can_cu_kiem_tra: 2026-12-04
nguoi_duyet: Admin CBCC OS
---

# Soạn kế hoạch triển khai văn bản cấp trên

## Khi nào dùng
- Người dùng nói: "soạn kế hoạch triển khai công văn/kế hoạch/nghị quyết số ...", "phường triển khai văn bản này thế nào", "lập bảng phân công thực hiện".
- Văn bản cấp trên mới nhận: chạy `dv-tiep-nhan-van-ban-den` trước để có danh sách việc giao và hạn.
- Không dùng cho kế hoạch công tác năm của đơn vị không gắn văn bản cấp trên cụ thể (vẫn theo khung 7 bước của `dv-quy-trinh-du-thao`, bỏ bước đối chiếu văn bản cấp trên).

## Nguồn
- **Bắt buộc**:
  - Văn bản cấp trên cần triển khai: bản đầy đủ, kể cả phụ lục.
  - Chức năng, nhiệm vụ các phòng, ban, đơn vị và văn bản phân công lãnh đạo (`sources/04-chuc-nang-nhiem-vu/`).
  - Hồ sơ công vụ của người dùng (`cbcc_ho_so` op=xem).
- **Tham khảo**:
  - Kế hoạch tương tự đơn vị đã ban hành (`sources/03-van-ban-don-vi/`).
  - Số liệu thực tế của địa phương (`du-lieu/`).
  - Kế hoạch của cấp tỉnh triển khai cùng văn bản Trung ương (nếu có).
- **Cấm**:
  - Văn bản hết hiệu lực.
  - Kế hoạch của địa phương khác chép nguyên làm khung.
  - Tên người, chức danh cụ thể khi chưa có văn bản phân công.
  - Tài liệu `muc_do: mat`.

## Căn cứ (kiểm tra ngày 2026-12-04, phải kiểm lại khi dùng)
- Thể thức kế hoạch: Nghị định 30/2020/NĐ-CP (mẫu ở Phụ lục III). Kiểm bằng `dv-kiem-tra-the-thuc`.
- Thẩm quyền ban hành kế hoạch của UBND cấp xã và người ký: Luật Tổ chức chính quyền địa phương số 72/2025/QH15, quy chế làm việc của đơn vị. Kiểm bằng `dv-kiem-tra-can-cu-tham-quyen`.

## Các bước

### 1. Đọc văn bản cấp trên, tách nhiệm vụ
Lập bảng **nhiệm vụ gốc** trước khi viết bất cứ đoạn nào. Mỗi dòng gồm:
- Nhiệm vụ đúng như văn bản giao (giữ động từ chỉ đạo).
- Vị trí trong văn bản (mục, điểm, phụ lục).
- Đối tượng văn bản giao: UBND cấp xã nói chung, hay một lĩnh vực cụ thể.
- Hạn và sản phẩm cấp trên yêu cầu (báo cáo gì, nộp cho ai, khi nào).
- Đếm tổng số nhiệm vụ. Số này dùng để đối chiếu ở bước 5.

### 2. Dàn ý, chờ người dùng xác nhận
Khung kế hoạch thường dùng:
- **I. Mục đích, yêu cầu**: 2-4 ý, bám mục tiêu của văn bản cấp trên, không viết khẩu hiệu.
- **II. Nhiệm vụ và giải pháp**: theo thứ tự nhiệm vụ gốc. Nhiệm vụ cấp trên giao cho cấp xã nào cũng phải có ở đây.
- **III. Tổ chức thực hiện**: phân công từng phòng, ban, đơn vị; chế độ báo cáo; kinh phí (chỉ ghi khi văn bản cấp trên hoặc người dùng có nêu).
- **Phụ lục**: bảng phân công.

Đề xuất phòng chủ trì cho từng nhiệm vụ theo chức năng, nhiệm vụ trong `sources/04-chuc-nang-nhiem-vu/`. Nhiệm vụ không rõ của ai thì ghi `[Cần lãnh đạo phân công]`. Gửi dàn ý cùng bảng đề xuất chủ trì để người dùng sửa.

### 3. Bảng phân công (phụ lục)
| STT | Nhiệm vụ | Chủ trì | Phối hợp | Sản phẩm | Thời hạn | Nhiệm vụ gốc |
|---|---|---|---|---|---|---|

- **Thời hạn của cấp xã phải sớm hơn hạn cấp trên**, đủ thời gian tổng hợp. Khoảng lùi do người dùng chọn; mặc định đề xuất 3 ngày làm việc và ghi rõ là đề xuất.
- Nhiệm vụ "thường xuyên" phải có kỳ báo cáo cụ thể.
- Cột "Nhiệm vụ gốc" ghi vị trí trong văn bản cấp trên, để người duyệt dò lại.

### 4. Viết dự thảo
- Ghi "DỰ THẢO" ở đầu văn bản. Để trống số, ngày, người ký.
- Căn cứ: văn bản cấp trên, kèm số ký hiệu và ngày đúng như bản gốc, và văn bản chức năng nhiệm vụ nếu cần. Không thêm căn cứ không có trong nguồn.
- Không giao việc cho cơ quan không thuộc quyền chỉ đạo của UBND cấp xã. Với cơ quan ngoài (công an, quân sự, Mặt trận, đoàn thể), dùng "đề nghị", "phối hợp".

### 5. Tự kiểm và giao
- Đếm: số nhiệm vụ gốc ở bước 1 bằng số nhiệm vụ có trong bảng phân công. Thiếu thì bổ sung, hoặc ghi lý do không triển khai ở cấp xã.
- Chạy 4 lớp kiểm của `dv-quy-trinh-du-thao`.
- Phiếu tự kiểm tra thêm 3 dòng riêng:
```
- Nhiệm vụ gốc: [n]; đã phân công: [m]; không triển khai ở cấp xã: [k] (lý do: ..)
- Thời hạn cấp xã sớm hơn hạn cấp trên: [đủ / có nhiệm vụ trùng hoặc muộn hơn: ..]
- Chủ trì cần lãnh đạo phân công: [..]
```
- Đề xuất bước sau (chỉ đề xuất): lập phiếu nhiệm vụ và nhắc hạn cho từng dòng, sau khi kế hoạch đã ban hành.

## Lỗi thường gặp (bổ sung khi dùng thật)
- Bỏ sót nhiệm vụ nằm trong phụ lục của văn bản cấp trên.
- Hạn cấp xã trùng đúng hạn cấp trên.
- Giao "UBND phường" chủ trì, tức là giao cho chính mình, không rõ phòng nào làm.
