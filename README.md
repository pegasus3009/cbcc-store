# Kho CBCC OS

Kho quy trình, skill, agent công vụ cho [CBCC OS](https://github.com/pegasus3009/cbcc-os). Mọi mục do **Admin CBCC OS** duyệt theo [Hiến chương skill](HIEN-CHUONG.md). Định dạng gói và chỉ mục giống Javis Store, nên CBCC OS (và Javis OS 0.646.0 trở lên) cài được trực tiếp.

Kho chỉ chứa **mẫu**: không chứa văn bản nội bộ, dữ liệu cá nhân hay tài liệu mật.

## Gói hiện có
| Gói | Phiên bản | Gồm |
|---|---|---|
| `cbcc.co-ban` - CBCC OS cơ bản | 0.1.0 | `dv-ho-so-cong-vu` (khai báo hồ sơ công vụ), `dv-tiep-nhan-van-ban-den` (văn bản đến → phiếu nhiệm vụ, kèm bộ ca thử) |

## Cấu trúc
```
packs/<id>/            nguồn của từng gói (javis-pack.yaml, skills/, agents/, workflows/)
dist/<id>-<ver>.zip    gói đã đóng, CBCC OS tải về từ đây
index.json             chỉ mục CBCC OS đọc (định dạng javis-pack-index)
tools/build.py         kiểm Hiến chương, đóng zip tất định, viết lại index.json
HIEN-CHUONG.md         luật bắt buộc cho mọi skill
```

## Phát hành một thay đổi (Admin)
1. Sửa trong `packs/<id>/`, **tăng `version`** trong `javis-pack.yaml`.
2. `python3 tools/build.py` (cần PyYAML). Lỗi Hiến chương thì sửa đến khi "Đạt".
3. Commit cả `packs/`, `dist/`, `index.json`, đẩy lên `main`. Máy người dùng thấy bản mới ở lần làm mới danh mục kế tiếp.

## Kho đang để riêng tư
CBCC OS chưa có ô nhập token trên giao diện. Trong lúc kho còn riêng tư, mỗi máy phải thêm token GitHub chỉ đọc vào `settings.json` của CBCC OS (thư mục trạng thái), khóa `packs.tokens`, theo host:
```json
"packs": {"tokens": {"raw.githubusercontent.com": "<token chỉ đọc>"}}
```
Khuyến nghị: **chuyển kho này sang công khai**. Kho chỉ chứa mẫu, không có dữ liệu nội bộ, nên công khai là đúng tinh thần dùng chung và người dùng không phải cấu hình gì.
