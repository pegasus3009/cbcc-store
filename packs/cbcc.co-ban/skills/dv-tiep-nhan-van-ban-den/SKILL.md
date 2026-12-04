---
name: Tiếp nhận văn bản đến
slug: dv-tiep-nhan-van-ban-den
description: "Đọc văn bản đến (PDF, Word, ảnh, từ QLVB hoặc Zalo), trích số ký hiệu, trích yếu, nội dung giao việc, hạn xử lý; lập phiếu nhiệm vụ nháp."
group: Văn bản đến
version: 1.0.0
pham_vi: TP.HCM (QLVB qlvb.tphcm.gov.vn); dùng được nơi khác, đổi tên hệ thống
nguoi_duyet: Admin CBCC OS
---

# Tiếp nhận văn bản đến → phiếu nhiệm vụ

## Khi nào dùng
- Người dùng thả tệp vào `inbox/qlvb/`, gửi tệp qua Zalo Bot, hoặc đính kèm tệp trong chat và nói: "tiếp nhận văn bản này", "văn bản này giao gì cho tôi", "lập phiếu nhiệm vụ", "hạn xử lý khi nào".
- Không dùng để soạn văn bản trả lời (chuyển sang skill soạn thảo ở bước 7).

## Nguồn
- **Bắt buộc**: chính tệp văn bản đến; khối HỒ SƠ CÔNG VỤ (`memory/facts/ho-so-cong-vu.md`) để biết người dùng là ai, thuộc cơ quan nào, phụ trách lĩnh vực gì.
- **Tham khảo**: `sources/kho-chung/` để đối chiếu văn bản được viện dẫn; danh sách nhiệm vụ hiện có (`javis_mytask` op=list) để phát hiện trùng.
- **Cấm dùng**: trí nhớ của model về số hiệu, ngày tháng, nội dung văn bản khác; tài liệu `muc_do: mat`.

## Nguyên tắc
1. **Chỉ trích những gì có trong văn bản.** Trường nào văn bản không ghi thì để trống và ghi "(văn bản không nêu)". Không suy diễn số ký hiệu, ngày, tên người ký.
2. Văn bản có dấu hiệu **mật** (chữ "MẬT", "TỐI MẬT", "TUYỆT MẬT", dấu chỉ độ mật): **DỪNG**, không đọc tiếp, không lưu, báo người dùng xử lý theo quy định bảo vệ bí mật nhà nước.
3. Không tạo nhiệm vụ, không đặt nhắc, không lưu tệp vào kho khi người dùng **chưa xác nhận**.
4. Không gửi gì ra ngoài (Zalo, email). Không thao tác trên hệ thống QLVB.
5. Văn bản do AI đọc từ ảnh scan có thể sai: mọi trường đọc từ trang ảnh gắn nhãn "(đọc từ ảnh, cần kiểm tra)".

## Các bước

### 1. Đọc và kiểm tra tệp
- Đọc bằng `javis_read_file` (PDF, DOCX) hoặc đọc ảnh. Nếu công cụ báo trang "chỉ có ảnh" mà engine hiện tại không đọc được ảnh: báo người dùng, đề nghị gửi bản số (bản tải từ QLVB thường có lớp chữ) hoặc chuyển sang engine đọc được ảnh. Không đoán nội dung trang không đọc được.
- Kiểm tra độ mật (Nguyên tắc 2).
- Văn bản nhiều tệp (công văn + phụ lục): đọc tất cả, ghi rõ tệp nào là văn bản chính.

### 2. Trích thông tin văn bản
| Trường | Ghi chú |
|---|---|
| `so_ky_hieu` | Đúng như in, kể cả dấu gạch, chữ viết tắt |
| `loai` | công văn, kế hoạch, quyết định, thông báo, giấy mời, báo cáo, chỉ thị, nghị quyết... |
| `co_quan_ban_hanh` | Theo phần tên cơ quan ở đầu văn bản |
| `ngay_ban_hanh` | YYYY-MM-DD |
| `trich_yeu` | Theo dòng V/v hoặc tên loại văn bản |
| `nguoi_ky`, `chuc_vu_ky` | Ở phần chữ ký |
| `do_khan` | Hỏa tốc, Thượng khẩn, Khẩn hoặc trống |
| `van_ban_vien_dan` | Các văn bản được nhắc đến trong nội dung (số hiệu như in) |
| `noi_nhan_lien_quan` | Dòng trong Nơi nhận có đơn vị/người dùng |

