# Civi Gate 0.2.1 — ứng viên thử nghiệm, KHÔNG cài Production

## Giới hạn và ranh giới
- Chỉ CBCC OS **0.708.0** đã đối chiếu API nạp plugin. Từ chối hoạt động khi VERSION khác, không có mật khẩu, hoặc không có tên miền riêng HTTPS đã cấu hình.
- Dựa trên kiến trúc OAuth của Javis Gate 2.3.0 (gói MIT, blogminhquy/javis-store); mã adapter độc lập, không gọi MCP Hub, chat_bridge, model, shell, Zalo hay API. G3 chỉ chuyển yêu cầu đã duyệt vào Kanban native của instance giả lập riêng, không tự đọc Brain. Không đưa gói Javis gốc vào danh sách duyệt.
- Một kết nối OAuth gắn với một vùng chia sẻ công khai do chủ máy tạo; mặc định chỉ đọc. Nội dung không được tự lấy từ Brain hoặc hội thoại. Không có API chọn đường dẫn.
- Chủ máy phải tự xác định nội dung được phép công bố, tích xác nhận; nhận diện dấu MẬT chỉ là chốt phụ, KHÔNG phải bộ phân loại dữ liệu hoàn chỉnh. Không nhập dữ liệu nội bộ, mật, dữ liệu cá nhân hoặc bí mật vào vùng này.
- Quyền submit chỉ nhận yêu cầu chờ duyệt. Chủ máy duyệt trước, sau đó bấm riêng nút Chuyển việc giả lập (auto) và xác nhận nội dung công khai. Không có MCP tool chuyển việc, nâng quyền hoặc đổi Brain. Chế độ 0.1 xử lý thủ công vẫn giữ nguyên. G3 không khởi động dispatcher/model thật; chỉ kiểm thử vòng đời worker giả lập qua TaskStore, không tự công bố kết quả Kanban.
- OAuth DCR public client + PKCE S256, callback đúng ChatGPT/Claude, mã ngắn hạn, token băm, thu hồi theo lần cấp phép, refresh xoay vòng; không hỗ trợ CIMD, client secret, Gemini hoặc API key. Thiếu resource được chấp nhận cho client cũ nhưng token vẫn gắn resource cố định.
- Chưa nghiệm thu trên host thật, chưa xác minh reverse proxy, chưa tương thích mô hình nhiều người dùng, chưa chạy test toàn bộ CBCC. Không coi OAuth tự triển khai đã qua kiểm toán độc lập.
- Không chạy chung Javis Gate gốc trên miền thử: CBCC OS chỉ cho plugin nạp đầu chiếm tên well-known. Không đổi Proxy hoặc DNS Production.
- Nhật ký chỉ ghi định danh và hành động, không ghi dòng nội dung/token. SQLite chứa nội dung công khai và yêu cầu, lưu trong plugin-data riêng. Cần cơ chế backup/retention được duyệt trước Production; giới hạn số lượng dữ liệu và kích thước request không thay thế rate limiting reverse proxy.

## Cài đặt Staging (chỉ dữ liệu giả lập)
1. Xác minh image/digest và CBCC OS 0.708.0. Dùng một instance/hostname độc lập với Production, không sao chép dữ liệu thật. Không dùng cùng volume.
2. Cấu hình tên miền HTTPS riêng ở CBCC OS và mật khẩu quản trị. Kiểm tra chỉ reverse proxy được phép đi vào ứng dụng, kiểm tra TLS, bảo vệ route public, rate limiting.
3. Tại Civi Store, chọn Cài từ ZIP, xem SHA-256, xác nhận mã Python; gói mặc định tắt trong sổ cài đặt. Manifest plugin bật để bộ nạp cho phép đăng ký endpoint chỉ khi chủ máy bật gói đã xác nhận mã. Không chép plugin rời vào global/vault. Bật thủ công chỉ trên máy thử, xác minh đúng slug cbcc-gate. Không dùng bản Javis Gate gốc đồng thời.
4. Mở /ext/cbcc-gate/; tạo vùng "Dữ liệu giả lập", tạo hai vùng để kiểm thử cách ly. Công bố mẫu do chính mình tạo.
5. Đăng nhập dashboard cùng hostname trước khi bắt đầu OAuth. Trên ChatGPT: tạo custom MCP server, URL https://TEN-MIEN-STAGING/ext/cbcc-gate/mcp, chọn OAuth. Claude: custom web connector, chọn OAuth đăng ký tự động DCR; không chọn CIMD. Trên trang cấp quyền chỉ chọn vùng tương ứng và mặc định chỉ đọc.
6. Chỉ quét tool: civi_status, civi_public_list, civi_public_read, civi_request_status. Nếu owner cấp quyền submit, thêm civi_request_submit. Không gọi AI thật trong lần kiểm tra kỹ thuật.
7. Kiểm tra HTTP OFFLINE bằng curl/HTTP client: metadata resource/issuer khớp, POST MCP thiếu token 401, GET MCP 405. Không chụp hay gửi token.
8. Thu hồi một grant, khóa vùng, kiểm tra token cũ không dùng được. Cuối thử nghiệm tắt/gỡ plugin, không xóa dữ liệu nếu chưa đồng ý.

