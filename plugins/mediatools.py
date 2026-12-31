# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Info media reply — Moorvem Project (referensi pola Ultroid, kode original)."""
from moorvem.plugin_helpers import media_info


def register(registry, default_category):
    api = registry.plugin_api('mediatools', 'Official', 'Info media reply', 'Replied media info')
    @api.command("mediainfo", "Info media reply", "Replied media info", "mediainfo")
    async def mediainfo(ctx):
        msg = await ctx.reply_msg()
        if not msg or not msg.media:
            await ctx.tree(ctx.t("reply_media"), [])
            return
        await ctx.tree("🎞 Media", media_info(msg))
