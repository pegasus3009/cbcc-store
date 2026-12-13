"""Việc chạy nền cho các thao tác lâu (chép lời, OCR).

Mỗi lần gọi công cụ MCP chỉ được chờ khoảng 2 phút, còn chép lời một cuộc họp hay OCR một tập hồ sơ trên máy chủ nhỏ có
thể mất nửa giờ. Nên công cụ chỉ KHỞI ĐỘNG một tiến trình con tách rời (sống tiếp cả khi máy chủ MCP bị đóng vì rảnh),
trả mã việc, rồi một công cụ khác đọc tiến độ và kết quả từ thư mục của việc đó.

Mỗi loại việc chỉ chạy MỘT việc một lúc: hai việc nặng cùng lúc trên máy 2 CPU sẽ làm chậm chính CBCC OS.
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import time
import uuid
from pathlib import Path

JOB_ID = re.compile(r"^[a-z-]{2,20}-[0-9a-f]{12}$")
KEEP_DAYS = 14


def base() -> Path:
    root = os.environ.get("CBCC_CONG_CU_STATE") or str(Path.home() / ".cache" / "cbcc-cong-cu")
    p = Path(root) / "jobs"
    p.mkdir(parents=True, exist_ok=True)
    return p


def _alive(pid: int) -> bool:
    try:
        os.kill(pid, 0)
    except (OSError, ValueError):
        return False
    return True


def read_status(job_dir: Path) -> dict:
    try:
        return json.loads((job_dir / "status.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def write_status(job_dir: Path, **fields) -> None:
    st = read_status(job_dir)
    st.update(fields, updated=time.time())
    tmp = job_dir / "status.json.tmp"
    tmp.write_text(json.dumps(st, ensure_ascii=False), encoding="utf-8")
    tmp.replace(job_dir / "status.json")


def running(kind: str) -> str | None:
    """Mã việc cùng loại đang chạy, nếu có."""
    for d in base().glob(kind + "-*"):
        st = read_status(d)
        if st.get("state") in ("queued", "running") and _alive(int(st.get("pid") or 0)):
            return d.name
    return None


def _cleanup() -> None:
    cut = time.time() - KEEP_DAYS * 86400
    for d in base().iterdir():
        try:
            if d.is_dir() and d.stat().st_mtime < cut:
                for f in d.iterdir():
                    f.unlink()
                d.rmdir()
        except OSError:
            pass


def start(kind: str, params: dict) -> dict:
    """Khởi động `python -m cbcc_cong_cu.worker <thư mục việc>`; trả {ok, job} hoặc {ok: False, error}."""
    _cleanup()
    busy = running(kind)
    if busy:
        return {"ok": False, "error": f"Đang có việc {busy} chạy. Chờ xong rồi gọi lại (xem bằng xem_viec)."}
    job = f"{kind}-{uuid.uuid4().hex[:12]}"
    d = base() / job
    d.mkdir()
    (d / "params.json").write_text(json.dumps({"kind": kind, **params}, ensure_ascii=False), encoding="utf-8")
    write_status(d, state="queued", started=time.time(), progress=0)
    log = open(d / "worker.log", "ab")
    proc = subprocess.Popen([sys.executable, "-m", "cbcc_cong_cu.worker", str(d)], stdin=subprocess.DEVNULL,
                            stdout=log, stderr=log, start_new_session=True, close_fds=True)
    log.close()
    write_status(d, pid=proc.pid)
    return {"ok": True, "job": job}


def view(job: str, max_chars: int = 60000) -> dict:
    if not isinstance(job, str) or not JOB_ID.match(job):
        return {"ok": False, "error": "Mã việc không hợp lệ."}
    d = base() / job
    if not d.is_dir():
        return {"ok": False, "error": "Không thấy việc này (việc cũ hơn 14 ngày đã được dọn)."}
    st = read_status(d)
    if st.get("state") in ("queued", "running") and not _alive(int(st.get("pid") or 0)):
        st["state"] = "error"
        st["error"] = "Tiến trình đã dừng giữa chừng (máy khởi động lại hoặc hết bộ nhớ). Hãy chạy lại."
    out = {"ok": True, "job": job, "state": st.get("state"), "progress": st.get("progress", 0),
           "elapsed_s": round(time.time() - float(st.get("started") or time.time())),
           "note": st.get("note", "")}
    if st.get("state") == "error":
        out["error"] = st.get("error") or "Lỗi không rõ, xem worker.log."
    if st.get("state") == "done":
        out["outputs"] = st.get("outputs", {})
        text_file = (st.get("outputs") or {}).get("text")
        if text_file and Path(text_file).is_file():
            text = Path(text_file).read_text(encoding="utf-8", errors="replace")
            out["text"] = text[:max_chars]
            if len(text) > max_chars:
                out["truncated"] = f"Đã cắt ở {max_chars} ký tự; bản đủ ở {text_file}"
    return out
