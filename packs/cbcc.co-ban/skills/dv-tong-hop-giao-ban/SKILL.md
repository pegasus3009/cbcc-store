---
name: Tổng hợp giao ban
slug: dv-tong-hop-giao-ban
description: "Tổng hợp nội dung giao ban tuần cho lãnh đạo: việc đến hạn, quá hạn, văn bản đến quan trọng, lịch tuần tới, việc cần cho ý kiến; từ dữ liệu thật."
group: Soạn thảo
version: 0.1.0
pham_vi: Toàn quốc, UBND cấp xã
nguoi_duyet: Admin CBCC OS
---

# Tổng hợp giao ban tuần

## Khi nào dùng
- Người dùng nói: "tổng hợp giao ban", "chuẩn bị nội dung họp giao ban thứ Hai", "tuần này còn việc gì quá hạn".
- Nhắc hẹn hằng tuần do người dùng tạo (mức `suggest` hoặc `auto`, chỉ viết nháp).
- Không dùng thay báo cáo định kỳ gửi cấp trên: việc đó thuộc `dv-soan-bao-cao-dinh-ky`.

## Nguồn
- **Bắt buộc**:
  - Phiếu nhiệm vụ (`javis_mytask` op=list): trạng thái, hạn, người chủ trì.
  - Văn bản đến đã tiếp nhận trong tuần (`sources/van-ban-den/`).
  - Hồ sơ công vụ (`cbcc_ho_so` op=xem), để biết tổng hợp cho lãnh đạo nào, phạm vi lĩnh vực nào.
- **Tham khảo**:
  - Lịch công tác, nếu đã kết nối Calendar MCP (kiểm bằng `javis_connections`).
  - Kết luận giao ban tuần trước (`du-lieu/giao-ban/`).
  - Báo cáo của các phòng gửi lên.
- **Cấm**:
  - Đoán tiến độ khi phiếu nhiệm vụ không ghi.
  - Nội dung tin nhắn Zalo cá nhân.
  - Dữ liệu cá nhân của người dân trong vụ việc (chỉ ghi mã hồ sơ, loại việc).
  - Tài liệu `muc_do: mat`.

## Các bước

### 1. Chốt phạm vi
- Kỳ: từ thứ Hai tuần trước đến hết Chủ nhật, trừ khi người dùng nói khác.
- Phạm vi: toàn đơn vị, hay chỉ lĩnh vực một lãnh đạo phụ trách (theo hồ sơ công vụ).
- Nguồn nào chưa kết nối (lịch, QLVB) thì nói rõ ngay đầu bản tổng hợp, không bỏ trống im lặng.

### 2. Gom dữ liệu
Gom dữ liệu thành 5 nhóm, mỗi dòng ghi nguồn (phiếu nào, văn bản số nào):
1. **Quá hạn**: hạn đã qua, chưa xong. Sắp theo số ngày quá hạn, nhiều nhất lên đầu.
2. **Đến hạn trong tuần tới**.
3. **Đã hoàn thành trong tuần**: chỉ việc có trạng thái hoàn thành trong phiếu.
4. **Văn bản đến cần lãnh đạo biết**: khẩn, hỏa tốc, có hạn ngắn, giao việc mới chưa phân công.
5. **Lịch tuần tới**: họp, tiếp dân, làm việc với đoàn (nếu có lịch).

### 3. Việc cần lãnh đạo cho ý kiến
- Chỉ đưa vào việc có căn cứ trong dữ liệu: quá hạn chưa rõ lý do, chưa có người chủ trì, hai văn bản giao trùng hoặc mâu thuẫn, xin gia hạn.
- Mỗi việc một dòng, ghi điều cần quyết.

### 4. Trình bày
```
**GIAO BAN TUẦN [từ .. đến ..]** - [phạm vi] - DỰ THẢO
Nguồn: [n] phiếu nhiệm vụ, [m] văn bản đến; chưa kết nối: [..]

1. Quá hạn ([a])
   - [việc] - chủ trì [..] - quá [x] ngày - (phiếu/văn bản: ..)
2. Đến hạn tuần tới ([b])
3. Đã hoàn thành ([c])
4. Văn bản đến cần lưu ý ([d])
5. Lịch tuần tới
6. Cần lãnh đạo cho ý kiến
```
- Trên Zalo hoặc Telegram: văn bản thuần, không bảng.
- Lưu nháp vào `du-lieu/giao-ban/YYYY-MM-DD.md`. Không gửi vào nhóm Zalo, kể cả khi đó là nhắc hẹn chạy nền.

### 5. Sau cuộc họp (khi người dùng đưa kết luận)
- Ghi kết luận vào chính tệp giao ban của tuần.
- Đề xuất lập hoặc sửa phiếu nhiệm vụ theo kết luận. Chỉ làm khi người dùng đồng ý.

## Phiếu tự kiểm tra
- [ ] Mọi số đếm (quá hạn, đến hạn, hoàn thành) khớp với danh sách phiếu
- [ ] Mỗi dòng có nguồn
- [ ] Đã nói rõ nguồn nào chưa kết nối
- [ ] Không có nội dung đoán, không có dữ liệu cá nhân của người dân
- [ ] Chưa gửi đi đâu

## Lỗi thường gặp (bổ sung khi dùng thật)
- Phiếu nhiệm vụ không được cập nhật trạng thái, nên việc đã xong vẫn hiện quá hạn. Ghi chú "theo phiếu, chưa cập nhật" thay vì kết luận chậm tiến độ.
- Tính quá hạn theo ngày lịch, trong khi văn bản tính theo ngày làm việc.
