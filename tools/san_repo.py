"""Thư viện Repo: săn repo GitHub, chấm điểm, và dựng thư viện đã duyệt.

    python3 tools/san_repo.py              # dựng thư viện + săn đề xuất mới
    python3 tools/san_repo.py --khong-san  # chỉ làm mới các repo đã duyệt

Đầu vào duy nhất là `nguon/san-repo.json` (Admin sửa). Đầu ra:
- `thu-vien-repo/index.json`: thư viện công khai, CBCC OS và FINE AI cùng đọc
  (format `civi-repo-library`, format_version 1).
- `thu-vien-repo/readme/<owner>__<repo>.md`: README của từng repo đã duyệt (cắt 40 KB).
- `bao-cao/san-repo.md`: repo đã duyệt, đề xuất "Chờ duyệt" theo nhóm, và lỗi.

Repo săn được KHÔNG tự vào thư viện: chỉ repo Admin ghi vào `duyet` mới vào. Mọi chữ lấy từ
GitHub (mô tả, README, topic) là dữ liệu không tin được: bên đọc phải hiện dạng chữ, không
chạy hay chèn như HTML.

Gọi GitHub bằng `GITHUB_TOKEN` nếu có (5.000 lượt/giờ), không thì gọi ẩn danh (60 lượt/giờ,
tìm kiếm 10 lượt/phút): đủ cho vài chục repo.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import math
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RULES = ROOT / "nguon" / "san-repo.json"
LIBRARY_DIR = ROOT / "thu-vien-repo"
REPORT = ROOT / "bao-cao" / "san-repo.md"

FORMAT = "civi-repo-library"
FORMAT_VERSION = 1
API = "https://api.github.com"
README_MAX = 40 * 1024
REPO_RE = re.compile(r"^[A-Za-z0-9_-][A-Za-z0-9_.-]{0,99}/[A-Za-z0-9_-][A-Za-z0-9_.-]{0,99}$")
COPYLEFT = {"AGPL-3.0", "GPL-3.0", "GPL-2.0", "LGPL-2.1", "LGPL-3.0"}
TS_LANGS = {"TypeScript", "JavaScript"}
VN_GROUPS = {"vn", "zalo"}
ATTACH_KINDS = {"mcp", "skill"}
# Cùng luật với CBCC OS (server/repo_library.py: clean_launch, clean_env). Ở đây kiểm sớm để Admin biết ngay công
# thức nào sẽ bị máy người dùng từ chối. Trước tên gói chỉ được vài tuỳ chọn biết trước: tuỳ chọn như --index-url,
# --with, --registry hay đường git, URL, tên dạng tệp sẽ kéo về mã khác với gói ghi trên thẻ.
SAFE_ARG = re.compile(r"^[A-Za-z0-9@/._:=+,\[\]-]{1,200}$")
_NOT_FILE = r"(?!.*\.(whl|tgz|tar|tar\.gz|tar\.bz2|zip|egg)$)"
PY_PKG = re.compile(r"^" + _NOT_FILE + r"[A-Za-z0-9][A-Za-z0-9._-]{0,99}(\[[a-z0-9_-]{1,30}(,[a-z0-9_-]{1,30}){0,5}\])?"
                    r"((==|@)[A-Za-z0-9._+-]{1,40})?$")
NPM_PKG = re.compile(r"^" + _NOT_FILE + r"(@[a-z0-9][a-z0-9._-]{0,99}/)?[a-z0-9][a-z0-9._-]{0,99}(@[A-Za-z0-9._+-]{1,40})?$")
EXE_NAME = re.compile(r"^" + _NOT_FILE + r"[A-Za-z0-9][A-Za-z0-9._-]{0,99}$")
UVX_OPTIONS = {"--torch-backend": re.compile(r"^(cpu|auto|cu[0-9]{2,3}|rocm[0-9.]{1,5})$"),
               "--python": re.compile(r"^3\.[0-9]{1,2}$"), "--from": PY_PKG}
ENV_VALUE = re.compile(r"^[A-Za-z0-9._-]{0,64}$")
ENV_BLOCKED = ("PATH", "HOME", "SHELL", "ENV", "BASH_ENV", "HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY", "NO_PROXY",
               "REQUESTS_CA_BUNDLE")
ENV_BLOCKED_PREFIX = ("LD_", "DYLD_", "PYTHON", "NODE_", "NPM_", "UV_", "PIP_", "SSL_", "CURL_", "GIT_", "JAVIS_",
                      "DOCKER_", "HF_", "OPENSSL_", "XDG_", "JAVA_", "TORCH_", "GCONV", "MALLOC_", "GLIBC_")
ENV_BLOCKED_PART = ("PRELOAD", "OPTIONS", "_PROXY")


def launch_ok(cmd, args) -> bool:
    if not isinstance(args, list) or not 1 <= len(args) <= 20 or not all(isinstance(x, str) for x in args):
        return False
    i = 0
    if cmd == "npx":
        while i < len(args) and args[i] in ("-y", "--yes"):
            i += 1
        if i >= len(args) or not NPM_PKG.match(args[i]):
            return False
    elif cmd == "uvx":
        has_from = False
        while i < len(args) and args[i].startswith("-"):
            check = UVX_OPTIONS.get(args[i])
            if not check or i + 1 >= len(args) or not check.match(args[i + 1]):
                return False
            has_from = has_from or args[i] == "--from"
            i += 2
        if i >= len(args) or not (EXE_NAME if has_from else PY_PKG).match(args[i]):
            return False
    else:
        return False
    return all(SAFE_ARG.match(x) for x in args[i + 1:])


def env_ok(env, name: str) -> bool:
    if env is None:
        return True
    if not isinstance(env, dict) or len(env) > 10:
        return False
    prefix = re.sub(r"[^A-Z0-9]", "_", name.upper()) + "_"
    for k, v in env.items():
        if not (isinstance(k, str) and re.match(r"^[A-Z0-9_]{1,64}$", k) and k.startswith(prefix)
                and isinstance(v, str) and ENV_VALUE.match(v)):
            return False
        if k in ENV_BLOCKED or k.startswith(ENV_BLOCKED_PREFIX) or any(x in k for x in ENV_BLOCKED_PART):
            return False
    return True


# ---------------------------------------------------------------- GitHub

def _request(url: str, accept: str = "application/vnd.github+json") -> bytes:
    headers = {"Accept": accept, "User-Agent": "civi-store-repo-hunter", "X-GitHub-Api-Version": "2022-11-28"}
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    if token:
        headers["Authorization"] = f"Bearer {token}"
    for attempt in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code in (403, 429) and attempt < 2:
                wait = int(e.headers.get("Retry-After") or 0) or 20
                time.sleep(min(wait, 65))
                continue
            raise
    raise RuntimeError("unreachable")


def fetch_json(path: str, params: dict | None = None):
    q = ("?" + urllib.parse.urlencode(params)) if params else ""
    return json.loads(_request(API + path + q).decode("utf-8"))


def fetch_readme(full_name: str) -> str:
    try:
        raw = _request(f"{API}/repos/{full_name}/readme", accept="application/vnd.github.raw")
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return ""
        raise
    return raw[:README_MAX].decode("utf-8", "replace")


# ---------------------------------------------------------------- scoring

def days_since(date_str: str, today: dt.date) -> int:
    try:
        return (today - dt.date.fromisoformat(date_str[:10])).days
    except ValueError:
        return 10 ** 6


def score(repo: dict, groups: list[str], allowed: set[str], today: dt.date) -> tuple[int, dict]:
    """Điểm phù hợp 0-100 và từng phần. Cùng công thức với trang săn repo:
    giấy phép 25, độ mới 25, độ phổ biến 25, hợp bộ máy 15, tiếng Việt/Zalo 10."""
    lic = repo.get("license") or ""
    lic_pts = 25 if lic in allowed else 15 if lic.startswith("LGPL") else 5 if lic in COPYLEFT else 0
    age = days_since(repo.get("pushed_at") or "", today)
    fresh = 25 if age <= 30 else 18 if age <= 90 else 8 if age <= 365 else 0
    stars = int(repo.get("stars") or 0)
    pop = max(0, min(25, round((math.log10(stars + 1) - 1) * 6.25)))
    lang = repo.get("language") or ""
    stack = 15 if lang in TS_LANGS else 10 if lang == "Python" else 5 if lang else 3
    vn = 10 if VN_GROUPS & set(groups) else 0
    parts = {"giay_phep": lic_pts, "do_moi": fresh, "pho_bien": pop, "hop_bo_may": stack, "tieng_viet": vn}
    return min(100, sum(parts.values())), parts


def slim(item: dict) -> dict:
    """Chỉ giữ trường cần, ép kiểu và cắt độ dài: đây là dữ liệu từ bên ngoài."""
    lic = (item.get("license") or {}).get("spdx_id") or ""
    return {
        "full_name": str(item.get("full_name") or "")[:201],
        "description": str(item.get("description") or "")[:300],
        "stars": int(item.get("stargazers_count") or 0),
        "forks": int(item.get("forks_count") or 0),
        "language": str(item.get("language") or "")[:40],
        "license": "" if lic == "NOASSERTION" else str(lic)[:40],
        "pushed_at": str(item.get("pushed_at") or "")[:10],
        "created_at": str(item.get("created_at") or "")[:10],
        "default_branch": str(item.get("default_branch") or "main")[:100],
        "topics": [str(t)[:40] for t in (item.get("topics") or [])[:10]],
        "homepage": str(item.get("homepage") or "")[:300] if str(item.get("homepage") or "").startswith("https://") else "",
        "archived": bool(item.get("archived")),
    }


# ---------------------------------------------------------------- rules

def validate_attach(attach) -> tuple[dict | None, str]:
    """`gan` do Admin khai: chỉ chấp nhận đúng dạng, đối số an toàn. Sai thì bỏ, kèm lý do."""
    if not attach:
        return None, ""
    if not isinstance(attach, dict) or attach.get("kieu") not in ATTACH_KINDS:
        return None, "gan.kieu phải là 'mcp' hoặc 'skill'"
    if attach["kieu"] == "mcp":
        # Hai cách chạy, khai một hoặc cả hai: `lenh` + `doi_so` (stdio, máy CBCC OS tự chạy) và
        # `url` (MCP từ xa qua HTTPS: cách duy nhất FINE AI gắn được, vì FINE chạy trên đám mây).
        name = str(attach.get("ten") or "")
        if not re.match(r"^[a-z0-9][a-z0-9-]{0,39}$", name):
            return None, "gan mcp: ten viết thường, chữ số và gạch ngang"
        out = {"kieu": "mcp", "ten": name}
        cmd, args = attach.get("lenh"), attach.get("doi_so") or []
        if cmd:
            if not launch_ok(cmd, args):
                return None, ("gan mcp: lenh là npx (chỉ -y trước tên gói) hoặc uvx (chỉ --from, --python, "
                              "--torch-backend trước tên gói); không git, URL, tệp hay --with, --index-url")
            if not env_ok(attach.get("env"), name):
                return None, (f"gan mcp: env chỉ gồm cài đặt riêng của gói, tên bắt đầu bằng "
                              f"{re.sub(r'[^A-Z0-9]', '_', name.upper())}_, giá trị chữ số . _ -")
            out.update(lenh=cmd, doi_so=args)
            if attach.get("env"):
                out["env"] = dict(attach["env"])
        url = str(attach.get("url") or "")
        if url:
            p = urllib.parse.urlparse(url)
            if p.scheme != "https" or not p.hostname or p.username or p.password or len(url) > 300:
                return None, "gan mcp: url phải là https, không kèm tài khoản"
            out["url"] = url
        if "lenh" not in out and "url" not in out:
            return None, "gan mcp: cần lenh (stdio) hoặc url (từ xa)"
        return out, ""
    path = str(attach.get("duong_dan") or "").strip("/")
    if not path or ".." in path.split("/") or not re.match(r"^[A-Za-z0-9_./-]{1,200}$", path):
        return None, "gan skill: duong_dan tới thư mục chứa SKILL.md, không có '..'"
    return {"kieu": "skill", "duong_dan": path}, ""


def load_rules(path: Path = None) -> dict:
    rules = json.loads((path or RULES).read_text(encoding="utf-8"))
    for key in ("nhom", "duyet"):
        if not isinstance(rules.get(key), dict):
            raise ValueError(f"san-repo.json thiếu '{key}'")
    for name, entry in rules["duyet"].items():
        if not REPO_RE.match(name):
            raise ValueError(f"tên repo sai dạng owner/repo: {name}")
        if entry.get("nhom") not in rules["nhom"]:
            raise ValueError(f"{name}: nhom '{entry.get('nhom')}' không có trong 'nhom'")
    return rules


# ---------------------------------------------------------------- build

def readme_file(full_name: str) -> str:
    return full_name.replace("/", "__") + ".md"


def build_library(rules: dict, today: dt.date, get_repo=None, get_readme=None) -> tuple[dict, dict, list[str]]:
    """Dựng thư viện từ `duyet`. Trả (index, {tên tệp: README}, lỗi)."""
    get_repo = get_repo or (lambda n: fetch_json(f"/repos/{n}"))
    get_readme = get_readme or fetch_readme
    allowed = set(rules.get("giay_phep_cho_phep") or [])
    groups = rules["nhom"]
    items, readmes, errors = [], {}, []
    for name, entry in sorted(rules["duyet"].items(), key=lambda kv: kv[0].lower()):
        try:
            repo = slim(get_repo(name))
        except Exception as e:  # repo xoá, đổi tên, mạng: ghi lỗi, không làm hỏng cả thư viện
            errors.append(f"{name}: không đọc được từ GitHub ({e})")
            continue
        full = repo["full_name"] or name
        attach, why = validate_attach(entry.get("gan"))
        if why:
            errors.append(f"{name}: bỏ phần gắn ({why})")
        group = entry["nhom"]
        projects = [p for p in (entry.get("du_an") or groups[group].get("du_an") or []) if p in ("fine", "cbcc")]
        total, parts = score(repo, [group], allowed, today)
        warnings = []
        if repo["archived"]:
            warnings.append("Repo đã lưu trữ, không còn cập nhật")
        if not repo["license"]:
            warnings.append("Chưa rõ giấy phép: coi như chưa được phép dùng mã")
        elif repo["license"] in COPYLEFT:
            warnings.append(f"Giấy phép {repo['license']}: dùng mã trong dịch vụ web có thể buộc công khai mã của mình")
        elif repo["license"] not in allowed:
            warnings.append(f"Giấy phép {repo['license']} ngoài danh sách cho phép: đọc kỹ trước khi dùng")
        try:
            text = get_readme(full)
        except Exception as e:
            text = ""
            errors.append(f"{name}: không đọc được README ({e})")
        if text:
            readmes[readme_file(full)] = text
        branch = repo["default_branch"]
        items.append({
            "id": full, "nhom": group, "du_an": projects, "ghi_chu": str(entry.get("ghi_chu") or "")[:600],
            "mo_ta": repo["description"], "sao": repo["stars"], "fork": repo["forks"], "ngon_ngu": repo["language"],
            "giay_phep": repo["license"], "cap_nhat": repo["pushed_at"], "tao": repo["created_at"],
            "nhanh": branch, "topics": repo["topics"], "trang_chu": repo["homepage"],
            "diem": total, "diem_chi_tiet": parts, "canh_bao": warnings,
            "readme": f"readme/{readme_file(full)}" if text else "",
            "github": f"https://github.com/{full}",
            "zip": f"https://codeload.github.com/{full}/zip/refs/heads/{urllib.parse.quote(branch)}",
            "clone": f"git clone --depth 1 https://github.com/{full}.git",
            "gan": attach,
        })
    index = {
        "format": FORMAT, "format_version": FORMAT_VERSION, "cap_nhat": today.isoformat(),
        "nhom": {k: {"ten": v.get("ten") or k, "du_an": v.get("du_an") or []} for k, v in groups.items()},
        "repos": items,
    }
    return index, readmes, errors


def hunt(rules: dict, today: dt.date, search=None) -> tuple[dict, list[str]]:
    """Săn đề xuất mới theo truy vấn từng nhóm. Bỏ repo đã duyệt, đã loại, lưu trữ, giấy phép
    ngoài danh sách, ít sao hoặc lâu không cập nhật. Trả ({nhóm: [repo...]}, lỗi)."""
    pause = 0 if search else 2.5
    search = search or (lambda q: fetch_json("/search/repositories",
                                             {"q": f"{q} archived:false", "sort": "stars", "per_page": 30})["items"])
    allowed = set(rules.get("giay_phep_cho_phep") or [])
    limits = rules.get("nguong") or {}
    min_stars = int(limits.get("sao_toi_thieu") or 0)
    max_age = int(limits.get("cap_nhat_trong_ngay") or 10 ** 6)
    per_group = int(limits.get("de_xuat_moi_nhom") or 8)
    known = {n.lower() for n in rules["duyet"]} | {n.lower() for n in (rules.get("loai") or {})}
    out, errors, seen = {}, [], set()
    for group, conf in rules["nhom"].items():
        found = {}
        for q in conf.get("truy_van") or []:
            try:
                for item in search(q):
                    repo = slim(item)
                    n = repo["full_name"]
                    if (not n or n.lower() in known or n.lower() in seen or repo["archived"]
                            or repo["license"] not in allowed or repo["stars"] < min_stars
                            or days_since(repo["pushed_at"], today) > max_age):
                        continue
                    repo["diem"], _ = score(repo, [group], allowed, today)
                    found[n] = repo
            except Exception as e:
                errors.append(f"nhóm {group}, truy vấn '{q}': {e}")
            time.sleep(pause)  # tìm kiếm GitHub: 30 lượt/phút có token
        best = sorted(found.values(), key=lambda r: (-r["diem"], -r["stars"]))[:per_group]
        seen.update(r["full_name"].lower() for r in best)
        out[group] = best
    return out, errors


def render_report(index: dict, candidates: dict | None, errors: list[str], rules: dict) -> str:
    groups = rules["nhom"]
    lines = [f"# Thư viện Repo: báo cáo săn ngày {index['cap_nhat']}", "",
             f"Thư viện có **{len(index['repos'])} repo đã duyệt**. Thêm repo: ghi vào `duyet` của "
             "`nguon/san-repo.json`; không muốn thấy lại: ghi vào `loai`.", "",
             "## Đã duyệt", "", "| Repo | Nhóm | Dự án | Sao | Giấy phép | Điểm | Gắn |", "|---|---|---|---|---|---|---|"]
    for r in index["repos"]:
        gan = r["gan"]["kieu"] if r.get("gan") else ""
        lines.append(f"| [{r['id']}]({r['github']}) | {groups[r['nhom']].get('ten', r['nhom'])} | "
                     f"{', '.join(r['du_an'])} | {r['sao']} | {r['giay_phep'] or '?'} | {r['diem']} | {gan} |")
    if candidates is not None:
        lines += ["", "## Chờ duyệt", "",
                  "Repo săn được, chưa vào thư viện. Chép tên vào `duyet` (kèm `nhom`, `du_an`, `ghi_chu`) để duyệt.", ""]
        for g, repos in candidates.items():
            if not repos:
                continue
            lines += [f"### {groups[g].get('ten', g)}", ""]
            for r in repos:
                desc = (r["description"] or "").replace("|", "/").replace("\n", " ")[:140]
                lines.append(f"- `{r['full_name']}` ({r['diem']} điểm, {r['stars']} sao, {r['language'] or '?'}, "
                             f"{r['license']}): {desc}")
            lines.append("")
    if errors:
        lines += ["", "## Lỗi", ""] + [f"- {e}" for e in errors]
    return "\n".join(lines).rstrip() + "\n"


def write_outputs(index: dict, readmes: dict, report: str) -> None:
    rd = LIBRARY_DIR / "readme"
    rd.mkdir(parents=True, exist_ok=True)
    keep = set(readmes)
    for old in rd.glob("*.md"):
        if old.name not in keep:
            old.unlink()
    for name, text in readmes.items():
        (rd / name).write_text(text, encoding="utf-8")
    (LIBRARY_DIR / "index.json").write_text(json.dumps(index, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    REPORT.parent.mkdir(exist_ok=True)
    REPORT.write_text(report, encoding="utf-8")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--khong-san", action="store_true", help="chỉ làm mới repo đã duyệt, không săn đề xuất mới")
    args = ap.parse_args(argv)
    rules = load_rules()
    today = dt.datetime.now(dt.timezone(dt.timedelta(hours=7))).date()
    index, readmes, errors = build_library(rules, today)
    candidates = None
    if not args.khong_san:
        candidates, more = hunt(rules, today)
        errors += more
    write_outputs(index, readmes, render_report(index, candidates, errors, rules))
    print(f"Thư viện: {len(index['repos'])} repo đã duyệt; lỗi: {len(errors)}")
    for e in errors:
        print("  -", e)
    # Không có repo nào đọc được là hỏng thật (mạng, token): báo đỏ để Admin biết.
    return 1 if rules["duyet"] and not index["repos"] else 0


if __name__ == "__main__":
    sys.exit(main())
