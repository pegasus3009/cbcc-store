#!/usr/bin/env python3
"""Quét Javis Store trên GitHub, lọc gói KẾT NỐI theo `nguon/loc-ket-noi.json`, chép gói đã duyệt về Civi Store.

    python3 tools/quet_javis_store.py --tu <thư mục clone blogminhquy/javis-store>
    python3 tools/quet_javis_store.py                # tự clone (cần git và mạng tới github.com)

Job `.github/workflows/quet-javis-store.yml` chạy tệp này mỗi ngày rồi `tools/build.py`.

Luật (Admin là người duyệt, script không tự duyệt gì):
  - Gói kết nối = gói cung cấp `connectors` hoặc `channels`, hoặc gói có tên trong tệp luật (như `javis.zalo`).
  - `duyet`: chép về NGUYÊN VẸN (tệp zip giữ đúng sha256 của Javis Store, mã nguồn để ở `goc-javis/packs/<id>/`),
    tự lên bản mới khi Javis Store lên bản. Vẫn phải qua: giấy phép mở, bản app hiện tại đủ chạy, sha256 khớp.
  - `can_nhac`, `loai`, `loai_nhom`: không chép, ghi lý do vào báo cáo.
  - Gói mới chưa có trong luật: KHÔNG chép, vào mục "Chờ duyệt" của `bao-cao/quet-javis-store.md`.
Gói từng được duyệt mà nay bị bỏ khỏi `duyet` thì tệp chép về bị xoá ở lần quét sau.
"""
from __future__ import annotations

import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import date
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
LUAT = GOC / "nguon" / "loc-ket-noi.json"
THU_MUC = GOC / "goc-javis"
CHI_MUC = THU_MUC / "index-ket-noi.json"
BAO_CAO = GOC / "bao-cao" / "quet-javis-store.md"
DIST = GOC / "dist"
RAW = "https://raw.githubusercontent.com/pegasus3009/cbcc-store/main/"


def _ver(s: str) -> tuple:
    return tuple(int(x) for x in re.findall(r"\d+", s or "")[:3]) or (0,)


def doc_manifest(p: Path) -> dict:
    """Đọc vài khoá phẳng cần dùng từ javis-pack.yaml (không cần PyYAML)."""
    out = {"license": "", "app": ""}
    try:
        t = p.read_text(encoding="utf-8")
    except OSError:
        return out
    m = re.search(r"^license:\s*[\"']?([^\"'\n#]+)", t, re.M)
    if m:
        out["license"] = m.group(1).strip()
    m = re.search(r"app:\s*[\"']?>=\s*([0-9.]+)", t)
    if m:
        out["app"] = m.group(1)
    return out


def la_ket_noi(p: dict, luat: dict) -> bool:
    pv = {k for k, v in (p.get("provides") or {}).items() if v}
    ten = set(luat["duyet"]) | set(luat["can_nhac"]) | set(luat["loai"])
    return bool({"connectors", "channels"} & pv) or p.get("kind") == "connector" or p["id"] in ten


