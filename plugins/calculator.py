# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Kalkulator aman — Moorvem Project (referensi pola Ultroid, kode original)."""
from moorvem.helpers import esc
from moorvem.plugin_helpers import safe_calc


def register(registry, default_category):
    api = registry.plugin_api('calculator', 'Official', 'Kalkulator aman', 'Safe calculator')
    @api.command("calc", "Hitung ekspresi", "Calculate expression", "calc <ekspresi>")
    async def calc(ctx):
        if not ctx.argstr:
            await ctx.tree(ctx.t("no_args"), [])
            return
        result = safe_calc(ctx.argstr)
        await ctx.tree("🧮 Calc", [f"<code>{esc(ctx.argstr)} = {esc(result)}</code>"])