## G3: chuyển việc chỉ trên fixture offline
Không bật các biến sau trên máy chạy thật. Gói không phải bản cài đặt Production.
- Đặt `CBCC_CIVI_GATE_STAGE_ROOT` trỏ thư mục thử riêng; bên trong có marker `.civi-gate-synthetic` chứa `CIVI-GATE-G3-SYNTHETIC-ONLY`, `state/`, `brains/civi-gate-fixture/`. Không mount volume hoặc secrets Production.
- `CBCC_CIVI_GATE_STAGE_SESSION` là ID 32 ký tự hex của hội thoại web chủ máy tại đúng Brain giả lập. Không chọn tên Brain tự do; ID không được trả cho client ngoài.
- Feature Kanban phải dùng state của fixture, bảng off và dispatcher chưa khởi tạo, không có worker. Plugin rào cbcc-an-toan bundled phải được bộ nạp nạp thành công, có hook pre_tool_call callable. Đây là cổng thử nghiệm hẹp; trên server thông thường có dispatcher, giao việc bị từ chối. Không tắt dispatcher Production để mở tính năng.
- Khi chủ máy xác nhận riêng, handoff gọi đúng TasksFeature.enqueue, route auto, execution_mode auto, capability files, needs_approval true (duyệt kết quả), idempotency_key nội bộ; điều kiện nghiệm thu cố định. Không gửi tới Telegram/Zalo.
- Status ngoài chỉ queued, không có ID Kanban, nội dung kết quả hay file. Nếu enqueue không xác định, trạng thái dispatch_uncertain chặn thử lại; đối chiếu bảng việc thủ công. Thu hồi grant/khóa vùng ngăn lần chuyển tiếp, không hủy việc Kanban đã tạo; G3 bảng luôn off.
- Chạy lại toàn bộ từ repo Civi Store: `CIVI_GATE_CBCC_SERVER=/path/to/cbcc-os/server python -m unittest discover -s tests -p 'test_civi_gate*.py' -v`. CBCC checkout đúng commit 64e3c32758c8201da0db61ebf1315d91e4610cf1; test kiểm SHA Git blob từ checkout. G3 nạp TaskStore/team_migration thực và phương thức TasksFeature chọn lọc; G3.1 nạp pack_install, packs, plugins_host, web_security, cbcc-an-toan thực và các hàm HTTP/CSRF/auth đã tách từ main. Config, phiên đăng nhập, Brain, catalog và các dịch vụ khác là fixture. HTTP in-process; socket connect bị chặn; không có model/dispatcher thật.
 
## Gate nghiệm thu
G2 local: 13 ca HTTP/SQLite; G3: 7 ca Kanban/migration/vòng đời giả lập; G3.1: 7 ca pack loader, middleware, OAuth mô phỏng, hook CBCC và gỡ gói bảo toàn state. Tổng 27 ca.
G3 còn thiếu: whole-app runtime, owner identity thật, OAuth client ChatGPT/Claude thực tế, rate limit/TLS, back-up/restore thử và kiểm thử toàn diện dispatcher/rào CBCC. Chưa vượt G3; không chuyển G4 tự động.
G4: chỉ sau khi đạt G3 mới sửa build.py để phân loại plugin tier=code, thêm gói vào packs/, tạo index/dist chính thức và phê duyệt Admin. Không chỉnh luật loại javis.gate.
G5: phê duyệt riêng phát hành, chỉ sau xác minh VPS và rollback. Tắt plugin để ngắt endpoint; revoke grants, sao lưu dữ liệu theo quy định. Không mở port mới hay đổi phiên bản khi chưa duyệt.
