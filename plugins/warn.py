# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Peringatan user grup — Moorvem Project (referensi pola Ultroid, kode original)."""
from moorvem.helpers import esc
from moorvem.plugin_helpers import label, target_user


def register(registry, default_category):
    api = registry.plugin_api('warn', 'Official', 'Peringatan user grup', 'Group user warnings')
    @api.command("warn", "Beri peringatan user", "Warn a user", "warn [alasan]")
    async def warn(ctx):
        user = await target_user(ctx)
        if not user:
            await ctx.tree(ctx.t("reply_user"), [])
            return
        data = ctx.store.get("warns", {})
        key = f"{ctx.event.chat_id}:{user.id}"
        data[key] = data.get(key, 0) + 1
        ctx.store.set("warns", data)
        await ctx.tree("⚠️ Warn", [f"👤 {esc(label(user))}",
                                    f"⚠️ {data[key]}x",
                                    esc(ctx.argstr)] if ctx.argstr else
                       [f"👤 {esc(label(user))}", f"⚠️ {data[key]}x"])

    @api.command("warns", "Lihat peringatan user", "View user warnings", "warns")
    async def warns(ctx):
        user = await target_user(ctx)
        if not user:
            await ctx.tree(ctx.t("reply_user"), [])
            return
        count = ctx.store.get("warns", {}).get(f"{ctx.event.chat_id}:{user.id}", 0)
        await ctx.tree("⚠️ Warns", [f"👤 {esc(label(user))}", f"⚠️ {count}x"])

    @api.command("resetwarn", "Reset peringatan user", "Reset user warnings", "resetwarn")
    async def resetwarn(ctx):
        user = await target_user(ctx)
        if not user:
            await ctx.tree(ctx.t("reply_user"), [])
            return
        data = ctx.store.get("warns", {})
        data.pop(f"{ctx.event.chat_id}:{user.id}", None)
        ctx.store.set("warns", data)
        await ctx.tree("⚠️ Warns", [f"👤 {esc(label(user))}", "✅ 0x"])
