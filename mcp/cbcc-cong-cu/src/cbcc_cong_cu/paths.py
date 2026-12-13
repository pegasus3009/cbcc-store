"""Chỉ đọc tệp nằm trong các thư mục được phép (bộ não, kho tài liệu), không đọc tệp cấu hình hay khoá."""
from __future__ import annotations

import os
from pathlib import Path

DEFAULT_ROOTS = ("/brains", "/data/vault", "/data/brain")


def roots() -> list[Path]:
    raw = os.environ.get("CBCC_CONG_CU_ROOTS", "")
    items = [p for p in raw.split(os.pathsep) if p.strip()]
    if items:
        found = [Path(p).resolve() for p in items if Path(p).is_dir()]
        if not found:
            # Khai sai thì báo, không lặng lẽ mở rộng ra cả thư mục nhà.
            raise ValueError("CBCC_CONG_CU_ROOTS không trỏ tới thư mục nào có thật: " + raw)
        return found
    found = [Path(p).resolve() for p in DEFAULT_ROOTS if Path(p).is_dir()]
    # Ngoài Docker (máy Windows, máy cá nhân) thì không có các thư mục trên: dùng thư mục nhà.
    return found or [Path.home().resolve()]


def input_file(path: str, exts: tuple[str, ...]) -> Path:
    """Tệp đầu vào đã kiểm, hoặc ValueError với lý do đọc được."""
    if not isinstance(path, str) or not path.strip():
        raise ValueError("Thiếu đường dẫn tệp.")
    p = Path(path.strip()).expanduser()
    if not p.is_absolute():
        p = roots()[0] / p
    p = p.resolve()
    if not any(p == r or r in p.parents for r in roots()):
        raise ValueError("Tệp nằm ngoài thư mục được phép: " + ", ".join(str(r) for r in roots()))
    if not p.is_file():
        raise ValueError(f"Không thấy tệp: {p}")
    if exts and p.suffix.lower() not in exts:
        raise ValueError(f"Chỉ nhận tệp {', '.join(exts)}; tệp này là {p.suffix or 'không đuôi'}.")
    return p


def free_output(src: Path, suffix: str) -> Path:
    """GIỮ CHỖ `<tên>.<suffix>` cạnh tệp gốc: tạo tệp rỗng bằng O_EXCL (không đi theo liên kết, không ghi đè), đã có
    thì thêm số. Trả đường dẫn tệp đã tạo; người gọi ghi vào bằng mode "w" lên chính tệp thường này."""
    flags = os.O_CREAT | os.O_EXCL | os.O_WRONLY | getattr(os, "O_NOFOLLOW", 0)
    for n in range(1, 1000):
        out = src.with_name(f"{src.stem}.{suffix}" if n == 1 else f"{src.stem}.{n}.{suffix}")
        if os.path.lexists(out):
            continue
        try:
            os.close(os.open(out, flags, 0o644))
            return out
        except FileExistsError:
            continue
    raise ValueError("Quá nhiều bản kết quả cạnh tệp gốc; dọn bớt rồi chạy lại.")
