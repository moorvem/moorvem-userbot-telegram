# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Info story — Moorvem Project (referensi pola Ultroid, kode original)."""
from moorvem.plugin_helpers import media_info


def register(registry, default_category):
    api = registry.plugin_api('stories', 'Official', 'Info story', 'Story info')
    @api.command("storyinfo", "Info media story reply", "Replied story media info", "storyinfo", aliases=("stories",))
    async def storyinfo(ctx):
        msg = await ctx.reply_msg()
        if not msg or not msg.media:
            await ctx.tree(ctx.t("reply_media"), [])
            return
        await ctx.tree("📸 Story", media_info(msg))
