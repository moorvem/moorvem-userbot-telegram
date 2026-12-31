# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Database key-value lokal — Moorvem Project (referensi pola Ultroid, kode original)."""
from moorvem.helpers import esc


def register(registry, default_category):
    api = registry.plugin_api('database', 'Owner', 'Database key-value lokal', 'Local key-value database')
    @api.command("db", "Simpan/ambil data lokal", "Store/read local data", "db set|get|del|list [key] [value]")
    async def db(ctx):
        data = ctx.store.get("kv", {})
        action = ctx.args[0].lower() if ctx.args else "list"
        if action == "set" and len(ctx.args) >= 3:
            data[ctx.args[1]] = " ".join(ctx.args[2:])
            ctx.store.set("kv", data)
            await ctx.tree("🗄 DB", [f"✅ {esc(ctx.args[1])} {ctx.t('saved')}"])
        elif action == "get" and len(ctx.args) >= 2:
            await ctx.tree("🗄 DB", [f"<code>{esc(ctx.args[1])}</code> = {esc(data.get(ctx.args[1], ctx.t('empty')))}"])
        elif action == "del" and len(ctx.args) >= 2:
            data.pop(ctx.args[1], None)
            ctx.store.set("kv", data)
            await ctx.tree("🗄 DB", [f"🗑 {esc(ctx.args[1])} {ctx.t('deleted')}"])
        else:
            await ctx.tree("🗄 DB", [esc(", ".join(sorted(data)) or ctx.t("empty"))])
