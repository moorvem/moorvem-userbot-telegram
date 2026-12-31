# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Alat gambar: info/invert/gray/blur — Moorvem Project (referensi pola Ultroid, kode original)."""
from PIL import ImageFilter, ImageOps
from moorvem.plugin_helpers import image_reply, media_info


def register(registry, default_category):
    api = registry.plugin_api('imagetools', 'Official', 'Alat gambar: info/invert/gray/blur', 'Image tools: info/invert/gray/blur')
    @api.command("imginfo", "Info gambar reply", "Replied image info", "imginfo")
    async def imginfo(ctx):
        msg = await ctx.reply_msg()
        if not msg or not msg.media:
            await ctx.tree(ctx.t("reply_media"), [])
            return
        await ctx.tree("🖼 Image", media_info(msg))

    @api.command("invert", "Balik warna gambar", "Invert image colors", "invert")
    async def invert(ctx):
        await image_reply(ctx, lambda i: ImageOps.invert(i.convert("RGB")),
                          "inverted.jpg", "Invert")

    @api.command("grayscale", "Gambar jadi hitam putih", "Grayscale image", "grayscale", aliases=("gray",))
    async def grayscale(ctx):
        await image_reply(ctx, lambda i: ImageOps.grayscale(i).convert("RGB"),
                          "grayscale.jpg", "Grayscale")

    @api.command("blur", "Blur gambar reply", "Blur replied image", "blur")
    async def blur(ctx):
        await image_reply(ctx, lambda i: i.convert("RGB").filter(ImageFilter.GaussianBlur(6)),
                          "blurred.jpg", "Blur")
