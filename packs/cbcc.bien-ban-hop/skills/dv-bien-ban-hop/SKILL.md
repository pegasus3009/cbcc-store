---
name: Biên bản cuộc họp từ ghi âm
slug: dv-bien-ban-hop
description: "Chép lời ghi âm cuộc họp trên máy rồi soạn dự thảo biên bản: thành phần, ý kiến, kết luận, phân công, hạn; kèm Phiếu tự kiểm tra."
group: Họp và giao ban
version: 0.1.0
pham_vi: Toàn quốc
nguoi_duyet: Admin CBCC OS
---

# Biên bản cuộc họp từ ghi âm

## Khi nào dùng
- Người dùng có tệp ghi âm hoặc video cuộc họp, giao ban, hội nghị, tiếp công dân và nói: "làm biên bản", "chép lời cuộc họp", "tóm tắt kết luận cuộc họp", "ai được giao việc gì".
- Đã có bản chép lời (`.chep-loi.txt`) từ trước: bỏ bước 2, soạn từ bản đó.
- Không dùng để soạn thông báo kết luận ban hành ra ngoài: biên bản xong thì đề xuất skill soạn thảo phù hợp, chờ người dùng gọi.

## Nguồn
- **Bắt buộc**: bản chép lời từ kết nối Chép lời ghi âm; giấy mời hoặc chương trình họp nếu người dùng có; danh sách thành phần do người dùng xác nhận.
- **Tham khảo**: khối HỒ SƠ CÔNG VỤ để biết đơn vị; quy định về thể thức văn bản hành chính hiện hành trong kho văn bản của đơn vị (`sources/`), nếu có.
- **Cấm dùng**: trí nhớ của model về số hiệu, nội dung văn bản được nhắc trong cuộc họp; suy đoán người phát biểu khi bản chép lời không ghi; tài liệu `muc_do: mat`.

## Công cụ
- Kết nối **Chép lời ghi âm** (`cbcc-ghi-am`): `bat_dau_chep_loi(duong_dan, mo_hinh, ngon_ngu)` chạy nền; `xem_viec(ma_viec)` trả tiến độ và bản chép có mốc [phút:giây].
- Chép lời tốn thời gian (họp 1 giờ có thể mất 20 đến 60 phút trên máy 2 CPU): khởi động, báo mã việc, rồi nói rõ người dùng nhắn lại khi muốn xem. KHÔNG hứa "xong sẽ báo". Có thể đặt một lời nhắc (`javis_schedule`, `notify_only=true`) sau thời gian ước tính nếu người dùng đồng ý.
- Thiếu kết nối: nói rõ, hướng dẫn cài gói "Biên bản cuộc họp" trong Civi Store.

## Các bước
1. **Hỏi đủ, một lần**: tên cuộc họp, thời gian, địa điểm, người chủ trì, thư ký, thành phần (hoặc tệp giấy mời). Thiếu thì để trống trong dự thảo, không tự điền. Cuộc họp bàn nội dung mật: dừng, không chép lời.
2. **Chép lời**: gọi `bat_dau_chep_loi`; tệp ngắn (dưới 5 phút) thì xem kết quả ngay trong lượt.
3. **Đọc bản chép lời**: máy chép KHÔNG phân biệt người nói. Người phát biểu chỉ ghi khi chính câu nói tự giới thiệu ("tôi, đại diện Phòng Kinh tế...") hoặc người dùng chỉ ra; còn lại ghi "Ý kiến tại [mốc thời gian]".
4. **Soạn dự thảo biên bản** theo khung:
   - Đầu: tên cơ quan (theo hồ sơ công vụ), tên loại "BIÊN BẢN", trích yếu cuộc họp; dòng "Dự thảo".
   - I. Thời gian, địa điểm; II. Thành phần (chủ trì, thư ký, có mặt, vắng); III. Nội dung: diễn biến theo chương trình, ý kiến phát biểu tóm gọn kèm mốc thời gian để đối chiếu; IV. Kết luận của người chủ trì (giữ sát lời nói, không diễn giải thêm); V. Phân công: bảng việc, người hoặc đơn vị thực hiện, hạn, sản phẩm.
   - Cuối: thời gian kết thúc; chữ ký thư ký và chủ trì để trống.
   - Thể thức trình bày theo quy định văn thư hiện hành của đơn vị; không ghi số hiệu quy định nếu kho chưa có văn bản đó.
5. **Phân công và hạn**: chỉ ghi khi bản chép lời có câu giao việc rõ; hạn tương đối ("tuần sau", "trước giao ban") ghi nguyên văn và gắn "(cần xác định ngày)".
6. **Trình người dùng**: dự thảo, danh sách mốc thời gian cần nghe lại, Phiếu tự kiểm tra. Lưu vào `drafts/` chỉ khi người dùng đồng ý; tạo việc nhắc theo phân công chỉ khi người dùng xác nhận từng việc.

## Phiếu tự kiểm tra (ghi cuối dự thảo)
- **Căn cứ**: giấy mời, chương trình họp có/không; bản chép lời máy, mô hình nào.
- **Thẩm quyền**: người ký biên bản là thư ký và chủ trì như người dùng khai.
- **Thể thức**: theo quy định văn thư hiện hành, cần văn thư rà lại.
- **Nội dung, số liệu**: mọi số liệu, tên văn bản, hạn nêu trong họp đã đánh dấu mốc để nghe lại; chỗ máy chép không rõ ghi "(không nghe rõ)".
- Cần người dự họp đọc lại và xác nhận trước khi ký.

## Không làm
- Không gọi công cụ tạo tệp kết quả khi người dùng chưa yêu cầu rõ việc OCR hoặc chép lời tệp đó (công cụ ghi tệp mới cạnh tệp gốc).
- Không ghi lời ai đó vào biên bản khi không chắc người nói; không thêm kết luận người chủ trì không nói.
- Không tự gửi biên bản, không tự giao việc cho người khác; không lưu ghi âm, bản chép lời ra ngoài bộ não.
- Không lưu vào trí nhớ dài hạn thông tin cá nhân của công dân nêu trong cuộc họp (tiếp công dân, hoà giải).

## Lỗi thường gặp (bổ sung khi dùng thật)
- Whisper nghe nhầm tên riêng, địa danh, số: gom các chỗ này thành danh sách "cần nghe lại".
- Đoạn im lặng dài hoặc nhạc: máy có thể chép ra câu lặp vô nghĩa, bỏ qua và ghi chú.
