# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Utilitas teks — Moorvem Project (referensi pola Ultroid, kode original)."""
import base64
from moorvem.helpers import esc


def register(registry, default_category):
    api = registry.plugin_api('utilities', 'Official', 'Utilitas teks', 'Text utilities')
    @api.command("b64", "Encode/decode base64", "Base64 encode/decode", "b64 enc|dec <teks>")
    async def b64(ctx):
        if len(ctx.args) < 2:
            await ctx.tree(ctx.t("usage"), [f"<code>{esc(ctx.prefix)}b64 enc teks</code>"])
            return
        text = " ".join(ctx.args[1:])
        if ctx.args[0] == "enc":
            result = base64.b64encode(text.encode()).decode()
        else:
            result = base64.b64decode(text).decode("utf-8", "ignore")
        await ctx.edit(f"<code>{esc(result)}</code>")

    @api.command("reverse", "Balik teks", "Reverse text", "reverse <teks>")
    async def reverse(ctx):
        await ctx.edit(esc(ctx.argstr[::-1]))