def phan_loai(p: dict, luat: dict, man: dict) -> tuple[str, str]:
    """('duyet'|'can_nhac'|'loai'|'cho_duyet'|'khong_dat', lý do)."""
    pid = p["id"]
    if pid in luat["loai"]:
        return "loai", luat["loai"][pid]
    if pid in luat["can_nhac"]:
        return "can_nhac", luat["can_nhac"][pid]
    if pid in luat["duyet"]:
        if man["license"] not in luat["giay_phep_cho_phep"]:
            return "khong_dat", f"giấy phép '{man['license'] or 'không ghi'}' không thuộc danh sách cho phép"
        if man["app"] and _ver(man["app"]) > _ver(luat["app_hien_tai"]):
            return "khong_dat", f"cần app >= {man['app']}, Civi đang ở {luat['app_hien_tai']}"
        return "duyet", luat["duyet"][pid]
    nhom = p.get("category") or ""
    if nhom in luat["loai_nhom"]:
        return "loai", f"nhóm '{nhom}': {luat['loai_nhom'][nhom]}"
    return "cho_duyet", "gói mới, chưa có trong luật"


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def chep_goi(p: dict, nguon: Path, commit: str, luat: dict, hom_nay: str) -> dict:
    """Chép một gói đã duyệt. Trả mục index của Civi Store; ném ValueError nếu không an toàn."""
    tai = p.get("download") or {}
    rel = str(tai.get("url") or "")
    if rel.startswith(("http:", "https:", "/")) or ".." in rel or not rel.startswith("dist/"):
        raise ValueError(f"đường tải lạ: {rel!r}")
    if not re.fullmatch(r"javis\.[a-z0-9][a-z0-9.-]{0,62}", p["id"]) or ".." in p["id"]:
        raise ValueError(f"mã gói lạ: {p['id']!r}")
    zip_goc = nguon / rel
    goc_nguon = nguon.resolve()
    if zip_goc.is_symlink() or goc_nguon not in zip_goc.resolve().parents:
        raise ValueError("tệp zip là symlink hoặc nằm ngoài Javis Store")
    if not re.fullmatch(r"javis-[a-z0-9.-]+\.zip", zip_goc.name):
        raise ValueError(f"tên tệp zip lạ: {zip_goc.name!r}")
    if not zip_goc.is_file():
        raise ValueError(f"thiếu tệp {rel} trong Javis Store")
    if sha(zip_goc) != str(tai.get("sha256") or "").lower():
        raise ValueError("sha256 của tệp zip không khớp index Javis Store")
    src = nguon / "packs" / p["id"]
    if src.is_dir():   # Symlink trong gói có thể trỏ ra ngoài (vd .git/config có token): từ chối cả gói.
        for x in [src, *src.rglob("*")]:
            if x.is_symlink() or goc_nguon not in x.resolve().parents:
                raise ValueError(f"gói chứa symlink hoặc tệp ngoài Javis Store: {x.relative_to(nguon)}")
    ten_zip = zip_goc.name
    DIST.mkdir(exist_ok=True)
    shutil.copyfile(zip_goc, DIST / ten_zip)
    dich = THU_MUC / "packs" / p["id"]
    if dich.exists():
        shutil.rmtree(dich)
    if src.is_dir():
        shutil.copytree(src, dich)
    muc = json.loads(json.dumps(p))
    muc["download"] = {"url": RAW + "dist/" + ten_zip, "sha256": tai["sha256"], "size": int(tai.get("size") or 0)}
    ic = str(p.get("icon") or "")
    muc["icon"] = ("goc-javis/" + ic) if ic.startswith(f"packs/{p['id']}/") and (THU_MUC / ic).is_file() else ""
    muc["upstream"] = {"repo": luat["nguon"]["repo"], "ref": luat["nguon"]["ref"], "commit": commit, "synced": hom_nay}
    muc["_nguon"] = {"id": p["id"], "version": p["version"], "sha256": tai["sha256"], "zip": ten_zip}
    return muc


def lay_nguon(tu: str | None) -> Path:
    if tu:
        return Path(tu)
    d = Path(tempfile.mkdtemp(prefix="javis-store-"))
    luat = json.loads(LUAT.read_text(encoding="utf-8"))
    subprocess.run(["git", "clone", "-q", "--depth", "1", "-b", luat["nguon"]["ref"],
                    f"https://github.com/{luat['nguon']['repo']}", str(d)], check=True)
    return d


