#!/usr/bin/env python3
"""Kiểm tra và đóng gói Kho CBCC OS.

    python3 tools/build.py            # kiểm tra mọi gói, đóng zip vào dist/, viết lại index.json
    python3 tools/build.py --check    # chỉ kiểm tra, không ghi gì

Mỗi thư mục `packs/<id>/` là một gói đúng định dạng gói của Javis OS (`javis-pack.yaml`, spec 1).
Zip đóng tất định (thứ tự cố định, ngày giờ cố định) để cùng nội dung thì cùng sha256.
Kiểm tra theo Hiến chương skill (HIEN-CHUONG.md): mục nào sai thì dừng, không phát hành.
"""
from __future__ import annotations

import hashlib
import io
import json
import re
import sys
import zipfile
from datetime import date
from pathlib import Path

import yaml

GOC = Path(__file__).resolve().parent.parent
RAW = "https://raw.githubusercontent.com/pegasus3009/cbcc-store/main/"
ID_RE = re.compile(r"^[a-z0-9][a-z0-9._-]{0,63}$")
SLUG_RE = re.compile(r"^[a-z0-9][a-z0-9-]{0,63}$")
MO_TA_TOI_DA = 150          # router skill của Javis cắt mô tả ở đúng 150 ký tự
NGAY_ZIP = (2026, 1, 1, 0, 0, 0)
LOAI_THU_MUC = {"skills": "skill", "agents": "agent", "workflows": "workflow"}
# Kết nối (MCP) trong gói của Civi Store: chỉ chạy bằng npx hoặc uvx, gói lấy từ kho chính thức hoặc từ chính repo này
# GHIM THEO COMMIT (máy chủ trong mcp/). Không nhánh, không thẻ: bản đã duyệt mới là bản chạy trên máy người dùng.
CONNECTOR_ID = re.compile(r"^[a-z0-9][a-z0-9-]{0,39}$")
TU_REPO_NAY = re.compile(r"^[a-z0-9-]+\[[a-z0-9,-]+\] @ git\+https://github\.com/pegasus3009/cbcc-store@[0-9a-f]{40}"
                         r"#subdirectory=mcp/[a-z0-9-]+$")


def frontmatter(text: str) -> dict:
    if not text.startswith("---"):
        return {}
    phan = text.split("---", 2)
    if len(phan) < 3:
        return {}
    d = yaml.safe_load(phan[1]) or {}
    return d if isinstance(d, dict) else {}


def kiem_skill(thu_muc: Path, loi: list) -> None:
    p = thu_muc / "SKILL.md"
    ten = f"{thu_muc.parent.parent.name}/skills/{thu_muc.name}"
    if not p.is_file():
        loi.append(f"{ten}: thiếu SKILL.md")
        return
    text = p.read_text(encoding="utf-8")
    fm = frontmatter(text)
    if not SLUG_RE.match(thu_muc.name) or not thu_muc.name.startswith("dv-"):
        loi.append(f"{ten}: slug phải là chữ thường không dấu, bắt đầu bằng 'dv-'")
    if fm.get("slug") and fm["slug"] != thu_muc.name:
        loi.append(f"{ten}: slug trong frontmatter ('{fm['slug']}') khác tên thư mục")
    if not str(fm.get("name") or "").strip():
        loi.append(f"{ten}: thiếu name")
    mo_ta = str(fm.get("description") or "").strip()
    if not mo_ta:
        loi.append(f"{ten}: thiếu description")
    elif len(mo_ta) > MO_TA_TOI_DA:
        loi.append(f"{ten}: description {len(mo_ta)} ký tự, tối đa {MO_TA_TOI_DA}")
    if not str(fm.get("group") or "").strip():
        loi.append(f"{ten}: thiếu group")
    for muc in ("## Khi nào dùng", "## Nguồn"):
        if muc not in text:
            loi.append(f"{ten}: thiếu mục '{muc}'")
    if "## Nguồn" in text:
        nguon = text.split("## Nguồn", 1)[1].split("\n## ", 1)[0]
        for nhan in ("Bắt buộc", "Tham khảo", "Cấm"):
            if nhan not in nguon:
                loi.append(f"{ten}: mục Nguồn thiếu dòng '{nhan}'")


