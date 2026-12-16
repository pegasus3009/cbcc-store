# Civi Gate 0.1.0 — G2 local (16/12/2026)

- Nguồn tham chiếu CBCC OS 0.708.0, main 64e3c32758c8201da0db61ebf1315d91e4610cf1; Javis Gate 2.3.0, manifest gốc và plugin từ blogminhquy/javis-store.
- Base Civi Store main ab22a773a061865a5d191e8f9bc95748b3a5e063.
- Civi Store loại javis.gate theo nguon/loc-ket-noi.json. Không thay chính sách này.
- Gói ứng viên nằm ngoài packs/ để không lọt vào chỉ mục chính thức. tools/build.py đang xác định tier=code theo connector stdio, cần sửa phân loại plugin có mã trong G4; pack_install của CBCC soi mã Python và tier độc lập.
- 13/13 ca unittest đạt trên Python 3.12/Starlette 1.6.0/httpx 0.28.1. Kiểm thử qua HTTP ASGI với host plugin mô phỏng, DB tạm và dữ liệu giả. Không xác nhận plugin loader và middleware sản xuất; cảnh báo deprecation của thư viện test.
- SHA-256 ZIP: 667ded8ff124b94ee22ccb1e3f404c0b6aeef896b7799a04b6c1c2b85da95752 (13.416 byte). ZIP có bốn tệp; không có runtime state.
- Không sửa main, index, workflow, không phát hành, không chạy CI từ xa, không gọi AI trả phí, không cài trên VPS. Không sao lưu dữ liệu thật.
- G1 chưa chốt phần runtime: cần ghi nhận digest/image, VERSION sống, tên miền CBCC, plugin hiện hữu, Caddy/reverse proxy. Chỉ đọc.
- G3 chưa đạt: OAuth/DCR với ChatGPT/Claude thực, host plugin loader, CSRF middleware, kiểm thử khôi phục, rate limit và toàn bộ rào CBCC. Mặc định không cấp quyền ghi ra hệ thống; submit chỉ tạo yêu cầu chờ duyệt, owner xử lý thủ công và tự công bố nội dung. Không tự lấy Brain/hội thoại, không tự chạy model, không đưa dữ liệu nội bộ ra ngoài. Xem docs/HUONG-DAN.md.
- Không được merge nhánh này như một bản phát hành. Sau G3 bổ sung đường giao việc native theo chế độ auto có duyệt, kiểm tra giới hạn model và phân loại nội dung, nếu người quản trị phê duyệt.
