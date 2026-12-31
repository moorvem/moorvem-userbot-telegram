# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Ringkas teks lokal tanpa API luar — Moorvem Project (referensi pola Ultroid, kode original)."""
import re
from moorvem.helpers import esc


def register(registry, default_category):
    api = registry.plugin_api('aiwrapper', 'Official', 'Ringkas teks lokal tanpa API luar', 'Local text summary, no external API')
    @api.command("summarize", "Ringkas teks yang di-reply", "Summarize replied text", "summarize", aliases=("ai", "ringkas"))
    async def summarize(ctx):
        msg = await ctx.reply_msg()
        text = (msg.raw_text if msg else "") or ctx.argstr
        if not text:
            await ctx.tree(ctx.t("no_args"), [])
            return
        sentences = re.split(r"(?<=[.!?])\s+", text.strip())
        summary = " ".join(sentences[:3])[:600]
        await ctx.tree("✨ " + ctx.say("Ringkasan lokal", "Local summary"), [esc(summary)])