def kiem_agent(p: Path, loi: list) -> None:
    ten = f"{p.parent.parent.name}/agents/{p.name}"
    text = p.read_text(encoding="utf-8")
    fm = frontmatter(text)
    if fm.get("type") != "agent":
        loi.append(f"{ten}: frontmatter phải có type: agent")
    if fm.get("slug") != p.stem or not SLUG_RE.match(p.stem):
        loi.append(f"{ten}: slug phải trùng tên tệp, chữ thường không dấu")
    if not str(fm.get("name") or "").strip():
        loi.append(f"{ten}: thiếu name")
    vai = str(fm.get("role") or "").strip()
    if not vai:
        loi.append(f"{ten}: thiếu role")
    elif len(vai) > MO_TA_TOI_DA:
        loi.append(f"{ten}: role {len(vai)} ký tự, tối đa {MO_TA_TOI_DA}")
    if not isinstance(fm.get("tags"), list) or not fm["tags"]:
        loi.append(f"{ten}: tags phải là danh sách không rỗng")
    if not isinstance(fm.get("skills"), list):
        loi.append(f"{ten}: skills phải là danh sách")
    if p.stem.startswith("vt-"):
        for i in range(7):
            if f"### PHẦN {i}." not in text:
                loi.append(f"{ten}: thiếu PHẦN {i}")
        for cum in ("Phiếu tự kiểm tra", "muc_do", "không tự ban hành"):
            if cum not in text:
                loi.append(f"{ten}: PHẦN 6 thiếu '{cum}'")
    if "\u2014" in text:
        loi.append(f"{ten}: có gạch dài (em dash)")


def kiem_connector(goi: Path, rel: str, loi: list) -> dict | None:
    ten = f"{goi.name}/{rel}"
    p = (goi / rel).resolve()
    if goi.resolve() not in p.parents or not p.is_file() or p.suffix != ".json":
        loi.append(f"{ten}: không thấy tệp kết nối .json trong gói")
        return None
    try:
        c = json.loads(p.read_text(encoding="utf-8"))
    except ValueError as e:
        loi.append(f"{ten}: JSON hỏng ({e})")
        return None
    if not CONNECTOR_ID.match(str(c.get("id") or "")):
        loi.append(f"{ten}: id kết nối viết thường, chữ số, gạch ngang")
    for k in ("name", "description", "risk"):
        if not c.get(k):
            loi.append(f"{ten}: thiếu {k}")
    if len(str(c.get("description") or "")) > 300:
        loi.append(f"{ten}: description dài quá 300 ký tự")
    if c.get("transport") == "stdio":
        sys.path.insert(0, str(GOC / "tools"))
        import san_repo
        args = list(c.get("args") or [])
        # Nguồn từ chính repo này thay bằng một tên gói giả để dùng chung luật kiểm với thư viện repo.
        thay = ["cbcc-cong-cu-pinned" if (i > 0 and args[i - 1] == "--from" and TU_REPO_NAY.match(a)) else a
                for i, a in enumerate(args)]
        if any("__COMMIT__" in a for a in args):
            loi.append(f"{ten}: còn chỗ giữ __COMMIT__, chưa ghim commit")
        elif not san_repo.launch_ok(c.get("command"), thay):
            loi.append(f"{ten}: lệnh chạy không hợp lệ (npx/uvx, chỉ tuỳ chọn biết trước, nguồn repo này phải ghim commit)")
        if not san_repo.env_ok(c.get("env"), str(c.get("id") or "x").removeprefix("cbcc-")):
            loi.append(f"{ten}: env chỉ gồm cài đặt riêng của gói")
    elif c.get("transport") not in ("http", "sse"):
        loi.append(f"{ten}: transport phải là stdio, http hoặc sse")
    if not isinstance(c.get("tool_meta"), dict):
        loi.append(f"{ten}: thiếu tool_meta (công cụ đọc, ghi) để CBCC OS chặn đúng mức quyền")
    return c


