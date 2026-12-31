# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Ulangi teks — Moorvem Project (referensi pola Ultroid, kode original)."""
from moorvem.helpers import esc


def register(registry, default_category):
    api = registry.plugin_api('echo', 'Official', 'Ulangi teks', 'Repeat text')
    @api.command("echo", "Ulangi teks", "Repeat text", "echo <teks>")
    async def echo(ctx):
        await ctx.edit(esc(ctx.argstr or ctx.t("empty")))
