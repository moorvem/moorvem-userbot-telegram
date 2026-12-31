# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Generator gaya font teks — Moorvem Project (referensi pola Ultroid, kode original)."""
from moorvem.helpers import esc
from moorvem.plugin_helpers import FONT_STYLES


def register(registry, default_category):
    api = registry.plugin_api('fontgen', 'Official', 'Generator gaya font teks', 'Text font style generator')
    @api.command("font", "Gaya font: bold/mono/small/wide", "Font styles: bold/mono/small/wide", "font <gaya> <teks>")
    async def font(ctx):
        if len(ctx.args) < 2 or ctx.args[0] not in FONT_STYLES:
            await ctx.tree(ctx.t("usage"), [f"<code>{esc(ctx.prefix)}font bold teks</code>",
                                             esc(" • ".join(FONT_STYLES))])
            return
        await ctx.edit(esc(FONT_STYLES[ctx.args[0]](" ".join(ctx.args[1:]))))
