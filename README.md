# Civi Store

Kho quy trình, skill, agent công vụ cho [CBCC OS](https://github.com/pegasus3009/cbcc-os). Mọi mục do **Admin CBCC OS** duyệt theo [Hiến chương skill](HIEN-CHUONG.md). Định dạng gói và chỉ mục giống Javis Store, nên CBCC OS (và Javis OS 0.646.0 trở lên) cài được trực tiếp.

Kho chỉ chứa **mẫu**: không chứa văn bản nội bộ, dữ liệu cá nhân hay tài liệu mật.

## Gói hiện có
| Gói | Phiên bản | Gồm |
|---|---|---|
| `cbcc.co-ban` - CBCC OS cơ bản | 0.6.0 | Hồ sơ công vụ, văn bản đến, quy trình dự thảo, kiểm thể thức, căn cứ, báo cáo, kế hoạch, giao ban; agent `tro-ly-lanh-dao-ubnd` đọc văn bản trình ký cho lãnh đạo UBND, kèm 12 skill `dv-trinh-ky-*` phủ đủ 10 lĩnh vực theo Điều 15 Nghị định 150/2025/NĐ-CP (sửa đổi bởi Nghị định 370/2025/NĐ-CP) |
| `cbcc.vai-tro` - Trợ lý theo vị trí công tác | 0.1.0 | 25 agent `vt-<mã>` khối Đảng, Chính quyền, MTTQ (nguồn mẫu FINE AI, sinh bằng `tools/sinh_vai_tro.py`) |
| 7 gói kết nối chép từ Javis Store | theo Javis Store | Google Workspace, Gmail, Google Calendar, Google Sheets, Google Tasks, Zalo mở rộng, Playwright. Danh sách hiện tại: `bao-cao/quet-javis-store.md` |

## Kết nối lọc từ Javis Store
Job **Quét Javis Store** (`.github/workflows/quet-javis-store.yml`) chạy mỗi ngày lúc 02:23 giờ Việt Nam, khi Admin sửa luật, hoặc bấm tay ở tab Actions:
1. Clone `blogminhquy/javis-store`, lấy mọi gói kết nối (cung cấp `connectors`, `channels`, hoặc có tên trong luật).
2. Lọc theo `nguon/loc-ket-noi.json`: `duyet` (chép về), `can_nhac`, `loai`, `loai_nhom` (không chép, ghi lý do). Gói được duyệt còn phải có giấy phép mở, chạy được trên bản Civi hiện tại và khớp sha256.
3. Chép **nguyên vẹn** tệp zip (giữ sha256 của Javis Store), mã nguồn và logo vào `goc-javis/`; Javis lên bản mới thì tự cập nhật; gói bị bỏ duyệt thì bị dọn.
4. Gói mới chưa có trong luật **không tự chép**: nằm ở mục "Chờ duyệt" của `bao-cao/quet-javis-store.md` và bản tóm tắt của lần chạy. Admin duyệt bằng cách thêm mã gói vào `duyet`.

Gói chép về vẫn đi qua mọi rào của CBCC OS: gói có mã Python cài xong ở trạng thái tắt; tool gửi Zalo bị `cbcc-zalo-guard` chặn; tài liệu mật, nội bộ bị `cbcc-an-toan` chặn.

## Thư viện Repo
Danh sách repo GitHub chọn lọc để mở rộng CBCC OS và FINE AI. Cả hai cùng đọc `thu-vien-repo/index.json` (định dạng `civi-repo-library`): CBCC OS hiện nó ở tab **Thư viện Repo** của trang Civi Store, FINE AI ở trang admin.
1. Admin duyệt repo trong `nguon/san-repo.json`, mục `duyet`: mỗi repo một nhóm, dự án dùng (`fine`, `cbcc`), ghi chú, và nếu là MCP server hoặc skill thì thêm `gan` (cách gắn).
2. Job **Săn repo** (`.github/workflows/san-repo.yml`) chạy mỗi ngày lúc 02:47 giờ Việt Nam, khi Admin sửa luật, hoặc bấm tay: đọc thông tin, README và giấy phép của repo đã duyệt từ GitHub, chấm điểm 0-100 (giấy phép, độ mới, độ phổ biến, hợp bộ máy, tiếng Việt), viết `thu-vien-repo/`.
3. Repo mới tìm được theo truy vấn của từng nhóm **không tự vào thư viện**: nằm ở mục "Chờ duyệt" của `bao-cao/san-repo.md`. Chỉ đề xuất repo có giấy phép mở trong `giay_phep_cho_phep`, đủ sao và còn được cập nhật.

Mỗi repo trong thư viện có link GitHub, ZIP mã nguồn và lệnh `git clone`. Thứ được gắn từ thư viện luôn vào ở trạng thái tắt: MCP quyền chỉ đọc, skill nằm trong `skills/.disabled/`, người dùng tự bật khi đã tin.

## Cấu trúc
```
packs/<id>/            nguồn của từng gói (javis-pack.yaml, skills/, agents/, workflows/)
dist/<id>-<ver>.zip    gói đã đóng, CBCC OS tải về từ đây
index.json             chỉ mục CBCC OS đọc (định dạng javis-pack-index)
tools/build.py         kiểm Hiến chương, đóng zip tất định, gộp gói kết nối chép về, viết lại index.json
tools/quet_javis_store.py  quét Javis Store, lọc kết nối, chép gói đã duyệt
nguon/loc-ket-noi.json Admin duyệt / loại gói kết nối tại đây
nguon/san-repo.json    Admin duyệt repo cho Thư viện Repo, truy vấn săn repo mới
tools/san_repo.py      đọc repo đã duyệt, chấm điểm, săn đề xuất mới, viết thu-vien-repo/
thu-vien-repo/         Thư viện Repo (index.json + readme/), job Săn repo tự viết
goc-javis/             bản chép gói kết nối từ Javis Store (mã nguồn, logo, index-ket-noi.json)
bao-cao/               báo cáo lần quét gần nhất
HIEN-CHUONG.md         luật bắt buộc cho mọi skill
```

## Phát hành một thay đổi (Admin)
1. Sửa trong `packs/<id>/`, **tăng `version`** trong `javis-pack.yaml`.
2. `python3 tools/build.py` (cần PyYAML). Lỗi Hiến chương thì sửa đến khi "Đạt".
3. Commit cả `packs/`, `dist/`, `index.json`, đẩy lên `main`. Máy người dùng thấy bản mới ở lần làm mới danh mục kế tiếp.

## Kho công khai
Kho để công khai từ 28/11/2026: CBCC OS tải danh mục và gói trực tiếp, người dùng không cần token hay cấu hình gì. Vì công khai, **không bao giờ** đưa vào đây văn bản nội bộ, dữ liệu cá nhân, khóa truy cập hay tài liệu mật.
