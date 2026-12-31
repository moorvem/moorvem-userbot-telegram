# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Buat GIF dari gambar — Moorvem Project (referensi pola Ultroid, kode original)."""
from pathlib import Path
from moorvem.plugin_helpers import open_image, save_image


def register(registry, default_category):
    api = registry.plugin_api('giftools', 'Official', 'Buat GIF dari gambar', 'Make GIF from image')
    @api.command("togif", "Gambar reply jadi GIF", "Replied image to GIF", "togif")
    async def togif(ctx):
        msg, path = await ctx.download_reply()
        if not path:
            await ctx.tree(ctx.t("reply_media"), [])
            return
        try:
            img = open_image(path).convert("RGB")
            img.thumbnail((512, 512))
            out = save_image(img, "moorvem.gif", fmt="GIF")
            await ctx.send_file(out, "GIF")
            await ctx.tree("🎞 GIF", [ctx.t("done")])
        finally:
            Path(path).unlink(missing_ok=True)
