# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Hitung kata dan kamus — Moorvem Project (referensi pola Ultroid, kode original)."""
import urllib.parse
from moorvem.helpers import esc
from moorvem.plugin_helpers import fetch_json


def register(registry, default_category):
    api = registry.plugin_api('words', 'Official', 'Hitung kata dan kamus', 'Word count and dictionary')
    @api.command("words", "Hitung kata teks reply", "Count replied words", "words")
    async def words(ctx):
        msg = await ctx.reply_msg()
        text = (msg.raw_text if msg else "") or ctx.argstr
        await ctx.tree("🔤 Words", [f"🔤 {len(text.split())} " + ctx.say("kata", "words"),
                                     f"✏️ {len(text)} " + ctx.say("karakter", "characters")])

    @api.command("define", "Definisi kata Inggris", "English word definition", "define <word>")
    async def define(ctx):
        if not ctx.args:
            await ctx.tree(ctx.t("no_args"), [])
            return
        data = await fetch_json("https://api.dictionaryapi.dev/api/v2/entries/en/"
                                + urllib.parse.quote(ctx.args[0]))
        meaning = data[0]["meanings"][0]
        await ctx.tree(f"📖 {esc(ctx.args[0])}",
                       [esc(meaning["definitions"][0]["definition"][:600])])
