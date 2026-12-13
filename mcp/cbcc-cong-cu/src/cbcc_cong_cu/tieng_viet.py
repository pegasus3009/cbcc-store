"""MCP xử lý tiếng Việt bằng underthesea: chuẩn hoá dấu, tách câu, tách từ, tìm tên riêng. Chạy trên máy, nhanh."""
from __future__ import annotations

from mcp.server.fastmcp import FastMCP

MAX = 50000
mcp = FastMCP("cbcc-tieng-viet")


def _text(van_ban: str) -> str:
    if not isinstance(van_ban, str) or not van_ban.strip():
        raise ValueError("Thiếu văn bản.")
    if len(van_ban) > MAX:
        raise ValueError(f"Văn bản dài quá {MAX} ký tự; chia nhỏ rồi gọi lại.")
    return van_ban


def _safe(fn):
    def wrap(*a, **k):
        try:
            return fn(*a, **k)
        except ValueError as e:
            return {"ok": False, "error": str(e)}
    wrap.__name__, wrap.__doc__ = fn.__name__, fn.__doc__
    wrap.__signature__ = __import__("inspect").signature(fn)
    return wrap


@mcp.tool()
@_safe
def chuan_hoa_dau(van_ban: str) -> dict:
    """Đưa cách bỏ dấu tiếng Việt về một kiểu thống nhất (ví dụ "hoà" thành "hòa", "thuý" thành "thúy") và chữ tổ
    hợp về dựng sẵn, giữ nguyên dấu câu và khoảng trắng. Trả văn bản đã sửa và danh sách từ đã đổi để người soạn
    duyệt lại; kiểu bỏ dấu đơn vị quy định thì theo quy định đó."""
    import re
    import unicodedata

    from underthesea import text_normalize

    src = unicodedata.normalize("NFC", _text(van_ban))
    changed: dict[str, list] = {}

    def fix(m):
        w = m.group(0)
        new = text_normalize(w).strip()
        if not new or " " in new:
            return w
        if new != w:
            changed.setdefault(w, [new, 0])[1] += 1
        return new

    out = re.sub(r"\w+", fix, src)
    return {"ok": True, "van_ban": out, "so_tu_doi": sum(n for _, n in changed.values()),
            "tu_doi": [{"truoc": k, "sau": v, "so_lan": n} for k, (v, n) in list(changed.items())[:200]],
            "da_doi_ma_unicode": src != van_ban}


@mcp.tool()
@_safe
def tach_cau(van_ban: str) -> dict:
    """Tách văn bản thành từng câu; kèm độ dài (số từ) để tìm câu quá dài cần viết lại."""
    from underthesea import sent_tokenize

    sents = sent_tokenize(_text(van_ban))
    return {"ok": True, "cau": [{"stt": i, "cau": s, "so_tu": len(s.split())} for i, s in enumerate(sents, 1)]}


@mcp.tool()
@_safe
def tach_tu(van_ban: str) -> dict:
    """Tách từ tiếng Việt (từ ghép nối bằng dấu gạch dưới), dùng để đếm từ khoá hay lập chỉ mục."""
    from underthesea import word_tokenize

    return {"ok": True, "van_ban": word_tokenize(_text(van_ban), format="text")}


@mcp.tool()
@_safe
def tim_ten_rieng(van_ban: str) -> dict:
    """Liệt kê tên người, tổ chức, địa danh máy nhận ra trong văn bản, kèm số lần xuất hiện, để soát tên viết
    thống nhất. Máy có thể nhận nhầm: chỉ dùng làm danh sách gợi ý để người soạn kiểm tra."""
    from underthesea import ner, sent_tokenize

    found: dict[tuple[str, str], int] = {}
    for sent in sent_tokenize(_text(van_ban)):
        cur, kind = [], ""
        for tok in ner(sent) + [("", "", "", "O")]:
            word, tag = tok[0], tok[-1]
            if tag.startswith("I-") and cur and tag[2:] == kind:
                cur.append(word)
                continue
            if cur:
                key = (kind, " ".join(cur))
                found[key] = found.get(key, 0) + 1
            cur, kind = ([word], tag[2:]) if tag.startswith("B-") else ([], "")
    names = {"PER": "nguoi", "ORG": "to_chuc", "LOC": "dia_danh"}
    out: dict[str, list] = {v: [] for v in names.values()}
    for (kind, text), n in sorted(found.items(), key=lambda x: -x[1]):
        if kind in names:
            out[names[kind]].append({"ten": text, "so_lan": n})
    return {"ok": True, **out, "luu_y": "Danh sách máy nhận ra, có thể sót hoặc nhầm; cần người soạn kiểm tra."}


def main() -> None:
    mcp.run()


if __name__ == "__main__":
    main()
