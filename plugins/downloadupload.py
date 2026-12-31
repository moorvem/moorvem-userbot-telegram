# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Download/upload file — Moorvem Project (referensi pola Ultroid, kode original)."""
from pathlib import Path
from moorvem.config import ROOT
from moorvem.helpers import esc, human_size
from moorvem.plugin_helpers import fetch_bytes, tmp_path


def register(registry, default_category):
    api = registry.plugin_api('downloadupload', 'Official', 'Download/upload file', 'Download/upload files')
    @api.command("download", "Download media reply / URL", "Download replied media / URL", "download [url]")
    async def download(ctx):
        if ctx.args and ctx.args[0].startswith("http"):
            data = await fetch_bytes(ctx.args[0])
            name = ctx.args[0].rstrip("/").split("/")[-1][:60] or "download.bin"
            path = tmp_path(name)
            path.write_bytes(data)
            await ctx.send_file(path, ctx.say("Hasil download", "Downloaded file"))
            await ctx.tree("⬇️ Download", [f"📄 {esc(name)} • {human_size(len(data))}"])
            return
        msg, path = await ctx.download_reply()
        if not path:
            await ctx.tree(ctx.t("reply_media"), [])
            return
        dest = ROOT / "data" / "downloads"
        dest.mkdir(parents=True, exist_ok=True)
        target = dest / Path(path).name
        Path(path).replace(target)
        await ctx.tree("⬇️ Download", [f"📄 {esc(target.name)}",
                                        ctx.say("Tersimpan di server.", "Saved on the server.")])

    @api.command("upload", "Upload file dari folder downloads", "Upload file from downloads folder", "upload <nama>")
    async def upload(ctx):
        if not ctx.args:
            await ctx.tree(ctx.t("no_args"), [])
            return
        folder = (ROOT / "data" / "downloads").resolve()
        target = (folder / Path(ctx.args[0]).name).resolve()
        if folder not in target.parents or not target.exists():
            await ctx.tree(ctx.t("not_found"), [esc(ctx.args[0])])
            return
        await ctx.send_file(target, ctx.say("Hasil upload", "Uploaded file"))
        await ctx.tree("⬆️ Upload", [f"📄 {esc(target.name)}"])
