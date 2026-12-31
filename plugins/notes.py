# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Catatan tersimpan — Moorvem Project (referensi pola Ultroid, kode original)."""
from moorvem.helpers import esc


def register(registry, default_category):
    api = registry.plugin_api('notes', 'Official', 'Catatan tersimpan', 'Saved notes')
    @api.command("notes", "Catatan: add/list/del/get", "Notes: add/list/del/get", "notes add|list|del|get [nama] [isi]", aliases=("note",))
    async def notes(ctx):
        data = ctx.store.get("notes", {})
        action = ctx.args[0].lower() if ctx.args else "list"
        if action == "add" and len(ctx.args) >= 3:
            data[ctx.args[1]] = " ".join(ctx.args[2:])
            ctx.store.set("notes", data)
            await ctx.tree("📝 Notes", [f"✅ {esc(ctx.args[1])} {ctx.t('saved')}"])
        elif action == "del" and len(ctx.args) >= 2:
            data.pop(ctx.args[1], None)
            ctx.store.set("notes", data)
            await ctx.tree("📝 Notes", [f"🗑 {esc(ctx.args[1])} {ctx.t('deleted')}"])
        elif action == "get" and len(ctx.args) >= 2:
            await ctx.tree(f"📝 {esc(ctx.args[1])}", [esc(data.get(ctx.args[1], ctx.t("empty")))])
        else:
            await ctx.tree("📝 Notes", [esc(", ".join(sorted(data)) or ctx.t("empty"))])