def kiem_goi(goi: Path, loi: list) -> dict | None:
    mf = goi / "javis-pack.yaml"
    if not mf.is_file():
        loi.append(f"{goi.name}: thiếu javis-pack.yaml")
        return None
    m = yaml.safe_load(mf.read_text(encoding="utf-8")) or {}
    if m.get("format") != "javis-pack" or m.get("spec") != 1:
        loi.append(f"{goi.name}: manifest phải có format: javis-pack, spec: 1")
    if m.get("id") != goi.name or not ID_RE.match(goi.name):
        loi.append(f"{goi.name}: id trong manifest phải trùng tên thư mục và hợp lệ")
    if not re.match(r"^\d+\.\d+\.\d+$", str(m.get("version") or "")):
        loi.append(f"{goi.name}: version phải dạng X.Y.Z")
    cung_cap = m.get("provides") or {}
    for thu_muc in LOAI_THU_MUC:
        khai = set(cung_cap.get(thu_muc) or [])
        goc = goi / thu_muc
        thuc = set()
        if goc.is_dir():
            thuc = {p.name if thu_muc == "skills" else p.stem for p in goc.iterdir()
                    if (p.is_dir() if thu_muc == "skills" else p.suffix == ".md")}
        if khai != thuc:
            loi.append(f"{goi.name}: provides.{thu_muc} {sorted(khai)} khác thực tế {sorted(thuc)}")
    khai_kn = list(cung_cap.get("connectors") or [])
    thuc_kn = sorted(f"connectors/{p.name}" for p in (goi / "connectors").glob("*.json")) \
        if (goi / "connectors").is_dir() else []
    if sorted(khai_kn) != thuc_kn:
        loi.append(f"{goi.name}: provides.connectors {sorted(khai_kn)} khác thực tế {thuc_kn}")
    m["_connectors"] = [c for c in (kiem_connector(goi, rel, loi) for rel in khai_kn) if c]
    for s in sorted((goi / "skills").iterdir()) if (goi / "skills").is_dir() else []:
        if s.is_dir():
            kiem_skill(s, loi)
    for s in sorted((goi / "agents").glob("*.md")) if (goi / "agents").is_dir() else []:
        kiem_agent(s, loi)
    return m


def dong_zip(goi: Path) -> bytes:
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted(goi.rglob("*")):
            if p.is_file() and not p.name.startswith("."):
                info = zipfile.ZipInfo(f"{goi.name}/{p.relative_to(goi).as_posix()}", NGAY_ZIP)
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = 0o644 << 16
                z.writestr(info, p.read_bytes())
    return buf.getvalue()


def noi_dung_zip(du_lieu: bytes) -> dict:
    with zipfile.ZipFile(io.BytesIO(du_lieu)) as z:
        return {n: z.read(n) for n in z.namelist()}


def muc_chi_muc(m: dict, ten_zip: str, du_lieu: bytes) -> dict:
    loai = [LOAI_THU_MUC[k] for k in LOAI_THU_MUC if (m.get("provides") or {}).get(k)]
    kn = m.get("_connectors") or []
    if kn:
        loai.append("connector")
    ra = {
        "id": m["id"],
        "kind": loai[0] if len(loai) == 1 else "bundle",
        "name": m.get("name"),
        "description": m.get("description"),
        "version": str(m["version"]),
        "author": m.get("author") or {"name": "Admin CBCC OS"},
        "category": "cong-vu",
        "category_label": {"vi": "Công vụ", "en": "Public service"},
        # Gói chạy lệnh trên máy (kết nối stdio) là gói mã: CBCC OS hỏi xác nhận trước khi cài.
        "tier": "code" if any(c.get("transport") == "stdio" for c in kn) else "data",
        "verified": True,
        "updated": date.today().isoformat(),
        "homepage": m.get("homepage") or "https://github.com/pegasus3009/cbcc-store",
        "download": {"url": RAW + "dist/" + ten_zip, "sha256": hashlib.sha256(du_lieu).hexdigest(),
                     "size": len(du_lieu)},
    }
    if kn:
        ra["provides"] = {"connectors": [c["id"] for c in kn]}
    return ra


