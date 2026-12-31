# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Info/download YouTube — Moorvem Project (referensi pola Ultroid, kode original)."""
import asyncio
from moorvem.helpers import esc
from moorvem.plugin_helpers import tmp_path


def register(registry, default_category):
    api = registry.plugin_api('youtube', 'Official', 'Info/download YouTube', 'YouTube info/download')
    @api.command("ytinfo", "Info video YouTube", "YouTube video info", "ytinfo <url>")
    async def ytinfo(ctx):
        if not ctx.args or not ctx.args[0].startswith("http"):
            await ctx.tree(ctx.t("usage"), [f"<code>{esc(ctx.prefix)}ytinfo https://…</code>"])
            return
        def run():
            import yt_dlp
            with yt_dlp.YoutubeDL({"quiet": True, "skip_download": True}) as ydl:
                return ydl.extract_info(ctx.args[0], download=False)
        info = await asyncio.get_running_loop().run_in_executor(None, run)
        await ctx.tree("▶️ YouTube", [f"🎬 {esc(info.get('title', '-'))}",
                                       f"👤 {esc(info.get('uploader', '-'))}",
                                       f"⏱ {info.get('duration', '-')}s"])

    @api.command("yt", "Download video YouTube", "Download YouTube video", "yt <url>", aliases=("ytdl",))
    async def yt(ctx):
        if not ctx.args or not ctx.args[0].startswith("http"):
            await ctx.tree(ctx.t("usage"), [f"<code>{esc(ctx.prefix)}yt https://…</code>"])
            return
        await ctx.tree("▶️ YouTube", [ctx.t("processing") + "…"])
        out = tmp_path("youtube-%(id)s.%(ext)s")
        def run():
            import yt_dlp
            with yt_dlp.YoutubeDL({"outtmpl": str(out), "format": "mp4/best",
                                   "max_filesize": 45 * 1024 * 1024, "quiet": True}) as ydl:
                info = ydl.extract_info(ctx.args[0], download=True)
                return ydl.prepare_filename(info)
        path = await asyncio.get_running_loop().run_in_executor(None, run)
        await ctx.send_file(path, "YouTube")
        await ctx.tree("▶️ YouTube", [ctx.t("done")])
