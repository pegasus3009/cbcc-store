---
name: Hồ sơ công vụ
slug: dv-ho-so-cong-vu
description: "Khai báo, xem, sửa hồ sơ công vụ (đơn vị, chức vụ theo QĐ 368, vị trí việc làm, lĩnh vực, quyền); chọn skill CBCC phù hợp theo hồ sơ."
group: CBCC OS
version: 0.1.0
pham_vi: Toàn quốc; bậc chức vụ có phân biệt Hà Nội, TP.HCM
nguoi_duyet: Admin CBCC OS
---

# Hồ sơ công vụ

## Khi nào dùng
- Lần đầu dùng CBCC OS, hoặc khi chưa có tệp `memory/facts/ho-so-cong-vu.md`.
- Người dùng nói: "khai báo hồ sơ", "tôi mới chuyển công tác", "đổi chức vụ", "tôi phụ trách thêm lĩnh vực...".
- Trước khi chọn skill cho một yêu cầu công việc mà chưa biết người dùng là ai.

## Nguồn
- **Bắt buộc**: lời khai của chính người dùng; bảng chức vụ ở mục "Bảng chức vụ cấp xã" dưới đây.
- **Tham khảo**: danh mục vị trí việc làm do quản trị đơn vị cung cấp (nếu có trong `sources/`).
- **Cấm dùng**: suy đoán chức vụ, vị trí việc làm từ văn phong hay nội dung trò chuyện.

## Khai báo (hỏi lần lượt, mỗi lần một nhóm, đừng hỏi dồn)
1. **Đơn vị**: xã/phường/đặc khu nào, thuộc tỉnh/thành phố nào.
2. **Khối và cơ quan**: Đảng ủy / HĐND / UBND / MTTQ và đoàn thể / đơn vị sự nghiệp; phòng, ban cụ thể.
3. **Chức vụ** (và kiêm nhiệm nếu có). Tra bảng dưới, nói cho người dùng nhóm, bậc tương ứng; người kiêm nhiệm thì bậc theo chức vụ cao nhất.
4. **Vị trí việc làm**: theo danh mục của đơn vị nếu có; không có trong danh mục thì ghi người dùng tự khai và đánh dấu "chưa xác nhận".
5. **Lĩnh vực phụ trách** (có thể nhiều).
6. **Quyền trong quy trình**: soạn thảo / duyệt cấp phòng / chủ trì, ký duyệt. Suy từ chức vụ rồi hỏi lại cho chắc.
7. (Nếu dùng Trợ lý Zalo) **tên Zalo tài khoản chính** để lọc việc được tag.

Họ tên chỉ hỏi khi người dùng muốn ghi người ký vào dự thảo; không bắt buộc.

## Ghi hồ sơ (chỉ sau khi người dùng xác nhận bản tóm tắt)
Tạo hoặc cập nhật `memory/facts/ho-so-cong-vu.md`:
```markdown
---
type: user
created: YYYY-MM-DD
updated: YYYY-MM-DD
---
Hồ sơ công vụ:
- Đơn vị: UBND phường ..., TP Hồ Chí Minh
- Khối, cơ quan: UBND - Phòng ...
- Chức vụ: ... (Nhóm IV, Bậc ... theo QĐ 368-QĐ/TW); kiêm nhiệm: ...
- Vị trí việc làm: ... (theo danh mục đơn vị | tự khai, chưa xác nhận)
- Lĩnh vực phụ trách: ...
- Quyền trong quy trình: ...
- Zalo tài khoản chính: ...
**Áp dụng:** chọn skill dv- theo vị trí việc làm và lĩnh vực; mọi dự thảo kèm Phiếu tự kiểm tra; không tự gửi, tự ban hành văn bản.
## Lịch sử thay đổi
- YYYY-MM-DD: khai báo lần đầu
```
Và thêm (nếu chưa có) một dòng vào `memory/MEMORY.md`:
`- [Hồ sơ công vụ](facts/ho-so-cong-vu.md) - chức vụ, VTVL, lĩnh vực, quyền`

Khi đổi chức vụ: KHÔNG xóa dòng cũ, chuyển nó xuống "Lịch sử thay đổi" kèm ngày.

## Chọn skill theo hồ sơ
Khi nhận một việc, đối chiếu hồ sơ rồi đề xuất skill `dv-` phù hợp; nếu chưa có skill cho việc đó, nói rõ và làm theo nguyên tắc chung (nguồn đúng, Phiếu tự kiểm tra, người duyệt). Quyền "soạn thảo" thì chỉ tạo dự thảo; "duyệt cấp phòng" thì thêm bước rà soát dự thảo của chuyên viên; "chủ trì, ký duyệt" thì ưu tiên tổng hợp, giao việc, duyệt.

## Bảng chức vụ cấp xã (QĐ 368-QĐ/TW ngày 08/9/2025, Nhóm IV)
| Chức vụ | Hà Nội, TP.HCM | Tỉnh, TP khác |
|---|---|---|
| Bí thư Đảng ủy | Bậc 5 | Bậc 6 |
| Phó Bí thư Đảng ủy; Chủ tịch HĐND; Chủ tịch UBND | Bậc 6 | Bậc 7 |
| Ủy viên BTV Đảng ủy; Phó Chủ tịch HĐND; Phó Chủ tịch UBND; Chủ tịch UB MTTQ | Bậc 7 | Bậc 8 |
| Ủy viên BCH Đảng bộ; cấp trưởng cơ quan tham mưu Đảng ủy, cơ quan chuyên môn UBND, ban HĐND; Phó Chủ tịch UB MTTQ là trưởng đoàn thể | Bậc 8 | Bậc 9 |
| Phó Chủ tịch UB MTTQ (không kiêm trưởng đoàn thể) | Bậc 9 | Bậc 10 |
| Cấp phó cơ quan tham mưu Đảng ủy, cơ quan chuyên môn UBND, ban HĐND; Ủy viên UBKT Đảng ủy (HN, HCM); cấp phó đoàn thể (tỉnh khác) | Bậc 10 | Bậc 10 |
| Công chức, viên chức không giữ chức vụ | Không thuộc danh mục; xác định theo vị trí việc làm | |

Bảng tóm tắt để định hướng quyền và công cụ, không dùng thay văn bản gốc khi giải quyết chế độ, chính sách. Nếu người dùng hỏi chi tiết, nói rõ cần đối chiếu toàn văn quy định và văn bản cụ thể hóa của cấp ủy.

## Không làm
- Không ghi hồ sơ khi người dùng chưa xác nhận.
- Không lưu số CCCD, số điện thoại cá nhân, thông tin sức khỏe, gia đình vào hồ sơ.