def goi_chep_ve(id_cua_minh: set) -> tuple[list, list]:
    """Mục index của gói kết nối chép từ Javis Store (tools/quet_javis_store.py). Kiểm lại zip có thật, sha256 khớp,
    không trùng mã với gói của Civi Store, logo nằm trong repo. Trường `_nguon` chỉ để theo dõi, không vào index."""
    p = GOC / "goc-javis" / "index-ket-noi.json"
    if not p.is_file():
        return [], []
    loi, ra = [], []
    for m in json.loads(p.read_text(encoding="utf-8")).get("packs", []):
        pid = m.get("id", "")
        z = GOC / "dist" / (m.get("_nguon") or {}).get("zip", "")
        if pid in id_cua_minh:
            loi.append(f"{pid}: trùng mã với gói của Civi Store")
        elif not z.is_file():
            loi.append(f"{pid}: thiếu tệp {z.name} trong dist/")
        elif hashlib.sha256(z.read_bytes()).hexdigest() != m["download"]["sha256"]:
            loi.append(f"{pid}: sha256 tệp {z.name} không khớp")
        elif m.get("icon") and not (GOC / m["icon"]).is_file():
            loi.append(f"{pid}: thiếu logo {m['icon']}")
        else:
            ra.append({k: v for k, v in m.items() if k != "_nguon"})
    return ra, loi


def main() -> int:
    chi_kiem = "--check" in sys.argv
    loi: list = []
    goi_hop_le = []
    for goi in sorted((GOC / "packs").iterdir()):
        if goi.is_dir():
            m = kiem_goi(goi, loi)
            if m:
                goi_hop_le.append((goi, m))
    if loi:
        print("KHÔNG ĐẠT:")
        for d in loi:
            print("  -", d)
        return 1
    print(f"Đạt: {len(goi_hop_le)} gói")
    if chi_kiem:
        return 0
    (GOC / "dist").mkdir(exist_ok=True)
    muc = []
    for goi, m in goi_hop_le:
        ten_zip = f"{m['id']}-{m['version']}.zip"
        du_lieu = dong_zip(goi)
        cu = GOC / "dist" / ten_zip
        if cu.is_file():
            # Bản đã phát hành thì giữ nguyên bytes: zlib khác máy cho bytes khác, sha256 đổi khi
            # version không đổi thì máy người dùng thấy gói "bị sửa". Nội dung đổi thì phải tăng version.
            if noi_dung_zip(cu.read_bytes()) != noi_dung_zip(du_lieu):
                print(f"KHÔNG ĐẠT: {m['id']} đổi nội dung mà vẫn version {m['version']}: tăng version trong javis-pack.yaml")
                return 1
            du_lieu = cu.read_bytes()
        else:
            cu.write_bytes(du_lieu)
        muc.append(muc_chi_muc(m, ten_zip, du_lieu))
        print(f"  {ten_zip}  {len(du_lieu)} byte")
    ket_noi, loi_kn = goi_chep_ve({m["id"] for _, m in goi_hop_le})
    if loi_kn:
        print("KHÔNG ĐẠT (gói chép từ Javis Store):")
        for d in loi_kn:
            print("  -", d)
        return 1
    muc += ket_noi
    if ket_noi:
        print(f"  + {len(ket_noi)} gói kết nối chép từ Javis Store (goc-javis/index-ket-noi.json)")
    ngay = date.today().isoformat()
    try:   # Không đổi gói thì giữ ngày cũ: job quét hằng ngày không tạo commit rỗng.
        cu = json.loads((GOC / "index.json").read_text(encoding="utf-8"))
        cu_theo_id = {x.get("id"): x for x in cu.get("packs") or [] if isinstance(x, dict)}
        for x in muc:   # Ngày của từng gói chỉ đổi khi zip của gói đổi.
            y = cu_theo_id.get(x["id"])
            if y and y.get("updated") and (y.get("download") or {}).get("sha256") == x["download"]["sha256"]:
                x["updated"] = y["updated"]
        if cu.get("packs") == muc and cu.get("updated"):
            ngay = cu["updated"]
    except (OSError, ValueError):
        pass
    chi_muc = {
        "format": "javis-pack-index",
        "format_version": 1,
        "updated": ngay,
        "store": {"name": "Civi Store", "url": "https://github.com/pegasus3009/cbcc-store"},
        "packs": muc,
    }
    (GOC / "index.json").write_text(json.dumps(chi_muc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("Đã viết index.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
