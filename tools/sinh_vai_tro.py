#!/usr/bin/env python3
"""Sinh gói `cbcc.vai-tro` (25 agent theo vị trí công tác) từ bộ vai trò mẫu của FINE AI.

    python3 tools/sinh_vai_tro.py                           # sinh từ nguon/vai-tro-fine.json
    python3 tools/sinh_vai_tro.py --tu <role-templates.json> # lấy lại nguồn từ FINE rồi sinh

Nguồn: `fine-ai/public/fine-app/data/role-templates.json` (41 vai trò). Chỉ lấy 25 vai trò khu vực công
(khối Đảng Đ-xx, Chính quyền CQ-xx, MTTQ và đoàn thể MT-xx); 16 vai trò tư nhân, tự do để lại FINE.

Giữ NGUYÊN VĂN PHẦN 0-5 của FINE (sửa ở FINE thì chạy lại script này). Chỉ thêm:
  - một câu đầu PHẦN 0: điền các ô [...] từ hồ sơ công vụ của người dùng;
  - PHẦN 6: quy tắc chung của CBCC OS (Phiếu tự kiểm tra, muc_do, không tự gửi, nguồn theo skill).
Gạch nối dài (U+2013, U+2014) đổi thành "-" vì đọc giọng nói vấp.
"""
from __future__ import annotations

import json
import re
import shutil
import sys
from datetime import date
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
NGUON = GOC / "nguon" / "vai-tro-fine.json"
GOI = GOC / "packs" / "cbcc.vai-tro"
KHOI = {"Đ": ("dang", "Khối Đảng"), "CQ": ("chinh-quyen", "Chính quyền"), "MT": ("mttq", "MTTQ, đoàn thể")}
SKILLS = ["dv-ho-so-cong-vu", "dv-tiep-nhan-van-ban-den"]   # chỉ gán skill đã có trong gói cbcc.co-ban
VAI_TRO_TOI_DA = 150

CAU_PHAN_0 = ("- CBCC OS: trước khi trả lời, đọc hồ sơ công vụ (`memory/facts/ho-so-cong-vu.md`, hoặc tool "
              "`cbcc_ho_so` op=xem) và dùng đơn vị, chức vụ, lĩnh vực trong đó cho các ô [...] bên dưới. "
              "Hồ sơ chưa có thì làm theo câu cuối của phần này.")

PHAN_6 = """### PHẦN 6. QUY TẮC CHUNG CỦA CBCC OS
- Mọi dự thảo kèm **Phiếu tự kiểm tra** 4 lớp: căn cứ (còn hiệu lực tại thời điểm dùng), thẩm quyền, thể thức (theo quy định văn thư hiện hành), nội dung và số liệu. Ghi rõ mục đạt, mục cần người xem lại, chỗ em chưa chắc.
- Làm dự thảo theo skill `dv-` phù hợp; skill nêu nguồn bắt buộc, nguồn tham khảo, nguồn cấm. Không có skill cho việc đó thì nói rõ và làm theo nguyên tắc chung này.
- Đọc `muc_do` của tài liệu trước khi dùng. Tài liệu mật thì dừng, không đọc, báo người dùng chuyển ra khỏi brain. Tài liệu nội bộ bị hệ thống từ chối thì không tìm cách khác để mở.
- Em không tự ban hành, ký, gửi văn bản, không tự nhắn Zalo hay thao tác trên phần mềm quản lý văn bản. Em chuẩn bị bản nháp, người dùng tự gửi.
- Không bịa số hiệu văn bản, điều khoản, ngày tháng, số liệu. Dữ liệu cá nhân của người dân dùng tối thiểu, không ghi vào bộ nhớ.
"""


def _sach(text: str) -> str:
    return text.replace("—", "-").replace("–", "-")


def slug_cua(ma: str) -> str:
    return "vt-" + ma.replace("Đ", "d").lower()


def khoi_cua(ma: str):
    return KHOI[ma.split("-")[0]]


def vai_tro_ngan(r: dict) -> str:
    m = re.search(r"Em là trợ lý AI của vị trí [^,]+, ([^.]+)\.", r["prompt_md"])
    viec = m.group(1).strip() if m else ""
    s = _sach(f"{r['title']}: {viec}" if viec else r["title"])
    if len(s) > VAI_TRO_TOI_DA:
        s = s[: VAI_TRO_TOI_DA - 3].rsplit(" ", 1)[0].rstrip(",;") + "..."
    return s


def _yaml_str(s: str) -> str:
    return json.dumps(s, ensure_ascii=False)


