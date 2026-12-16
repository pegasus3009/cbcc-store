# Civi Gate 0.1.0 — ứng viên thử nghiệm, KHÔNG cài Production

## Giới hạn và ranh giới
- Chỉ CBCC OS **0.708.0** đã đối chiếu API nạp plugin. Từ chối hoạt động khi VERSION khác, không có mật khẩu, hoặc không có tên miền riêng HTTPS đã cấu hình.
- Dựa trên kiến trúc OAuth của Javis Gate 2.3.0 (gói MIT, blogminhquy/javis-store); mã adapter độc lập, không gọi MCP Hub, chat_bridge, model, shell, Zalo, API hoặc Brain. Không đưa gói Javis gốc vào danh sách duyệt.
- Một kết nối OAuth gắn với một vùng chia sẻ công khai do chủ máy tạo; mặc định chỉ đọc. Nội dung không được tự lấy từ Brain hoặc hội thoại. Không có API chọn đường dẫn.
- Chủ máy phải tự xác định nội dung được phép công bố, tích xác nhận; nhận diện dấu MẬT chỉ là chốt phụ, KHÔNG phải bộ phân loại dữ liệu hoàn chỉnh. Không nhập dữ liệu nội bộ, mật, dữ liệu cá nhân hoặc bí mật vào vùng này.
- Quyền gửi yêu cầu chỉ ghi vào hàng chờ của plugin. Duyệt là đồng ý xử lý THỦ CÔNG, không chạy Civi tự động. Chủ máy có thể nhập yêu cầu đã kiểm vào Civi ở chế độ soạn nháp, và tự công bố kết quả được phép chia sẻ.
- OAuth DCR public client + PKCE S256, callback đúng ChatGPT/Claude, mã ngắn hạn, token băm, thu hồi theo lần cấp phép, refresh xoay vòng; không hỗ trợ CIMD, client secret, Gemini hoặc API key. Thiếu resource được chấp nhận cho client cũ nhưng token vẫn gắn resource cố định.
- Chưa nghiệm thu trên host thật, chưa xác minh reverse proxy, chưa tương thích mô hình nhiều người dùng, chưa chạy test toàn bộ CBCC. Không coi OAuth tự triển khai đã qua kiểm toán độc lập.
- Không chạy chung Javis Gate gốc trên miền thử: CBCC OS chỉ cho plugin nạp đầu chiếm tên well-known. Không đổi Proxy hoặc DNS Production.
- Nhật ký chỉ ghi định danh và hành động, không ghi dòng nội dung/token. SQLite chứa nội dung công khai và yêu cầu, lưu trong plugin-data riêng. Cần cơ chế backup/retention được duyệt trước Production; giới hạn số lượng dữ liệu và kích thước request không thay thế rate limiting reverse proxy.

## Cài đặt Staging (chỉ dữ liệu giả lập)
1. Xác minh image/digest và CBCC OS 0.708.0. Dùng một instance/hostname độc lập với Production, không sao chép dữ liệu thật. Không dùng cùng volume.
2. Cấu hình tên miền HTTPS riêng ở CBCC OS và mật khẩu quản trị. Kiểm tra chỉ reverse proxy được phép đi vào ứng dụng, kiểm tra TLS, bảo vệ route public, rate limiting.
3. Tại Civi Store, chọn Cài từ ZIP, xem SHA-256, xác nhận mã Python; gói và plugin mặc định tắt. Bật thủ công chỉ trên máy thử, xác minh đúng slug cbcc-gate. Không dùng bản Javis Gate gốc đồng thời.
4. Mở /ext/cbcc-gate/; tạo vùng "Dữ liệu giả lập", tạo hai vùng để kiểm thử cách ly. Công bố mẫu do chính mình tạo.
5. Đăng nhập dashboard cùng hostname trước khi bắt đầu OAuth. Trên ChatGPT: tạo custom MCP server, URL https://TEN-MIEN-STAGING/ext/cbcc-gate/mcp, chọn OAuth. Claude: custom web connector, chọn OAuth đăng ký tự động DCR; không chọn CIMD. Trên trang cấp quyền chỉ chọn vùng tương ứng và mặc định chỉ đọc.
6. Chỉ quét tool: civi_status, civi_public_list, civi_public_read, civi_request_status. Nếu owner cấp quyền submit, thêm civi_request_submit. Không gọi AI thật trong lần kiểm tra kỹ thuật.
7. Kiểm tra HTTP OFFLINE bằng curl/HTTP client: metadata resource/issuer khớp, POST MCP thiếu token 401, GET MCP 405. Không chụp hay gửi token.
8. Thu hồi một grant, khóa vùng, kiểm tra token cũ không dùng được. Cuối thử nghiệm tắt/gỡ plugin, không xóa dữ liệu nếu chưa đồng ý.

## Gate nghiệm thu
G2 local: 13 ca kiểm thử HTTP giả lập và SQLite tạm; chạy PYTHONDONTWRITEBYTECODE=1 python tests/test_civi_gate.py.
G3 còn thiếu: bộ nạp gói thật/pack_install, HTTP middleware/CSRF và owner identity thật, OAuth client ChatGPT/Claude thực tế, rate limit, back-up/restore thử, kiểm thử rào CBCC toàn bộ, cô lập reverse proxy và dữ liệu.
G4: chỉ sau khi đạt G3 mới sửa build.py để phân loại plugin tier=code, thêm gói vào packs/, tạo index/dist chính thức và phê duyệt Admin. Không chỉnh luật loại javis.gate.
G5: phê duyệt riêng phát hành, chỉ sau xác minh VPS và rollback. Tắt plugin để ngắt endpoint; revoke grants, sao lưu dữ liệu theo quy định. Không mở port mới hay đổi phiên bản khi chưa duyệt.
