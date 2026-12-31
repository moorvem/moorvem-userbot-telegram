# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Menu inline bot assistant — Moorvem Project (referensi pola Ultroid, kode original)."""
from moorvem.helpers import esc


def register(registry, default_category):
    api = registry.plugin_api('inline', 'Inline', 'Menu inline bot assistant', 'Assistant bot inline menus')
    @api.command("settings", "Pengaturan inline bahasa/prefix", "Inline language/prefix settings", "settings")
    async def settings(ctx):
        if await ctx.app.send_inline(ctx.event, "settings"):
            return
        await ctx.edit(ctx.app.settings_text())

    @api.command("lang", "Ganti bahasa Indonesia/English", "Switch Indonesia/English", "lang [id|en]")
    async def lang(ctx):
        if ctx.args and ctx.args[0] in ("id", "en"):
            await ctx.app.apply_language(ctx.args[0])
            await ctx.edit(ctx.app.settings_text())
            return
        if await ctx.app.send_inline(ctx.event, "lang"):
            return
        await ctx.edit(ctx.app.settings_text())

    @api.command("prefix", "Pilih prefix perintah", "Choose command prefix", "prefix [simbol]", aliases=("setprefix",))
    async def prefix(ctx):
        if ctx.args and 1 <= len(ctx.args[0]) <= 2:
            await ctx.app.apply_prefix(ctx.args[0])
            await ctx.edit(ctx.app.settings_text())
            return
        if await ctx.app.send_inline(ctx.event, "prefix"):
            return
        await ctx.edit(ctx.app.settings_text())
