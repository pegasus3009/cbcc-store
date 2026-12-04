"""Kiểm bộ quét Javis Store trên một bản Javis Store giả (không cần mạng).

    python3 tests/test_quet_javis_store.py
"""
import hashlib
import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
loi = []


def check(ten, dk, them=""):
    print(("ok   " if dk else "FAIL ") + ten + (f"  {them}" if them and not dk else ""))
    if not dk:
        loi.append(ten)


def nap(tmp: Path):
    """Nạp tools/quet_javis_store.py trỏ mọi đường dẫn vào thư mục tạm."""
    spec = importlib.util.spec_from_file_location("quet", GOC / "tools/quet_javis_store.py")
    q = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(q)
    q.GOC = tmp
    q.LUAT = tmp / "nguon/loc-ket-noi.json"
    q.THU_MUC = tmp / "goc-javis"
    q.CHI_MUC = tmp / "goc-javis/index-ket-noi.json"
    q.BAO_CAO = tmp / "bao-cao/quet-javis-store.md"
    q.DIST = tmp / "dist"
    return q


def tao_goi(nguon: Path, pid: str, ver: str, cat: str, provides: dict, lic="MIT", app=">=0.55.27", noi_dung=b"x",
            kind="connector", lic_zip=None, ten_zip=None):
    d = nguon / "packs" / pid
    (d / "assets").mkdir(parents=True, exist_ok=True)
    (d / "javis-pack.yaml").write_text(f"id: {pid}\nversion: {ver}\nlicense: {lic}\ncompat:\n  app: \"{app}\"\n",
                                       encoding="utf-8")
    (d / "assets/logo.png").write_bytes(b"\x89PNG")
    z = nguon / "dist" / (ten_zip or f"{pid.replace('.', '-')}-{ver}.zip")
    z.parent.mkdir(exist_ok=True)
    # Zip phát hành thật: có javis-pack.yaml bên trong (giấy phép có thể khác mã nguồn để kiểm B2).
    with zipfile.ZipFile(z, "w") as zf:
        zf.writestr(zipfile.ZipInfo("javis-pack.yaml", (2020, 1, 1, 0, 0, 0)),
                    f"id: {pid}\nversion: {ver}\nlicense: {lic_zip or lic}\ncompat:\n  app: \"{app}\"\n")
        zf.writestr(zipfile.ZipInfo("data.bin", (2020, 1, 1, 0, 0, 0)), noi_dung + ver.encode())
    return {"id": pid, "kind": kind, "name": {"vi": pid}, "version": ver, "category": cat, "tier": "data",
            "provides": provides, "icon": f"packs/{pid}/assets/logo.png",
            "download": {"url": f"dist/{z.name}", "sha256": hashlib.sha256(z.read_bytes()).hexdigest(),
                         "size": z.stat().st_size}}


def ghi_index(nguon: Path, packs: list):
    (nguon / "index.json").write_text(json.dumps({"format": "javis-pack-index", "packs": packs}), encoding="utf-8")
    subprocess.run(["git", "-C", str(nguon), "add", "-A"], check=True, capture_output=True)
    subprocess.run(["git", "-C", str(nguon), "-c", "user.email=t@t", "-c", "user.name=t", "commit", "-qm", "x"],
                   check=True, capture_output=True)


tmp = Path(tempfile.mkdtemp(prefix="civi-store-"))
(tmp / "nguon").mkdir()
luat = {"nguon": {"repo": "blogminhquy/javis-store", "ref": "main", "index": ""}, "app_hien_tai": "0.646.0",
        "giay_phep_cho_phep": ["MIT"], "duyet": {"javis.gmail": "thư", "javis.moi-app": "cần app mới",
                                                  "javis.dong": "giấy phép đóng"},
        "can_nhac": {"javis.keep": "token"}, "loai_nhom": {"ban-hang": "bán hàng"}, "loai": {"javis.gate": "lộ"}}
(tmp / "nguon/loc-ket-noi.json").write_text(json.dumps(luat, ensure_ascii=False), encoding="utf-8")
nguon = Path(tempfile.mkdtemp(prefix="javis-store-gia-"))
subprocess.run(["git", "init", "-q", str(nguon)], check=True)
packs = [tao_goi(nguon, "javis.gmail", "1.0.0", "van-phong", {"connectors": ["gmail"]}),
         tao_goi(nguon, "javis.moi-app", "1.0.0", "van-phong", {"connectors": ["a"]}, app=">=0.700.0"),
         tao_goi(nguon, "javis.dong", "1.0.0", "van-phong", {"connectors": ["b"]}, lic="PolyForm-Noncommercial-1.0.0"),
         tao_goi(nguon, "javis.keep", "1.0.0", "van-phong", {"connectors": ["keep"]}),
         tao_goi(nguon, "javis.pos", "1.0.0", "ban-hang", {"connectors": ["pos"]}),
         tao_goi(nguon, "javis.gate", "1.0.0", "tro-ly-ai", {}),
         tao_goi(nguon, "javis.skill-x", "1.0.0", "khac", {"skills": ["s"]}, kind="skill")]
