# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Ubah format gambar — Moorvem Project (referensi pola Ultroid, kode original)."""
from moorvem.helpers import esc
from moorvem.plugin_helpers import image_reply


def register(registry, default_category):
    api = registry.plugin_api('converter', 'Official', 'Ubah format gambar', 'Convert image format')
    @api.command("convert", "Ubah gambar ke png/jpg/webp", "Convert image to png/jpg/webp", "convert png|jpg|webp")
    async def convert(ctx):
        fmt = (ctx.args[0].lower() if ctx.args else "png")
        if fmt not in ("png", "jpg", "webp"):
            await ctx.tree(ctx.t("usage"), [f"<code>{esc(ctx.prefix)}convert png|jpg|webp</code>"])
            return
        await image_reply(ctx, lambda img: img, f"converted.{fmt}",
                          ctx.say(f"Gambar {fmt.upper()}", f"{fmt.upper()} image"))
