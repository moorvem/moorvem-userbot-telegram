# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Teks cantik unicode — Moorvem Project (referensi pola Ultroid, kode original)."""
from moorvem.helpers import esc
from moorvem.plugin_helpers import fancy


def register(registry, default_category):
    api = registry.plugin_api('beautify', 'Official', 'Teks cantik unicode', 'Fancy unicode text')
    @api.command("beautify", "Buat teks cantik", "Beautify text", "beautify <teks>")
    async def beautify(ctx):
        if not ctx.argstr:
            await ctx.tree(ctx.t("no_args"), [])
            return
        await ctx.edit(esc(fancy(ctx.argstr)))
