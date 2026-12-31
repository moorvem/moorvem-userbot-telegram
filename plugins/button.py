# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Buat tombol link lewat inline — Moorvem Project (referensi pola Ultroid, kode original)."""
from moorvem.helpers import esc


def register(registry, default_category):
    api = registry.plugin_api('button', 'Inline', 'Buat tombol link lewat inline', 'Create link buttons via inline')
    @api.command("button", "Format tombol link", "Link button format", "button <teks>|<label>|<url>")
    async def button(ctx):
        parts = [p.strip() for p in ctx.argstr.split("|")]
        if len(parts) != 3 or not parts[2].startswith("http"):
            await ctx.tree(ctx.t("usage"), [f"<code>{esc(ctx.prefix)}button teks|label|https://…</code>"])
            return
        await ctx.tree("🔘 Button", [esc(parts[0]),
                                     f'<a href="{esc(parts[2])}">{esc(parts[1])}</a>'])
