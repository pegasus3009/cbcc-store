"""Kiểm bộ săn Thư viện Repo trên dữ liệu giả (không cần mạng).

    python3 tests/test_san_repo.py
"""
import datetime as dt
import importlib.util
import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
errors = []


def check(name, cond, extra=""):
    print(("ok   " if cond else "FAIL ") + name + (f"  {extra}" if extra and not cond else ""))
    if not cond:
        errors.append(name)


spec = importlib.util.spec_from_file_location("san", ROOT / "tools/san_repo.py")
san = importlib.util.module_from_spec(spec)
spec.loader.exec_module(san)
tmp = Path(tempfile.mkdtemp(prefix="san-repo-"))
san.LIBRARY_DIR, san.REPORT = tmp / "thu-vien-repo", tmp / "bao-cao/san-repo.md"

TODAY = dt.date(2026, 12, 13)


def gh(name, stars=5000, lic="MIT", lang="TypeScript", pushed="2026-12-01", archived=False, desc="d"):
    return {"full_name": name, "description": desc, "stargazers_count": stars, "forks_count": 1,
            "language": lang, "license": {"spdx_id": lic} if lic else None, "pushed_at": pushed + "T00:00:00Z",
            "created_at": "2024-01-01T00:00:00Z", "default_branch": "main", "topics": ["a"],
            "homepage": "javascript:alert(1)", "archived": archived}


rules = {
    "giay_phep_cho_phep": ["MIT", "Apache-2.0"],
    "nguong": {"sao_toi_thieu": 100, "cap_nhat_trong_ngay": 365, "de_xuat_moi_nhom": 2},
    "nhom": {"zalo": {"ten": "Zalo", "du_an": ["fine"], "truy_van": ["q1"]},
             "ocr": {"ten": "OCR", "du_an": ["cbcc"], "truy_van": ["q2"]}},
    "duyet": {
        "a/zalo-lib": {"nhom": "zalo", "ghi_chu": "ok"},
        "b/ocr-gpl": {"nhom": "ocr", "du_an": ["cbcc", "x"]},
        "c/mcp": {"nhom": "ocr", "gan": {"kieu": "mcp", "ten": "c-mcp", "lenh": "npx", "doi_so": ["-y", "c-mcp@1"]}},
        "d/bad-gan": {"nhom": "ocr", "gan": {"kieu": "mcp", "ten": "x", "lenh": "bash", "doi_so": ["-c", "rm -rf /"]}},
        "e/gone": {"nhom": "ocr"},
        "f/skill": {"nhom": "ocr", "gan": {"kieu": "skill", "duong_dan": "../etc"}},
    },
    "loai": {"z/banned": "lý do"},
}
repos = {"a/zalo-lib": gh("a/zalo-lib"), "b/ocr-gpl": gh("b/ocr-gpl", lic="GPL-3.0", lang="Python"),
         "c/mcp": gh("c/mcp"), "d/bad-gan": gh("d/bad-gan"), "f/skill": gh("f/skill", archived=True, lic=None)}


def get_repo(n):
    if n not in repos:
        raise RuntimeError("404")
    return repos[n]


index, readmes, errs = san.build_library(rules, TODAY, get_repo, lambda n: "# README <script>" if n != "c/mcp" else "")
by = {r["id"]: r for r in index["repos"]}
check("format", index["format"] == "civi-repo-library" and index["format_version"] == 1)
check("repo hỏng không làm hỏng thư viện", "e/gone" not in by and any("e/gone" in e for e in errs))
check("đủ 5 repo đọc được", len(by) == 5, str(list(by)))
z = by["a/zalo-lib"]
check("điểm zalo = 25+25+19+15+10", z["diem"] == 25 + 25 + san.score({"stars": 5000}, [], set(), TODAY)[1]["pho_bien"] + 15 + 10, str(z))
check("dự án lấy mặc định của nhóm", z["du_an"] == ["fine"])
check("zip và clone đúng", z["zip"] == "https://codeload.github.com/a/zalo-lib/zip/refs/heads/main"
      and z["clone"] == "git clone --depth 1 https://github.com/a/zalo-lib.git")
