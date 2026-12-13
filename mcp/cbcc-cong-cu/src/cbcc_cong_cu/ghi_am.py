"""MCP chép lời ghi âm cuộc họp bằng faster-whisper, chạy ngay trên máy, không gửi âm thanh ra ngoài."""
from __future__ import annotations

import os

from mcp.server.fastmcp import FastMCP

from . import jobs, paths

AUDIO = (".mp3", ".m4a", ".wav", ".ogg", ".oga", ".opus", ".flac", ".aac", ".wma", ".webm", ".mp4", ".mkv", ".mov")
MODELS = ("tiny", "base", "small", "medium", "large-v3-turbo", "large-v3")

mcp = FastMCP("cbcc-ghi-am")


def _model(name: str) -> str:
    name = (name or os.environ.get("CBCC_WHISPER_MODEL") or "small").strip()
    if name not in MODELS:
        raise ValueError("Mô hình phải là một trong: " + ", ".join(MODELS))
    return name


@mcp.tool()
def bat_dau_chep_loi(duong_dan: str, mo_hinh: str = "", ngon_ngu: str = "vi") -> dict:
    """Bắt đầu chép lời một tệp ghi âm hoặc video cuộc họp (mp3, m4a, wav, mp4...) thành văn bản có mốc thời gian.

    Chạy nền vì có thể mất lâu (máy 2 CPU, mô hình small: khoảng 1/3 đến 1 lần thời lượng ghi âm). Trả mã việc;
    gọi `xem_viec` để xem tiến độ và lấy bản chép lời. Lần đầu sẽ tải mô hình (~500 MB với small).
    mo_hinh: tiny, base, small (mặc định), medium, large-v3-turbo. ngon_ngu: mã ngôn ngữ, mặc định vi.
    """
    try:
        src = paths.input_file(duong_dan, AUDIO)
        model = _model(mo_hinh)
    except ValueError as e:
        return {"ok": False, "error": str(e)}
    lang = (ngon_ngu or "vi").strip()[:5]
    out = jobs.start("ghi-am", {"src": str(src), "model": model, "lang": lang})
    if out.get("ok"):
        out["next"] = "Gọi xem_viec với mã việc này sau vài phút."
    return out


@mcp.tool()
def xem_viec(ma_viec: str) -> dict:
    """Xem tiến độ một việc chép lời; khi xong trả bản chép lời (có mốc [phút:giây]) và đường dẫn tệp .txt, .srt."""
    return jobs.view(ma_viec)


def _stamp(sec: float, srt: bool = False) -> str:
    h, rem = divmod(int(sec), 3600)
    m, s = divmod(rem, 60)
    if srt:
        return f"{h:02d}:{m:02d}:{s:02d},{int((sec - int(sec)) * 1000):03d}"
    return f"{h:02d}:{m:02d}:{s:02d}" if h else f"{m:02d}:{s:02d}"


def run_job(params: dict, progress) -> dict:
    from faster_whisper import WhisperModel

    src = paths.input_file(params["src"], AUDIO)
    threads = max(1, min(4, (os.cpu_count() or 2) - 1))
    progress(1, "Đang nạp mô hình " + params["model"])
    model = WhisperModel(params["model"], device="cpu", compute_type="int8", cpu_threads=threads)
    segments, info = model.transcribe(str(src), language=params.get("lang") or None, vad_filter=True,
                                      beam_size=1, condition_on_previous_text=False)
    total = float(info.duration or 0) or 1.0
    txt_path = paths.free_output(src, "chep-loi.txt")
    srt_path = paths.free_output(src, "chep-loi.srt")
    with open(txt_path, "w", encoding="utf-8") as txt, open(srt_path, "w", encoding="utf-8") as srt:
        txt.write(f"# Bản chép lời tự động: {src.name}\n# Mô hình {params['model']}, thời lượng "
                  f"{_stamp(total)}. Máy chép, CẦN NGƯỜI NGHE LẠI các đoạn quan trọng.\n\n")
        i = 0
        for seg in segments:
            line = seg.text.strip()
            if not line:
                continue
            i += 1
            txt.write(f"[{_stamp(seg.start)}] {line}\n")
            srt.write(f"{i}\n{_stamp(seg.start, True)} --> {_stamp(seg.end, True)}\n{line}\n\n")
            progress(min(99, seg.end * 100 / total), f"Đã chép tới {_stamp(seg.end)} / {_stamp(total)}")
    return {"text": str(txt_path), "srt": str(srt_path)}


def main() -> None:
    mcp.run()


if __name__ == "__main__":
    main()
