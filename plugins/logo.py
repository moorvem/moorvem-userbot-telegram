# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Logo teks premium minimalis — Moorvem Project.

Font Clash Display (Fontshare) dibundel lokal di assets/fonts/.
"""
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

from moorvem.config import ROOT
from moorvem.plugin_helpers import save_image

FONTS = ROOT / "assets" / "fonts"
GOLD = (212, 175, 105)
GOLD_LIGHT = (240, 214, 160)
INK = (245, 242, 235)
MUTED = (168, 164, 152)


def _font(name, size):
    path = FONTS / name
    if path.exists():
        return ImageFont.truetype(str(path), size)
    return ImageFont.load_default(size=size)


def _spaced_width(draw, text, font, tracking):
    return sum(draw.textlength(ch, font=font) for ch in text) \
        + tracking * max(0, len(text) - 1)


def _draw_spaced(draw, center_x, y, text, font, fill, tracking):
    x = center_x - _spaced_width(draw, text, font, tracking) / 2
    for ch in text:
        draw.text((x, y), ch, font=font, fill=fill, anchor="lm")
        x += draw.textlength(ch, font=font) + tracking


def _fit_font(draw, text, max_width, start, tracking_ratio=0.18):
    size = start
    while size > 40:
        font = _font("ClashDisplay-Semibold.ttf", size)
        if _spaced_width(draw, text, font, size * tracking_ratio) <= max_width:
            return font, size * tracking_ratio
        size -= 8
    font = _font("ClashDisplay-Semibold.ttf", size)
    return font, size * tracking_ratio


def render_logo(text="MOORVEM"):
    """Render logo 1600x1600, digambar 2x lalu diperkecil biar halus."""
    ss = 2
    size = 1600 * ss
    cx = cy = size // 2

    # Latar gradasi diagonal gelap
    img = Image.new("RGB", (size, size), (10, 12, 17))
    px = img.load()
    for y in range(0, size, 4):
        for x in range(0, size, 4):
            t = (x + y) / (2 * size)
            color = (int(10 + 14 * t), int(12 + 15 * t), int(17 + 20 * t))
            for dy in range(4):
                for dx in range(4):
                    px[x + dx, y + dy] = color

    # Cahaya lembut di tengah
    glow = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    r = 760 * ss
    gd.ellipse((cx - r, cy - r - 120 * ss, cx + r, cy + r - 120 * ss),
               fill=(212, 175, 105, 42))
    img = Image.alpha_composite(
        img.convert("RGBA"), glow.filter(ImageFilter.GaussianBlur(220 * ss)))

    draw = ImageDraw.Draw(img, "RGBA")

    # Ring tipis emas bergradasi + ring dalam samar
    radius = 618 * ss
    box = (cx - radius, cy - radius, cx + radius, cy + radius)
    for start in range(0, 360, 2):
        t = (math.sin(math.radians(start - 90)) + 1) / 2
        color = tuple(int(GOLD[i] + (GOLD_LIGHT[i] - GOLD[i]) * t)
                      for i in range(3)) + (235,)
        draw.arc(box, start, start + 2.4, fill=color, width=3 * ss)
    inner = 588 * ss
    draw.ellipse((cx - inner, cy - inner, cx + inner, cy + inner),
                 outline=(212, 175, 105, 70), width=1 * ss)

    # Berlian kecil di puncak ring
    dy = cy - radius
    d = 13 * ss
    draw.polygon([(cx, dy - d), (cx + d, dy), (cx, dy + d), (cx - d, dy)],
                 fill=GOLD_LIGHT + (255,))

    # Teks utama, huruf renggang, otomatis muat
    label = " ".join((text or "MOORVEM").split()).upper()[:24] or "MOORVEM"
    font, tracking = _fit_font(draw, label, 1020 * ss, 168 * ss)
    _draw_spaced(draw, cx, cy - 36 * ss, label, font, INK + (255,), tracking)

    # Garis pemisah tipis + berlian tengah
    line_y = cy + 92 * ss
    half = 86 * ss
    draw.line((cx - half, line_y, cx - 22 * ss, line_y),
              fill=GOLD + (200,), width=2 * ss)
    draw.line((cx + 22 * ss, line_y, cx + half, line_y),
              fill=GOLD + (200,), width=2 * ss)
    d = 8 * ss
    draw.polygon([(cx, line_y - d), (cx + d, line_y),
                  (cx, line_y + d), (cx - d, line_y)], fill=GOLD + (255,))

    # Subjudul kecil renggang
    sub = "@MOORVEMDEV"
    sub_font = _font("ClashDisplay-Medium.ttf", 44 * ss)
    _draw_spaced(draw, cx, cy + 168 * ss, sub, sub_font,
                 MUTED + (255,), 14 * ss)

    # Vignette halus di tepi
    vignette = Image.new("L", (size, size), 0)
    vd = ImageDraw.Draw(vignette)
    vd.ellipse((-420 * ss, -420 * ss, size + 420 * ss, size + 420 * ss), fill=255)
    vignette = vignette.filter(ImageFilter.GaussianBlur(260 * ss))
    dark = Image.new("RGBA", (size, size), (0, 0, 0, 255))
    img = Image.composite(img, dark, vignette)

    return img.convert("RGB").resize((1600, 1600), Image.LANCZOS)


def register(registry, default_category):
    api = registry.plugin_api('logo', 'Official', 'Logo teks premium', 'Premium text logo')

    @api.command("logo", "Buat logo teks premium", "Make a premium text logo", "logo <teks>")
    async def logo(ctx):
        img = render_logo(ctx.argstr or "MOORVEM")
        out = save_image(img, "moorvem-logo.png")
        await ctx.send_file(out, "Logo")
        await ctx.tree("Logo", [ctx.t("done")])
