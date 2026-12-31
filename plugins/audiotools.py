# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Info audio yang di-reply — Moorvem Project (referensi pola Ultroid, kode original)."""
from moorvem.plugin_helpers import media_info


def register(registry, default_category):
    api = registry.plugin_api('audiotools', 'Official', 'Info audio yang di-reply', 'Replied audio info')
    @api.command("audioinfo", "Info audio reply", "Replied audio info", "audioinfo", aliases=("voiceinfo",))
    async def audioinfo(ctx):
        msg = await ctx.reply_msg()
        if not msg or not msg.media:
            await ctx.tree(ctx.t("reply_media"), [])
            return
        await ctx.tree("🎵 Audio", media_info(msg))
