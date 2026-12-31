# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Info dan thumbnail video — Moorvem Project (referensi pola Ultroid, kode original)."""
from pathlib import Path
from moorvem.plugin_helpers import media_info


def register(registry, default_category):
    api = registry.plugin_api('videotools', 'Official', 'Info dan thumbnail video', 'Video info and thumbnail')
    @api.command("videoinfo", "Info video reply", "Replied video info", "videoinfo")
    async def videoinfo(ctx):
        msg = await ctx.reply_msg()
        if not msg or not msg.media:
            await ctx.tree(ctx.t("reply_media"), [])
            return
        await ctx.tree("🎬 Video", media_info(msg))

    @api.command("thumb", "Thumbnail video reply", "Replied video thumbnail", "thumb")
    async def thumb(ctx):
        msg = await ctx.reply_msg()
        if not msg or not msg.media:
            await ctx.tree(ctx.t("reply_media"), [])
            return
        from moorvem.plugin_helpers import tmp_path
        path = await msg.download_media(file=str(tmp_path("thumb.jpg")), thumb=-1)
        if not path:
            await ctx.tree(ctx.t("not_found"), [])
            return
        await ctx.send_file(path, "Thumbnail")
        await ctx.tree("🎬 Thumb", [ctx.t("done")])
        Path(path).unlink(missing_ok=True)