### 3. Trích nội dung giao việc
Với **mỗi** việc được giao trong văn bản, ghi:
- **Nội dung việc** (tóm gọn, giữ nguyên động từ chỉ đạo: "báo cáo", "tham mưu", "triển khai", "rà soát"...).
- **Đơn vị/cá nhân chủ trì, phối hợp** như văn bản ghi.
- **Hạn**: ngày cụ thể; nếu văn bản ghi tương đối ("trong 05 ngày làm việc kể từ ngày nhận") thì ghi nguyên câu, tính ngày dự kiến từ ngày nhận và gắn nhãn "(tính toán, cần kiểm tra)", ngày làm việc bỏ thứ Bảy, Chủ nhật; không tự tính ngày lễ, nhắc người dùng kiểm tra.
- **Sản phẩm phải nộp** (báo cáo, kế hoạch, danh sách, ý kiến góp ý...) và **nơi nộp**, hình thức nộp nếu có.
- **Liên quan đến người dùng?** So với hồ sơ công vụ: `truc-tiep` (văn bản giao đúng cơ quan/lĩnh vực của người dùng), `co-the` (giao chung cho UBND phường, cần lãnh đạo phân công), `khong` (chỉ để biết).

### 4. Phát hiện trùng và mâu thuẫn
- Gọi `javis_mytask` op=list scope=all name=<số ký hiệu>: đã có phiếu cho văn bản này chưa? Có thì đề xuất cập nhật, không tạo mới.
- Văn bản sửa đổi, gia hạn, thay thế văn bản trước: nói rõ và đề xuất sửa phiếu cũ.
- Hạn đã qua, hoặc hạn quá gần (dưới 2 ngày làm việc): nêu đầu tiên trong báo cáo.

### 5. Trình bày cho người dùng xác nhận
Trả lời theo đúng mẫu sau, không thêm phần khác:

```
**[Số ký hiệu] - [Trích yếu]**
[Cơ quan ban hành], ngày [..]; người ký: [..]; độ khẩn: [..]

**Việc giao cho bạn** (liên quan: trực tiếp / có thể / không)
1. [Nội dung] - chủ trì: [..]; hạn: [..]; nộp: [sản phẩm] cho [nơi nhận]
2. ...

**Cần kiểm tra:** [các trường đọc từ ảnh, hạn do tính toán, trường văn bản không nêu]

**Đề xuất:**
- Lập [n] phiếu nhiệm vụ, nhắc trước hạn 3 ngày và 1 ngày
- Lưu văn bản vào kho cá nhân `sources/van-ban-den/`
- Bước tiếp: [skill soạn thảo phù hợp]

Bạn xác nhận lập phiếu và lưu? (có thể sửa trường nào trước)
```

### 6. Sau khi người dùng xác nhận
- **Phiếu nhiệm vụ**: mỗi việc một mục `javis_mytask` op=add, `title` = "[Số ký hiệu] - [nội dung việc ngắn]", `date` = hạn, `notes` = trích yếu, chủ trì, phối hợp, sản phẩm, nơi nộp, đường dẫn tệp, `tags` = ["van-ban-den", lĩnh vực].
- **Nhắc hạn**: `javis_schedule` op=create, `notify_only=true`, `muc_quyen: "suggest"`, trước hạn 3 ngày và 1 ngày lúc 08:00. Nếu kiểm tra thấy chưa có kênh báo kết quả, nói rõ thay vì tạo cho xong.
- **Lưu văn bản**: chép tệp vào `sources/van-ban-den/YYYY/` với tệp markdown đi kèm có frontmatter:
```yaml
---
type: source
so_ky_hieu:
loai:
co_quan_ban_hanh:
nguoi_ky:
ngay_ban_hanh:
ngay_den:
trich_yeu:
do_khan:
linh_vuc: []
muc_do: noi-bo
nguon_goc: QLVB TP.HCM | Zalo (nhóm ..., ngày ...) | khác
tep_goc: ""
nhiem_vu: []
status: processed
---
```
  rồi tóm tắt 3-5 dòng nội dung chính, danh sách việc giao, văn bản viện dẫn.
- Báo lại ngắn: đã lập bao nhiêu phiếu, nhắc lúc nào, tệp lưu ở đâu.

### 7. Chuyển bước tiếp
Đề xuất skill phù hợp theo loại sản phẩm phải nộp: kế hoạch → `dv-soan-ke-hoach-trien-khai`; báo cáo → `dv-soan-bao-cao-dinh-ky`; công văn trả lời, góp ý → `dv-soan-cong-van-to-trinh`. Chỉ đề xuất, chờ người dùng gọi.

## Phiếu tự kiểm tra (ghi cuối mỗi lần tiếp nhận, dạng ngắn)
- [ ] Số ký hiệu, ngày, cơ quan ban hành đối chiếu đúng bản gốc
- [ ] Mọi hạn xử lý có nguồn (ghi trong văn bản / tính toán)
- [ ] Không bỏ sót việc giao (đếm số việc trong văn bản = số dòng đã trích)
- [ ] Đã kiểm tra độ mật
- [ ] Đã kiểm tra trùng với phiếu cũ

## Lỗi thường gặp (bổ sung khi dùng thật)
- Nhầm ngày ký với ngày đến: hạn tính từ ngày nhận thì phải dùng ngày đến (hỏi nếu không rõ).
- Văn bản giao "các phường, xã" chung: liên quan là `co-the`, không mặc định là việc của người dùng.
- Phụ lục chứa biểu mẫu báo cáo: ghi rõ "nộp theo biểu mẫu tại Phụ lục ...", không chép biểu mẫu vào phiếu.
