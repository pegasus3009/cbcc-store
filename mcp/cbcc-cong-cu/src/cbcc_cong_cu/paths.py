"""Chỉ đọc tệp nằm trong các thư mục được phép (bộ não, kho tài liệu), không đọc tệp cấu hình hay khoá."""
from __future__ import annotations

import os
from pathlib import Path

DEFAULT_ROOTS = ("/brains", "/data/vault", "/data/brain")


def roots() -> list[Path]:
    raw = os.environ.get("CBCC_CONG_CU_ROOTS", "")
    items = [p for p in raw.split(os.pathsep) if p.strip()] or list(DEFAULT_ROOTS)
    found = [Path(p).resolve() for p in items if Path(p).is_dir()]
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
    """`<tên>.<suffix>` cạnh tệp gốc; đã có thì thêm số, không ghi đè."""
    out = src.with_name(f"{src.stem}.{suffix}")
    n = 2
    while out.exists():
        out = src.with_name(f"{src.stem}.{n}.{suffix}")
        n += 1
    return out
