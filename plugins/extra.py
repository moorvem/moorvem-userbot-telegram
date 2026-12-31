# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Alat seru kecil — Moorvem Project (referensi pola Ultroid, kode original)."""
import random
from moorvem.helpers import esc


def register(registry, default_category):
    api = registry.plugin_api('extra', 'Official', 'Alat seru kecil', 'Small fun tools')
    @api.command("coin", "Lempar koin", "Flip a coin", "coin")
    async def coin(ctx):
        await ctx.tree("🪙 Coin", [random.choice(["Heads", "Tails"])])

    @api.command("dice", "Lempar dadu", "Roll a dice", "dice")
    async def dice(ctx):
        await ctx.tree("🎲 Dice", [str(random.randint(1, 6))])

    @api.command("choose", "Pilih acak dari opsi", "Pick random option", "choose a|b|c")
    async def choose(ctx):
        options = [x.strip() for x in ctx.argstr.split("|") if x.strip()]
        await ctx.tree("🎯 Choose", [esc(random.choice(options) if options else ctx.t("empty"))])