def main() -> int:
    tu = sys.argv[sys.argv.index("--tu") + 1] if "--tu" in sys.argv else None
    luat = json.loads(LUAT.read_text(encoding="utf-8"))
    nguon = lay_nguon(tu)
    commit = subprocess.run(["git", "-C", str(nguon), "rev-parse", "HEAD"], capture_output=True,
                            text=True).stdout.strip()[:40]
    idx = json.loads((nguon / "index.json").read_text(encoding="utf-8"))
    hom_nay = date.today().isoformat()
    cu = {}
    if CHI_MUC.is_file():
        cu = {m["id"]: m for m in json.loads(CHI_MUC.read_text(encoding="utf-8")).get("packs", [])}

    nhom: dict = {"duyet": [], "can_nhac": [], "loai": [], "cho_duyet": [], "khong_dat": []}
    muc_moi = []
    tong = 0
    for p in idx.get("packs", []):
        if not isinstance(p, dict) or not p.get("id") or not la_ket_noi(p, luat):
            continue
        tong += 1
        man = doc_manifest(nguon / "packs" / p["id"] / "javis-pack.yaml")
        loai, ly_do = phan_loai(p, luat, man)
        ten = (p.get("name") or {}).get("vi") or p["id"]
        if loai == "duyet":
            try:
                if p["id"] in cu and cu[p["id"]]["_nguon"]["sha256"] == p["download"]["sha256"] \
                        and (DIST / cu[p["id"]]["_nguon"]["zip"]).is_file():
                    m = cu[p["id"]]          # không đổi: giữ nguyên mục, không chép lại
                    trang = "không đổi"
                else:
                    m = chep_goi(p, nguon, commit, luat, hom_nay)
                    trang = f"cập nhật {cu[p['id']]['version']} → {p['version']}" if p["id"] in cu else "chép mới"
                muc_moi.append(m)
                nhom["duyet"].append((p["id"], ten, p["version"], trang))
            except (ValueError, OSError) as e:
                nhom["khong_dat"].append((p["id"], ten, p["version"], f"không chép được: {e}"))
                if p["id"] in cu:          # giữ bản cũ đang chạy tốt
                    muc_moi.append(cu[p["id"]])
        else:
            nhom[loai].append((p["id"], ten, p.get("version", ""), ly_do))

    # Dọn gói không còn được duyệt và tệp zip của bản cũ.
    giu_zip = {m["_nguon"]["zip"] for m in muc_moi}
    giu_id = {m["id"] for m in muc_moi}
    for pid, m in cu.items():
        if m["_nguon"]["zip"] not in giu_zip and (DIST / m["_nguon"]["zip"]).is_file():
            (DIST / m["_nguon"]["zip"]).unlink()
        if pid not in giu_id and (THU_MUC / "packs" / pid).exists():
            shutil.rmtree(THU_MUC / "packs" / pid)
    THU_MUC.mkdir(exist_ok=True)
    CHI_MUC.write_text(json.dumps({"nguon": luat["nguon"]["repo"], "commit": commit,
                                   "packs": sorted(muc_moi, key=lambda m: m["id"])},
                                  ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    tieu_de = {"duyet": "Đã duyệt, có trong Civi Store", "cho_duyet": "Chờ duyệt (gói mới, Admin quyết)",
               "khong_dat": "Được duyệt nhưng không đạt kiểm tra", "can_nhac": "Cân nhắc, chưa đưa vào",
               "loai": "Loại"}
    dong = [f"# Quét Javis Store - {hom_nay}", "",
            f"Nguồn: `{luat['nguon']['repo']}@{commit[:7]}`. Gói kết nối tìm thấy: {tong}. "
            f"Trong Civi Store: {len(muc_moi)}. Luật: `nguon/loc-ket-noi.json`.", ""]
    for k in ("duyet", "cho_duyet", "khong_dat", "can_nhac", "loai"):
        if not nhom[k]:
            continue
        dong += [f"## {tieu_de[k]} ({len(nhom[k])})", "", "| Mã gói | Tên | Bản | Ghi chú |", "|---|---|---|---|"]
        dong += [f"| `{a}` | {b} | {c} | {d} |" for a, b, c, d in sorted(nhom[k])]
        dong.append("")
    BAO_CAO.parent.mkdir(exist_ok=True)
    BAO_CAO.write_text("\n".join(dong), encoding="utf-8")
    print(f"Kết nối: {tong}; duyệt {len(nhom['duyet'])}, chờ duyệt {len(nhom['cho_duyet'])}, "
          f"không đạt {len(nhom['khong_dat'])}, cân nhắc {len(nhom['can_nhac'])}, loại {len(nhom['loai'])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
