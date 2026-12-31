# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Buat stiker dari gambar — Moorvem Project (referensi pola Ultroid, kode original)."""
from moorvem.plugin_helpers import image_reply, media_info


def register(registry, default_category):
    api = registry.plugin_api('stickertools', 'Official', 'Buat stiker dari gambar', 'Make sticker from image')
    @api.command("sticker", "Gambar reply jadi stiker", "Replied image to sticker", "sticker")
    async def sticker(ctx):
        def make(img):
            img = img.convert("RGBA")
            img.thumbnail((512, 512))
            return img
        await image_reply(ctx, make, "moorvem-sticker.webp",
                          ctx.say("Stiker Moorvem", "Moorvem sticker"))

    @api.command("stickerinfo", "Info stiker reply", "Replied sticker info", "stickerinfo")
    async def stickerinfo(ctx):
        msg = await ctx.reply_msg()
        if not msg or not msg.media:
            await ctx.tree(ctx.t("reply_media"), [])
            return
        await ctx.tree("🎨 Sticker", media_info(msg))
