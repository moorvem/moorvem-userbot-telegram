# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Resize gambar reply — Moorvem Project (referensi pola Ultroid, kode original)."""
from moorvem.helpers import esc
from moorvem.plugin_helpers import image_reply


def register(registry, default_category):
    api = registry.plugin_api('resize', 'Official', 'Resize gambar reply', 'Resize replied image')
    @api.command("resize", "Resize gambar: 50% atau 800x600", "Resize image: 50% or 800x600", "resize <ukuran>")
    async def resize(ctx):
        size = ctx.args[0].lower() if ctx.args else "50%"
        def transform(img):
            if size.endswith("%") and size[:-1].isdigit():
                ratio = max(5, min(int(size[:-1]), 400)) / 100
                return img.resize((max(1, int(img.width * ratio)),
                                   max(1, int(img.height * ratio))))
            if "x" in size:
                w, h = size.split("x", 1)
                if w.isdigit() and h.isdigit():
                    return img.resize((int(w), int(h)))
            return img
        await image_reply(ctx, transform, "resized.jpg",
                          ctx.say("Gambar ter-resize", "Resized image"))