ghi_index(nguon, packs)

q = nap(tmp)
sys.argv = ["x", "--tu", str(nguon)]
q.main()
ci = json.loads((tmp / "goc-javis/index-ket-noi.json").read_text(encoding="utf-8"))
ids = [m["id"] for m in ci["packs"]]
bc = (tmp / "bao-cao/quet-javis-store.md").read_text(encoding="utf-8")
check("chỉ chép gói đã duyệt và đạt kiểm tra", ids == ["javis.gmail"], str(ids))
check("gói cần app mới hơn: không chép, báo lý do", "cần app >=0.700.0" in bc)
check("giấy phép đóng: không chép, báo lý do", "PolyForm-Noncommercial" in bc and "javis.dong" not in ids)
check("cân nhắc, loại nhóm, loại từng gói đều ghi lý do", "token" in bc and "bán hàng" in bc and "lộ" in bc)
check("gói không phải kết nối (skill) không vào báo cáo", "javis.skill-x" not in bc)
g = ci["packs"][0]
z = tmp / "dist" / g["_nguon"]["zip"]
check("tệp zip giữ nguyên sha256 của Javis Store", hashlib.sha256(z.read_bytes()).hexdigest() == packs[0]["download"]["sha256"])
check("đường tải trỏ về Civi Store", g["download"]["url"].startswith("https://raw.githubusercontent.com/pegasus3009/cbcc-store/main/dist/"))
check("logo trỏ vào bản chép trong repo", g["icon"] == "goc-javis/packs/javis.gmail/assets/logo.png"
      and (tmp / g["icon"]).is_file())
check("ghi nguồn gốc upstream kèm commit", g["upstream"]["repo"] == "blogminhquy/javis-store" and len(g["upstream"]["commit"]) >= 7)
check("chép cả mã nguồn gói để đọc được", (tmp / "goc-javis/packs/javis.gmail/javis-pack.yaml").is_file())

q.main()
check("quét lại không đổi gì", "không đổi" in (tmp / "bao-cao/quet-javis-store.md").read_text(encoding="utf-8"))

packs[0] = tao_goi(nguon, "javis.gmail", "1.1.0", "van-phong", {"connectors": ["gmail"]})
packs.append(tao_goi(nguon, "javis.zalo-moi", "1.0.0", "nhan-tin", {"connectors": ["z"]}))
ghi_index(nguon, packs)
q.main()
ci = json.loads((tmp / "goc-javis/index-ket-noi.json").read_text(encoding="utf-8"))
bc = (tmp / "bao-cao/quet-javis-store.md").read_text(encoding="utf-8")
check("Javis lên bản mới: tự cập nhật", ci["packs"][0]["version"] == "1.1.0" and "1.0.0 → 1.1.0" in bc)
check("bản cũ bị dọn khỏi dist/", not z.exists() and (tmp / "dist" / ci["packs"][0]["_nguon"]["zip"]).is_file())
check("gói mới chưa có trong luật: chờ duyệt, không chép", "Chờ duyệt" in bc and "javis.zalo-moi" in bc
      and "javis.zalo-moi" not in [m["id"] for m in ci["packs"]])

# sha256 sai ở bản mới: giữ bản đang chạy, báo không đạt
packs[0]["version"] = "1.2.0"
packs[0]["download"]["sha256"] = "0" * 64
ghi_index(nguon, packs)
q.main()
ci = json.loads((tmp / "goc-javis/index-ket-noi.json").read_text(encoding="utf-8"))
bc = (tmp / "bao-cao/quet-javis-store.md").read_text(encoding="utf-8")
check("sha256 sai: không chép, báo không đạt", "sha256" in bc and "không chép được" in bc)
check("sha256 sai: giữ bản đang chạy", [m["version"] for m in ci["packs"]] == ["1.1.0"])

# Gói đã duyệt chứa symlink trỏ ra ngoài: từ chối, không chép nội dung tệp đích
bi_mat = Path(tempfile.mkdtemp()) / "config"
bi_mat.write_text("token=BIMAT", encoding="utf-8")
packs[0] = tao_goi(nguon, "javis.gmail", "1.3.0", "van-phong", {"connectors": ["gmail"]})
(nguon / "packs/javis.gmail/assets/lo.png").symlink_to(bi_mat)
ghi_index(nguon, packs)
q.main()
bc = (tmp / "bao-cao/quet-javis-store.md").read_text(encoding="utf-8")
check("symlink trong gói: từ chối cả gói", "symlink" in bc)
check("symlink: không có nội dung tệp ngoài trong repo",
      not any("BIMAT" in f.read_text(errors="ignore") for f in tmp.rglob("*") if f.is_file() and not f.is_symlink()))
