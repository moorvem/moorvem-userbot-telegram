# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Teks glitch — Moorvem Project (referensi pola Ultroid, kode original)."""
from moorvem.helpers import esc
from moorvem.plugin_helpers import glitch


def register(registry, default_category):
    api = registry.plugin_api('glitch', 'Official', 'Teks glitch', 'Glitch text')
    @api.command("glitch", "Buat teks glitch", "Make glitch text", "glitch <teks>")
    async def glitch_cmd(ctx):
        await ctx.edit(esc(glitch(ctx.argstr or "Moorvem")))
