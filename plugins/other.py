# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Quote dan joke lokal — Moorvem Project (referensi pola Ultroid, kode original)."""
import random
from moorvem.helpers import esc


def register(registry, default_category):
    api = registry.plugin_api('other', 'Official', 'Quote dan joke lokal', 'Local quotes and jokes')
    QUOTES = ["Konsisten kecil mengalahkan semangat sesaat.",
              "Selesai lebih baik daripada sempurna yang tertunda.",
              "Small steps every day beat rare big leaps."]

    @api.command("quote", "Quote acak", "Random quote", "quote")
    async def quote(ctx):
        await ctx.tree("💬 Quote", [esc(random.choice(QUOTES))])

    @api.command("joke", "Joke ringan", "Light joke", "joke")
    async def joke(ctx):
        await ctx.tree("😄 Joke", [ctx.say("Kenapa programmer benci gelap? Karena banyak bug.",
                                            "Why do programmers hate the dark? Too many bugs.")])
