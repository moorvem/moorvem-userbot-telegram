# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Tulis teks jadi file — Moorvem Project (referensi pola Ultroid, kode original)."""
from moorvem.plugin_helpers import tmp_path


def register(registry, default_category):
    api = registry.plugin_api('writer', 'Official', 'Tulis teks jadi file', 'Write text to file')
    @api.command("write", "Teks jadi file .txt", "Text to .txt file", "write <teks>")
    async def write(ctx):
        path = tmp_path("moorvem.txt")
        path.write_text(ctx.argstr + "\n", encoding="utf-8")
        await ctx.send_file(path, "Writer")
        await ctx.tree("✍️ Writer", [ctx.t("done")])
