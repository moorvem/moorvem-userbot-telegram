# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Snippet teks cepat — Moorvem Project (referensi pola Ultroid, kode original)."""
from moorvem.helpers import esc


def register(registry, default_category):
    api = registry.plugin_api('snips', 'Official', 'Snippet teks cepat', 'Quick text snippets')
    @api.command("snip", "Snippet: add/list/del/get", "Snippets: add/list/del/get", "snip add|list|del|get [nama] [isi]")
    async def snip(ctx):
        data = ctx.store.get("snips", {})
        action = ctx.args[0].lower() if ctx.args else "list"
        if action == "add" and len(ctx.args) >= 3:
            data[ctx.args[1]] = " ".join(ctx.args[2:])
            ctx.store.set("snips", data)
            await ctx.tree("✂️ Snips", [f"✅ {esc(ctx.args[1])} {ctx.t('saved')}"])
        elif action == "del" and len(ctx.args) >= 2:
            data.pop(ctx.args[1], None)
            ctx.store.set("snips", data)
            await ctx.tree("✂️ Snips", [f"🗑 {esc(ctx.args[1])} {ctx.t('deleted')}"])
        elif action == "get" and len(ctx.args) >= 2:
            await ctx.edit(esc(data.get(ctx.args[1], ctx.t("empty"))))
        else:
            await ctx.tree("✂️ Snips", [esc(", ".join(sorted(data)) or ctx.t("empty"))])
