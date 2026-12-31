# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Variabel tersimpan (rahasia disamarkan) — Moorvem Project (referensi pola Ultroid, kode original)."""
from moorvem.helpers import esc


def register(registry, default_category):
    api = registry.plugin_api('variables', 'Owner', 'Variabel tersimpan (rahasia disamarkan)', 'Stored variables (secrets masked)')
    @api.command("var", "Variabel: set/get/list/del", "Variables: set/get/list/del", "var set|get|list|del [nama] [isi]")
    async def var(ctx):
        data = ctx.store.get("vars", {})
        action = ctx.args[0].lower() if ctx.args else "list"
        if action == "set" and len(ctx.args) >= 3:
            data[ctx.args[1]] = " ".join(ctx.args[2:])
            ctx.store.set("vars", data)
            await ctx.tree("🔧 Var", [f"✅ {esc(ctx.args[1])} {ctx.t('saved')}"])
        elif action == "get" and len(ctx.args) >= 2:
            value = data.get(ctx.args[1], ctx.t("empty"))
            if any(s in ctx.args[1].lower() for s in ("key", "token", "secret", "pass")):
                value = "••••••"
            await ctx.tree("🔧 Var", [f"<code>{esc(ctx.args[1])}</code> = {esc(value)}"])
        elif action == "del" and len(ctx.args) >= 2:
            data.pop(ctx.args[1], None)
            ctx.store.set("vars", data)
            await ctx.tree("🔧 Var", [f"🗑 {esc(ctx.args[1])} {ctx.t('deleted')}"])
        else:
            await ctx.tree("🔧 Var", [esc(", ".join(sorted(data)) or ctx.t("empty"))])