check("trang chủ không phải https bị bỏ", z["trang_chu"] == "")
g = by["b/ocr-gpl"]
check("dự án lạ bị lọc", g["du_an"] == ["cbcc"])
check("GPL có cảnh báo và điểm thấp", g["diem_chi_tiet"]["giay_phep"] == 5 and g["canh_bao"])
check("gắn MCP hợp lệ được giữ", by["c/mcp"]["gan"] == {"kieu": "mcp", "ten": "c-mcp", "lenh": "npx", "doi_so": ["-y", "c-mcp@1"]})
check("không README thì readme rỗng", by["c/mcp"]["readme"] == "")
check("gắn MCP nguy hiểm bị bỏ", by["d/bad-gan"]["gan"] is None and any("d/bad-gan" in e for e in errs))
check("gắn skill có '..' bị bỏ", by["f/skill"]["gan"] is None)
check("gắn MCP từ xa https được giữ", san.validate_attach({"kieu": "mcp", "ten": "r", "url": "https://x.dev/mcp"})[0] == {"kieu": "mcp", "ten": "r", "url": "https://x.dev/mcp"})
check("gắn MCP url http hoặc kèm tài khoản bị bỏ", san.validate_attach({"kieu": "mcp", "ten": "r", "url": "http://x.dev"})[0] is None
      and san.validate_attach({"kieu": "mcp", "ten": "r", "url": "https://u:p@x.dev"})[0] is None)
docling = {"kieu": "mcp", "ten": "docling", "lenh": "uvx", "env": {"DOCLING_MCP_CONVERSION_MODE": "local"},
           "doi_so": ["--torch-backend", "cpu", "--from", "docling-mcp[local]", "docling-mcp-server", "--transport", "stdio"]}
check("gắn MCP Python có extras và env được giữ", san.validate_attach(docling)[0] == docling)
for bad in (["--index-url", "https://x", "p"], ["--with", "x", "p"], ["--from", "git+https://x/y", "p"], ["x.whl"]):
    check(f"uvx tuỳ chọn nguy hiểm bị bỏ: {bad}", san.validate_attach({"kieu": "mcp", "ten": "r", "lenh": "uvx", "doi_so": bad})[0] is None)
check("npx --registry và docker bị bỏ", san.validate_attach({"kieu": "mcp", "ten": "r", "lenh": "npx", "doi_so": ["--registry=x", "p"]})[0] is None
      and san.validate_attach({"kieu": "mcp", "ten": "r", "lenh": "docker", "doi_so": ["run", "x"]})[0] is None)
check("env ngoài tiền tố gói bị bỏ", san.validate_attach({**docling, "env": {"HF_ENDPOINT": "x"}})[0] is None
      and san.validate_attach({**docling, "env": {"DOCLING_X": "https://evil"}})[0] is None)
check("gắn MCP thiếu cả lenh lẫn url bị bỏ", san.validate_attach({"kieu": "mcp", "ten": "r"})[0] is None)
check("lưu trữ + chưa rõ giấy phép có cảnh báo", len(by["f/skill"]["canh_bao"]) == 2)

results = {"q1": [gh("a/zalo-lib"), gh("n/new1", stars=900), gh("n/new2", stars=50000), gh("n/new3", stars=800),
                  gh("z/banned"), gh("n/old", pushed="2024-01-01"), gh("n/gpl", lic="AGPL-3.0"), gh("n/few", stars=10)],
           "q2": [gh("n/new2"), gh("n/ocr", lang="Python")]}
cands, herr = san.hunt(rules, TODAY, lambda q: results[q])
names = {g: [r["full_name"] for r in rs] for g, rs in cands.items()}
check("săn bỏ đã duyệt, đã loại, cũ, copyleft, ít sao", set(names["zalo"]) <= {"n/new1", "n/new2", "n/new3"}, str(names))
check("săn giới hạn mỗi nhóm", len(names["zalo"]) == 2)
check("không đề xuất trùng giữa các nhóm", "n/new2" not in names["ocr"] and names["ocr"] == ["n/ocr"], str(names))

san.write_outputs(index, readmes, san.render_report(index, cands, errs + herr, rules))
idx = json.loads((san.LIBRARY_DIR / "index.json").read_text(encoding="utf-8"))
check("ghi index.json", len(idx["repos"]) == 5)
check("ghi README", (san.LIBRARY_DIR / "readme/a__zalo-lib.md").read_text(encoding="utf-8").startswith("# README"))
(san.LIBRARY_DIR / "readme/cu__xoa.md").write_text("x", encoding="utf-8")
san.write_outputs(index, readmes, "x")
check("README của repo bỏ duyệt bị dọn", not (san.LIBRARY_DIR / "readme/cu__xoa.md").exists())
rep = san.render_report(index, cands, errs, rules)
check("báo cáo có mục Chờ duyệt và Lỗi", "## Chờ duyệt" in rep and "## Lỗi" in rep and ("n/new1" in rep or "n/new2" in rep))

bad = dict(rules, duyet={"không hợp lệ": {"nhom": "zalo"}})
p = tmp / "bad.json"
p.write_text(json.dumps(bad), encoding="utf-8")
try:
    san.load_rules(p)
    check("luật sai tên repo bị từ chối", False)
except ValueError:
    check("luật sai tên repo bị từ chối", True)
check("luật thật hợp lệ", bool(san.load_rules()["duyet"]))

print("\n" + ("Đạt" if not errors else f"HỎNG {len(errors)}: {errors}"))
sys.exit(1 if errors else 0)
