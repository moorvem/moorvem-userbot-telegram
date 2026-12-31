# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Info/download link X/Twitter — Moorvem Project (referensi pola Ultroid, kode original)."""
import asyncio
from moorvem.helpers import esc
from moorvem.plugin_helpers import tmp_path


def register(registry, default_category):
    api = registry.plugin_api('twitter', 'Official', 'Info/download link X/Twitter', 'X/Twitter link info/download')
    @api.command("twitter", "Download video X/Twitter", "Download X/Twitter video", "twitter <url>", aliases=("xdl",))
    async def twitter(ctx):
        if not ctx.args or not ctx.args[0].startswith("http"):
            await ctx.tree(ctx.t("usage"), [f"<code>{esc(ctx.prefix)}twitter https://x.com/…</code>"])
            return
        await ctx.tree("🐦 Twitter", [ctx.t("processing") + "…"])
        out = tmp_path("twitter-%(id)s.%(ext)s")
        def run():
            import yt_dlp
            with yt_dlp.YoutubeDL({"outtmpl": str(out), "format": "mp4/best",
                                   "max_filesize": 45 * 1024 * 1024, "quiet": True}) as ydl:
                info = ydl.extract_info(ctx.args[0], download=True)
                return ydl.prepare_filename(info)
        path = await asyncio.get_running_loop().run_in_executor(None, run)
        await ctx.send_file(path, "Twitter")
        await ctx.tree("🐦 Twitter", [ctx.t("done")])
