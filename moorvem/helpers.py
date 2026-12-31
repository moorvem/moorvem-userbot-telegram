# Copyright (c) 2026 Moorvem Project (@moorvemdev)
import html
import re
import time

# Emoji/simbol di awal baris dibuang: tampilan minimalis, tidak ramai.
_LEADING_ICON = re.compile(
    r"^(?:[\U0001F000-\U0001FAFF☀-➿⬀-⯿️]+\s*)+")


def esc(value) -> str:
    return html.escape(str(value), quote=False)


def _clean(line) -> str:
    return _LEADING_ICON.sub("", str(line)).strip()


def panel(title: str, lines=(), footer: str | None = None,
          style: str = "clean") -> str:
    """Desain minimalis premium Moorvem Project.

    clean (bawaan): judul bold, baris renggang, tanpa tree.
    tree: hanya menu inti (help utama), format ┌ ├ └.
    Nilai/perintah memakai efek <code> dari pemanggil.
    """
    body = [_clean(line) for line in lines]
    while body and not body[0]:
        body.pop(0)
    while body and not body[-1]:
        body.pop()
    if style == "tree":
        rows = [f"┌ <b>{esc(_clean(title))}</b>"]
        for i, line in enumerate(body):
            if not line:
                rows.append("├")
                continue
            mark = "└" if i == len(body) - 1 and not footer else "├"
            rows.append(f"{mark} {line}")
        if footer:
            rows.append(f"└ <i>{esc(footer)}</i>")
        return "\n".join(rows)
    rows = [f"<b>{esc(_clean(title))}</b>"]
    if body:
        rows.append("")
        rows.extend(body)
    if footer:
        rows.append("")
        rows.append(f"<i>{esc(footer)}</i>")
    return "\n".join(rows)


# Nama lama dipertahankan untuk semua plugin; tampilannya sekarang clean.
def tree(title: str, lines=(), footer: str | None = None,
         style: str = "clean") -> str:
    return panel(title, lines, footer, style)


def human_duration(seconds: float) -> str:
    seconds = int(max(0, seconds))
    d, rem = divmod(seconds, 86400)
    h, rem = divmod(rem, 3600)
    m, s = divmod(rem, 60)
    parts = []
    if d:
        parts.append(f"{d}d")
    if h:
        parts.append(f"{h}h")
    if m:
        parts.append(f"{m}m")
    parts.append(f"{s}s")
    return " ".join(parts)


def human_size(n: float) -> str:
    for unit in ("B", "KB", "MB", "GB"):
        if n < 1024 or unit == "GB":
            return f"{n:.1f} {unit}" if unit != "B" else f"{int(n)} B"
        n /= 1024
    return f"{n:.1f} GB"


def now() -> float:
    return time.time()
