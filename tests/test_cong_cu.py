"""Kiểm gói mcp/cbcc-cong-cu: chặn đường dẫn, việc nền, chép lời (mô hình giả), tiếng Việt khi có underthesea."""
import json
import os
import sys
import tempfile
import time
import types
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "mcp" / "cbcc-cong-cu" / "src"))
work = Path(tempfile.mkdtemp())
(work / "root").mkdir()
os.environ["CBCC_CONG_CU_ROOTS"] = str(work / "root")
os.environ["CBCC_CONG_CU_STATE"] = str(work / "state")
os.environ["PYTHONPATH"] = str(ROOT / "mcp" / "cbcc-cong-cu" / "src") + os.pathsep + str(work / "fake")

from cbcc_cong_cu import jobs, paths  # noqa: E402

fails = []


def check(name, cond, extra=None):
    print(("ok   " if cond else "FAIL ") + name + ("" if cond else f"  {extra}"))
    if not cond:
        fails.append(name)


# ---- đường dẫn
(work / "root" / "hop.mp3").write_bytes(b"x")
(work / "ngoai.mp3").write_bytes(b"x")
check("tệp trong thư mục cho phép", paths.input_file("hop.mp3", (".mp3",)).name == "hop.mp3")
for bad, why in ((str(work / "ngoai.mp3"), "ngoài"), ("../ngoai.mp3", "thoát bằng .."), ("hop.exe", "đuôi lạ"),
                 ("", "trống"), ("khong-co.mp3", "không có")):
    try:
        paths.input_file(bad, (".mp3",))
        check("từ chối " + why, False)
    except ValueError:
        check("từ chối " + why, True)
(work / "root" / "hop.chep-loi.txt").write_text("cũ")
check("không ghi đè kết quả cũ", paths.free_output(work / "root" / "hop.mp3", "chep-loi.txt").name == "hop.2.chep-loi.txt")
check("mã việc lạ bị từ chối", not jobs.view("../../etc")["ok"] and not jobs.view("ghi-am-zz")["ok"])

# ---- chép lời với faster_whisper giả (máy kiểm thử không tải mô hình)
fake = work / "fake" / "faster_whisper"
fake.mkdir(parents=True)
(fake / "__init__.py").write_text('''
from types import SimpleNamespace as S
class WhisperModel:
    def __init__(self, name, **kw):
        self.name = name
    def transcribe(self, path, **kw):
        segs = [S(start=0.0, end=4.2, text=" Khai mạc cuộc họp."), S(start=4.2, end=3725.5, text=" Kết luận.")]
        return iter(segs), S(duration=3725.5)
''')
from cbcc_cong_cu import ghi_am  # noqa: E402

r = ghi_am.bat_dau_chep_loi("hop.mp3", "tiny")
check("bắt đầu chép lời", r.get("ok"), r)
for _ in range(100):
    v = ghi_am.xem_viec(r["job"])
    if v["state"] in ("done", "error"):
        break
    time.sleep(0.1)
check("chép lời xong", v["state"] == "done", v)
check("bản chép có mốc thời gian", "[00:00] Khai mạc cuộc họp." in v.get("text", "")
      and "[00:04] Kết luận." in v.get("text", ""), v.get("text"))
srt = Path(v["outputs"]["srt"]).read_text(encoding="utf-8")
check("tệp srt đúng dạng", "00:00:04,200 --> 01:02:05,500" in srt, srt)
check("mô hình lạ bị từ chối", not ghi_am.bat_dau_chep_loi("hop.mp3", "huge-evil")["ok"])
st = jobs.base() / r["job"] / "status.json"
d = json.loads(st.read_text())
d.update(state="running", beat=time.time() - 600, updated=time.time() - 600)
st.write_text(json.dumps(d))
check("việc mất nhịp báo lỗi", ghi_am.xem_viec(r["job"])["state"] == "error")
check("việc mất nhịp không chặn việc mới", jobs.running("ghi-am") is None)
d.update(state="running", beat=time.time())
st.write_text(json.dumps(d))
check("việc còn nhịp chặn việc mới cùng loại", not ghi_am.bat_dau_chep_loi("hop.mp3", "tiny")["ok"])
d.update(state="done")
st.write_text(json.dumps(d))
link = work / "root" / "hop.x.txt"
link.symlink_to(work / "ngoai-moi.txt")
check("không ghi qua liên kết hỏng", paths.free_output(work / "root" / "hop.mp3", "x.txt").name == "hop.2.x.txt"
      and not (work / "ngoai-moi.txt").exists())
os.environ["CBCC_CONG_CU_ROOTS"] = str(work / "khong-co")
try:
    paths.roots()
    check("khai sai thư mục cho phép thì báo lỗi", False)
except ValueError:
    check("khai sai thư mục cho phép thì báo lỗi", True)
os.environ["CBCC_CONG_CU_ROOTS"] = str(work / "root")

# ---- tiếng Việt (chỉ khi máy có underthesea)
try:
    import underthesea  # noqa: F401
    from cbcc_cong_cu import tieng_viet as tv
    out = tv.chuan_hoa_dau("Thuý khoẻ,  hoà giải.")
    check("chuẩn hoá dấu giữ khoảng trắng", out["van_ban"] == "Thúy khỏe,  hòa giải." and out["so_tu_doi"] == 3, out)
    check("văn bản trống báo lỗi", tv.tach_cau("")["ok"] is False)
except ImportError:
    print("skip tiếng Việt: máy không có underthesea")

print("\n" + ("PASS" if not fails else f"FAIL {len(fails)}: {fails}"))
raise SystemExit(1 if fails else 0)