def than_agent(r: dict) -> str:
    body = _sach(r["prompt_md"]).strip()
    i = body.find("### PHẦN 0")
    j = body.find("\n", i) if i >= 0 else -1
    if j < 0:
        raise ValueError(f"{r['id']}: không thấy PHẦN 0")
    body = body[: j + 1] + CAU_PHAN_0 + "\n" + body[j + 1:]
    return body + "\n\n" + PHAN_6


def tep_agent(r: dict, ngay: str) -> str:
    ma = r["id"]
    _, ten_khoi = khoi_cua(ma)
    fm = "\n".join([
        "---",
        "type: agent",
        f"name: {_yaml_str(_sach(r['title']) + ' (' + ma + ')')}",
        f"slug: {slug_cua(ma)}",
        f"role: {_yaml_str(vai_tro_ngan(r))}",
        f"tags: [Công vụ, {ten_khoi}]",
        f"skills: [{', '.join(SKILLS)}]",
        'model: ""',
        'model_provider: ""',
        f"ma_vai_tro: {_yaml_str(ma)}",
        f"khoi_vai_tro: {_yaml_str(r['group'])}",
        'nguon_mau: "FINE AI role-templates"',
        f"updated: {ngay}",
        "---",
    ])
    return fm + "\n" + than_agent(r)


def lay_nguon(tu: Path | None) -> list:
    if tu is not None:
        d = json.loads(tu.read_text(encoding="utf-8"))
        cong = [r for r in d if r["id"].split("-")[0] in KHOI]
        NGUON.parent.mkdir(parents=True, exist_ok=True)
        NGUON.write_text(json.dumps(cong, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return json.loads(NGUON.read_text(encoding="utf-8"))


def main() -> int:
    tu = None
    if "--tu" in sys.argv:
        tu = Path(sys.argv[sys.argv.index("--tu") + 1])
    roles = lay_nguon(tu)
    if len(roles) != 25 or len({r["id"] for r in roles}) != 25:
        print(f"Nguồn phải có đúng 25 vai trò khu vực công, đang có {len(roles)}")
        return 1
    # Phiên bản: lấy từ manifest đang có (không ghi cứng), --version để tăng. build.py báo lỗi nếu nội dung
    # đổi mà version không đổi, nên quên tăng là biết ngay.
    cu = GOI / "javis-pack.yaml"
    m = re.search(r"^version:\s*([0-9]+\.[0-9]+\.[0-9]+)\s*$", cu.read_text(encoding="utf-8"), re.M) if cu.is_file() else None
    ban = sys.argv[sys.argv.index("--version") + 1] if "--version" in sys.argv else (m.group(1) if m else "0.1.0")
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", ban):
        print(f"--version phải dạng X.Y.Z, nhận {ban!r}")
        return 1
    ngay = date.today().isoformat()
    thu_muc = GOI / "agents"
    # Agent không đổi gì ngoài ngày: giữ tệp cũ, để zip không đổi vô cớ.
    cu_agent = {f.name: f.read_text(encoding="utf-8") for f in thu_muc.glob("*.md")} if thu_muc.is_dir() else {}
    if thu_muc.exists():
        shutil.rmtree(thu_muc)
    thu_muc.mkdir(parents=True)
    slugs = []
    bo_ngay = re.compile(r"^updated: .*$", re.M)
    for r in roles:
        s = slug_cua(r["id"])
        moi = tep_agent(r, ngay)
        c = cu_agent.get(f"{s}.md")
        if c is not None and bo_ngay.sub("", c) == bo_ngay.sub("", moi):
            moi = c
        (thu_muc / f"{s}.md").write_text(moi, encoding="utf-8")
        slugs.append(s)
    (GOI / "javis-pack.yaml").write_text("\n".join([
        "format: javis-pack",
        "spec: 1",
        "id: cbcc.vai-tro",
        f"version: {ban}",
        "name:",
        '  vi: "Trợ lý theo vị trí công tác"',
        '  en: "Assistants by public-service position"',
        "description:",
        '  vi: "25 trợ lý theo vị trí trong khối Đảng, Chính quyền, MTTQ và đoàn thể cấp xã. Cài kèm gói CBCC OS cơ bản."',
        '  en: "25 assistants for commune-level Party, government, Fatherland Front positions. Install with CBCC OS basics."',
        "author:",
        '  name: "Admin CBCC OS"',
        "license: MIT",
        'homepage: "https://github.com/pegasus3009/cbcc-store"',
        "compat:",
        '  app: ">=0.646.0"',
        "provides:",
        "  agents: [" + ", ".join(slugs) + "]",
        "",
    ]), encoding="utf-8")
    print(f"Đã sinh {len(slugs)} agent vào {thu_muc.relative_to(GOC)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