(nguon / "packs/javis.gmail/assets/lo.png").unlink()

# Admin bỏ duyệt: lần quét sau xoá bản chép
luat["duyet"].pop("javis.gmail")
(tmp / "nguon/loc-ket-noi.json").write_text(json.dumps(luat, ensure_ascii=False), encoding="utf-8")
q.main()
ci = json.loads((tmp / "goc-javis/index-ket-noi.json").read_text(encoding="utf-8"))
check("bỏ duyệt: gói rời Civi Store, tệp bị dọn", ci["packs"] == [] and not list((tmp / "dist").glob("javis-gmail-*"))
      and not (tmp / "goc-javis/packs/javis.gmail").exists())

# ---- Nhóm B (04/12/2026) ----
# B6: so phiên bản đủ 3 số; B1: cú pháp compat
check("B6 '1.2' bằng '1.2.0'", q._ver("1.2") == q._ver("1.2.0"))
for dai, ban, mong in [(">=0.55.27", "0.646.0", True), (">=0.700.0", "0.646.0", False), ("^0.646.0", "0.646.3", True),
                       ("^0.640.0", "0.646.0", False), ("~0.646", "0.646.9", True), (">=0.60 <0.646", "0.646.0", False),
                       (">=0.60, <1.0", "0.646.0", True), ("0.646.0", "0.646.0", True), ("whatsapp:1.0", "0.646.0", False),
                       (">= 0.55", "0.646.0", True), ("", "0.646.0", True), ("latest", "0.646.0", False)]:
    check(f"B1 compat {dai!r} với {ban}: {'khớp' if mong else 'không khớp'}", q.hop_compat(dai, ban)[0] is mong,
          str(q.hop_compat(dai, ban)))

luat["duyet"]["javis.gmail"] = "thư"
luat["duyet"]["javis.lech"] = "giấy phép trong zip khác mã nguồn"
luat["duyet"]["javis.trung"] = "mã trùng"
luat["duyet"]["javis.dung-ten"] = "tên zip trùng gói riêng"
(tmp / "nguon/loc-ket-noi.json").write_text(json.dumps(luat, ensure_ascii=False), encoding="utf-8")
(tmp / "dist").mkdir(exist_ok=True)
(tmp / "dist/javis-dung-ten-1.0.0.zip").write_bytes(b"GOI RIENG CUA CIVI STORE")
g1 = tao_goi(nguon, "javis.gmail", "1.4.0", "van-phong", {"connectors": ["gmail"]})
g1["price"] = 99000
g1["purchase_url"] = "https://mua.example"
packs = [g1,
         tao_goi(nguon, "javis.lech", "1.0.0", "van-phong", {"connectors": ["l"]}, lic_zip="PolyForm-Noncommercial-1.0.0"),
         tao_goi(nguon, "javis.trung", "1.0.0", "van-phong", {"connectors": ["t"]}),
         tao_goi(nguon, "javis.trung", "1.0.1", "van-phong", {"connectors": ["t"]}),
         tao_goi(nguon, "javis.dung-ten", "1.0.0", "van-phong", {"connectors": ["d"]})]
ghi_index(nguon, packs)
q.main()
ci = json.loads((tmp / "goc-javis/index-ket-noi.json").read_text(encoding="utf-8"))
bc = (tmp / "bao-cao/quet-javis-store.md").read_text(encoding="utf-8")
ids = [m["id"] for m in ci["packs"]]
check("B2 giấy phép đọc từ zip phát hành (zip đóng, mã nguồn MIT): không chép", "javis.lech" not in ids
      and "PolyForm" in bc, str(ids))
check("B3 tên zip trùng gói riêng của Civi Store: không chép, không đè",
      "javis.dung-ten" not in ids and (tmp / "dist/javis-dung-ten-1.0.0.zip").read_bytes() == b"GOI RIENG CUA CIVI STORE")
check("B4 mã gói trùng trong index: không chép, báo lý do", "javis.trung" not in ids and "xuất hiện 2 lần" in bc)
gm = next((m for m in ci["packs"] if m["id"] == "javis.gmail"), {})
check("B5 chỉ giữ trường cần: bỏ price, purchase_url", gm and "price" not in gm and "purchase_url" not in gm
      and gm.get("name") and gm.get("upstream"), str(sorted(gm)))

shutil.rmtree(tmp, ignore_errors=True)
shutil.rmtree(nguon, ignore_errors=True)
if loi:
    print(f"\nFAIL: {len(loi)} lỗi: {loi}")
    sys.exit(1)
print("\nOK - test_quet_javis_store: tất cả pass")
