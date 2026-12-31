# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Info link Google Drive — Moorvem Project (referensi pola Ultroid, kode original)."""
import re
from moorvem.helpers import esc


def register(registry, default_category):
    api = registry.plugin_api('gdrive', 'Official', 'Info link Google Drive', 'Google Drive link info')
    @api.command("gdrive", "Ambil ID file Drive dari link", "Get Drive file ID from link", "gdrive <link>")
    async def gdrive(ctx):
        match = re.search(r"/d/([\w-]+)|id=([\w-]+)", ctx.argstr)
        if not match:
            await ctx.tree(ctx.t("not_found"), [esc(ctx.argstr or ctx.t("empty"))])
            return
        file_id = match.group(1) or match.group(2)
        await ctx.tree("📁 GDrive", [f"🆔 <code>{esc(file_id)}</code>",
                                      f"⬇️ https://drive.google.com/uc?id={esc(file_id)}&export=download"])
