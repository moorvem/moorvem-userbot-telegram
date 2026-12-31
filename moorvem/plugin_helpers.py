# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Helper bersama plugin Moorvem Project (kode original)."""
import asyncio
import json
import urllib.request
from pathlib import Path

from .config import ROOT
from .helpers import esc

TMP = ROOT / "data" / "tmp"


def label(entity):
    if entity is None:
        return "-"
    name = " ".join(x for x in [getattr(entity, "first_name", None),
                                getattr(entity, "last_name", None),
                                getattr(entity, "title", None)] if x)
    username = getattr(entity, "username", None)
    return name or (f"@{username}" if username else str(getattr(entity, "id", "-")))


async def fetch_json(url, timeout=15):
    def _get():
        req = urllib.request.Request(url, headers={"User-Agent": "MoorvemProject/1.0"})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8", "ignore"))
    return await asyncio.get_running_loop().run_in_executor(None, _get)


async def fetch_bytes(url, timeout=30, limit=20 * 1024 * 1024):
    def _get():
        req = urllib.request.Request(url, headers={"User-Agent": "MoorvemProject/1.0"})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = resp.read(limit + 1)
            if len(data) > limit:
                raise ValueError("file too large")
            return data
    return await asyncio.get_running_loop().run_in_executor(None, _get)


def tmp_path(name):
    TMP.mkdir(parents=True, exist_ok=True)
    return TMP / name


def open_image(path):
    from PIL import Image
    img = Image.open(path)
    img.load()
    return img


def save_image(img, name, fmt=None, quality=90):
    path = tmp_path(name)
    if path.suffix.lower() in (".jpg", ".jpeg") and img.mode in ("RGBA", "P"):
        img = img.convert("RGB")
    img.save(path, format=fmt, quality=quality)
    return path


async def image_reply(ctx, transform, out_name, caption=""):
    msg, path = await ctx.download_reply()
    if not path:
        await ctx.tree(ctx.t("reply_media"), [])
        return None
    try:
        img = open_image(path)
        result = transform(img)
        out = save_image(result, out_name)
        await ctx.send_file(out, caption)
        await ctx.edit(f"<b>{esc(caption or out_name)}</b>")
        return out
    finally:
        Path(path).unlink(missing_ok=True)


def media_info(msg):
    lines = []
    media = getattr(msg, "media", None)
    lines.append(f"📦 {type(media).__name__ if media else '-'}")
    file = getattr(msg, "file", None)
    if file:
        if getattr(file, "name", None):
            lines.append(f"📄 {esc(file.name)}")
        if getattr(file, "size", None):
            from .helpers import human_size
            lines.append(f"💾 {human_size(file.size)}")
        if getattr(file, "mime_type", None):
            lines.append(f"🧾 {esc(file.mime_type)}")
        if getattr(file, "duration", None):
            lines.append(f"⏱ {file.duration}s")
        if getattr(file, "width", None):
            lines.append(f"📐 {file.width}x{file.height}")
    return lines


# ---------- transform teks ----------
def fancy(text):
    table = str.maketrans(
        "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ",
        "𝖺𝖻𝖼𝖽𝖾𝖿𝗀𝗁𝗂𝗃𝗄𝗅𝗆𝗇𝗈𝗉𝗊𝗋𝗌𝗍𝗎𝗏𝗐𝗑𝗒𝗓"
        "𝖠𝖡𝖢𝖣𝖤𝖥𝖦𝖧𝖨𝖩𝖪𝖫𝖬𝖭𝖮𝖯𝖰𝖱𝖲𝖳𝖴𝖵𝖶𝖷𝖸𝖹")
    return text.translate(table)


def glitch(text):
    marks = ["\u0300", "\u0301", "\u0302", "\u0336", "\u0313"]
    return "".join(c + (marks[i % len(marks)] if c.isalpha() else "")
                   for i, c in enumerate(text))


FONT_STYLES = {
    "bold": lambda s: s.translate(str.maketrans(
        "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789",
        "𝐚𝐛𝐜𝐝𝐞𝐟𝐠𝐡𝐢𝐣𝐤𝐥𝐦𝐧𝐨𝐩𝐪𝐫𝐬𝐭𝐮𝐯𝐰𝐱𝐲𝐳𝐀𝐁𝐂𝐃𝐄𝐅𝐆𝐇𝐈𝐉𝐊𝐋𝐌𝐍𝐎𝐏𝐐𝐑𝐒𝐓𝐔𝐕𝐖𝐗𝐘𝐙𝟎𝟏𝟐𝟑𝟒𝟓𝟔𝟕𝟖𝟗")),
    "mono": lambda s: s.translate(str.maketrans(
        "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789",
        "𝚊𝚋𝚌𝚍𝚎𝚏𝚐𝚑𝚒𝚓𝚔𝚕𝚖𝚗𝚘𝚙𝚚𝚛𝚜𝚝𝚞𝚟𝚠𝚡𝚢𝚣𝙰𝙱𝙲𝙳𝙴𝙵𝙶𝙷𝙸𝙹𝙺𝙻𝙼𝙽𝙾𝙿𝚀𝚁𝚂𝚃𝚄𝚅𝚆𝚇𝚈𝚉𝟶𝟷𝟸𝟹𝟺𝟻𝟼𝟽𝟾𝟿")),
    "small": lambda s: s.upper(),
    "wide": lambda s: " ".join(s),
}


def safe_calc(expr):
    import ast
    import operator
    ops = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
           ast.Div: operator.truediv, ast.Mod: operator.mod, ast.Pow: operator.pow,
           ast.USub: operator.neg, ast.UAdd: operator.pos,
           ast.FloorDiv: operator.floordiv}

    def ev(node):
        if isinstance(node, ast.Expression):
            return ev(node.body)
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in ops:
            return ops[type(node.op)](ev(node.left), ev(node.right))
        if isinstance(node, ast.UnaryOp) and type(node.op) in ops:
            return ops[type(node.op)](ev(node.operand))
        raise ValueError("ekspresi tidak didukung")
    return ev(ast.parse(expr, mode="eval"))


async def target_user(ctx):
    """User target: reply, atau @username/id argumen pertama."""
    user = await ctx.reply_user()
    if user:
        return user
    if ctx.args:
        try:
            return await ctx.client.get_entity(ctx.args[0])
        except Exception:
            return None
    return None
