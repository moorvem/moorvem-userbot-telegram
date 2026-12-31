# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Kompres gambar reply — Moorvem Project (referensi pola Ultroid, kode original)."""
from moorvem.plugin_helpers import image_reply


def register(registry, default_category):
    api = registry.plugin_api('compressor', 'Official', 'Kompres gambar reply', 'Compress replied image')
    @api.command("compress", "Kompres gambar reply", "Compress replied image", "compress [kualitas]")
    async def compress(ctx):
        quality = int(ctx.args[0]) if ctx.args and ctx.args[0].isdigit() else 60
        def shrink(img):
            img = img.convert("RGB")
            img.thumbnail((1280, 1280))
            return img
        await image_reply(ctx, shrink, "compressed.jpg",
                          ctx.say("Gambar terkompres", "Compressed image"))
