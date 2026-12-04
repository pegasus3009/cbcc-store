---
type: workflow
name: Dự thảo chuẩn (chạy nền)
slug: dv-du-thao-chuan
status: 'off'
group: Soạn thảo
description: "Soạn dự thảo từ yêu cầu và dàn ý đã duyệt, tự kiểm 4 lớp, trả dự thảo kèm Phiếu tự kiểm tra. Chỉ ghi nháp, không gửi."
steps:
  - agent: tham-muu-du-thao
    task: "Soạn dự thảo theo skill dv-quy-trinh-du-thao (bước 1-3). Yêu cầu và dàn ý: {{input}}. Lưu tệp Word vào exports/, trả đường dẫn, nguồn đã dùng và các ô [Cần bổ sung]."
  - agent: tham-muu-du-thao
    task: "Đọc kết quả bước trước: {{prev}}. Sửa các lỗi thể thức, chính tả tự sửa được trong tệp dự thảo; KHÔNG thêm số hiệu, số liệu không có nguồn. Trả đường dẫn tệp đã sửa."
    verify_agent: kiem-tra-du-thao
    max_retries: 1
updated: 2026-12-04
---
Bản chạy nền của skill `dv-quy-trinh-du-thao`, dùng khi dàn ý đã được người dùng xác nhận trong chat.

- Mức quyền: `auto` (chỉ ghi nháp). Quy trình tạo ở trạng thái tắt; người dùng xem rồi bật ở trang Quy trình.
- Bước 2 có bước soát `kiem-tra-du-thao`. Soát vẫn trượt sau 1 lần thử lại thì quy trình DỪNG, kết quả ghi rõ lỗi chặn.
- Bước 6 (chuyên viên hoàn thiện) và bước 7 (lãnh đạo duyệt, ban hành) luôn do người làm, ngoài quy trình này.
