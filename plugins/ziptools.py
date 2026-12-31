# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Zip/unzip file reply — Moorvem Project (referensi pola Ultroid, kode original)."""
import zipfile
from pathlib import Path
from moorvem.helpers import esc
from moorvem.plugin_helpers import tmp_path


def register(registry, default_category):
    api = registry.plugin_api('ziptools', 'Official', 'Zip/unzip file reply', 'Zip/unzip replied file')
    @api.command("zip", "Zip file reply", "Zip replied file", "zip")
    async def zip_cmd(ctx):
        msg, path = await ctx.download_reply()
        if not path:
            await ctx.tree(ctx.t("reply_media"), [])
            return
        out = tmp_path("moorvem.zip")
        with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zf:
            zf.write(path, Path(path).name)
        await ctx.send_file(out, "ZIP")
        await ctx.tree("🗜 ZIP", [ctx.t("done")])
        Path(path).unlink(missing_ok=True)

    @api.command("unzip", "Daftar isi zip reply", "List replied zip contents", "unzip")
    async def unzip(ctx):
        msg, path = await ctx.download_reply()
        if not path:
            await ctx.tree(ctx.t("reply_media"), [])
            return
        try:
            with zipfile.ZipFile(path) as zf:
                names = zf.namelist()[:30]
            await ctx.tree("🗜 ZIP", [esc(", ".join(names) or ctx.t("empty"))])
        finally:
            Path(path).unlink(missing_ok=True)
