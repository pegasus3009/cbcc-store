"""Tiến trình chạy nền của một việc: đọc params.json, gọi đúng hàm, ghi status.json kèm nhịp mỗi 15 giây."""
from __future__ import annotations

import json
import os
import sys
import threading
import time
import traceback
from pathlib import Path

from . import jobs


def main() -> None:
    d = Path(sys.argv[1])
    lock = threading.Lock()
    stop = threading.Event()

    def status(**f):
        with lock:
            jobs.write_status(d, **f)

    def beat():
        while not stop.wait(jobs.BEAT_EVERY):
            status(beat=time.time())

    try:
        status(state="running", pid=os.getpid(), beat=time.time())
        threading.Thread(target=beat, daemon=True).start()
        params = json.loads((d / "params.json").read_text(encoding="utf-8"))
        if params["kind"] == "ghi-am":
            from .ghi_am import run_job
        elif params["kind"] == "ocr":
            from .ocr_pdf import run_job
        else:
            raise ValueError("Loại việc lạ: " + str(params["kind"]))
        outputs = run_job(params, lambda pct, note="": status(progress=int(pct), note=note, beat=time.time()))
        stop.set()
        status(state="done", progress=100, outputs=outputs, finished=time.time())
    except BaseException as e:  # noqa: BLE001 - mọi lỗi đều phải tới tay người dùng qua status.json
        stop.set()
        traceback.print_exc()
        status(state="error", error=f"{type(e).__name__}: {e}"[:800], finished=time.time())


if __name__ == "__main__":
    main()
