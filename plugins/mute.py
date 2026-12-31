# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Mute/unmute satu user — Moorvem Project (referensi pola Ultroid, kode original)."""
from moorvem.helpers import esc
from moorvem.plugin_helpers import label, target_user


def register(registry, default_category):
    api = registry.plugin_api('mute', 'Official', 'Mute/unmute satu user', 'Mute/unmute one user')
    @api.command("mute", "Mute satu user (reply)", "Mute one user (reply)", "mute")
    async def mute(ctx):
        user = await target_user(ctx)
        if not user:
            await ctx.tree(ctx.t("reply_user"), [])
            return
        await ctx.client.edit_permissions(ctx.event.chat_id, user, send_messages=False)
        await ctx.tree("🔇 Mute", [f"👤 {esc(label(user))}"])

    @api.command("unmute", "Unmute satu user", "Unmute one user", "unmute")
    async def unmute(ctx):
        user = await target_user(ctx)
        if not user:
            await ctx.tree(ctx.t("reply_user"), [])
            return
        await ctx.client.edit_permissions(ctx.event.chat_id, user, send_messages=True)
        await ctx.tree("🔊 Unmute", [f"👤 {esc(label(user))}"])
