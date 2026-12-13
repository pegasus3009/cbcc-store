"""Tiến trình chạy nền của một việc: đọc params.json, gọi đúng hàm, ghi status.json."""
from __future__ import annotations

import json
import sys
import time
import traceback
from pathlib import Path

from . import jobs


def main() -> None:
    d = Path(sys.argv[1])
    params = json.loads((d / "params.json").read_text(encoding="utf-8"))
    jobs.write_status(d, state="running")
    try:
        if params["kind"] == "ghi-am":
            from .ghi_am import run_job
        elif params["kind"] == "ocr":
            from .ocr_pdf import run_job
        else:
            raise ValueError("Loại việc lạ: " + str(params["kind"]))
        outputs = run_job(params, lambda pct, note="": jobs.write_status(d, progress=int(pct), note=note))
        jobs.write_status(d, state="done", progress=100, outputs=outputs, finished=time.time())
    except Exception as e:  # noqa: BLE001 - mọi lỗi đều phải tới tay người dùng qua status.json
        traceback.print_exc()
        jobs.write_status(d, state="error", error=f"{type(e).__name__}: {e}"[:800])


if __name__ == "__main__":
    main()
