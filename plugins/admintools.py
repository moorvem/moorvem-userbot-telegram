# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Alat admin grup sendiri — Moorvem Project (referensi pola Ultroid, kode original)."""
from moorvem.helpers import esc
from moorvem.plugin_helpers import label, target_user


def register(registry, default_category):
    api = registry.plugin_api('admintools', 'Official', 'Alat admin grup sendiri', 'Own-group admin tools')
    @api.command("pin", "Pin pesan yang di-reply", "Pin replied message", "pin")
    async def pin(ctx):
        msg = await ctx.reply_msg()
        if not msg:
            await ctx.tree(ctx.t("reply_user"), [])
            return
        await ctx.client.pin_message(ctx.event.chat_id, msg.id)
        await ctx.tree("📌 Pin", [ctx.t("done")])

    @api.command("unpin", "Lepas pin", "Unpin message", "unpin")
    async def unpin(ctx):
        msg = await ctx.reply_msg()
        await ctx.client.unpin_message(ctx.event.chat_id, msg.id if msg else None)
        await ctx.tree("📌 Unpin", [ctx.t("done")])

    @api.command("promote", "Jadikan admin (reply user)", "Promote replied user to admin", "promote [jabatan]")
    async def promote(ctx):
        user = await target_user(ctx)
        if not user:
            await ctx.tree(ctx.t("reply_user"), [])
            return
        await ctx.client.edit_admin(ctx.event.chat_id, user, is_admin=True,
                                    title=ctx.argstr[:16] or None)
        await ctx.tree("👑 Promote", [f"👤 {esc(label(user))}"])

    @api.command("demote", "Turunkan admin (reply user)", "Demote replied admin", "demote")
    async def demote(ctx):
        user = await target_user(ctx)
        if not user:
            await ctx.tree(ctx.t("reply_user"), [])
            return
        await ctx.client.edit_admin(ctx.event.chat_id, user, is_admin=False)
        await ctx.tree("👑 Demote", [f"👤 {esc(label(user))}"])

    @api.command("kick", "Keluarkan satu user (reply)", "Kick one replied user", "kick")
    async def kick(ctx):
        user = await target_user(ctx)
        if not user:
            await ctx.tree(ctx.t("reply_user"), [])
            return
        await ctx.client.kick_participant(ctx.event.chat_id, user)
        await ctx.tree("🚪 Kick", [f"👤 {esc(label(user))}"])

    @api.command("ban", "Ban satu user (reply)", "Ban one replied user", "ban")
    async def ban(ctx):
        user = await target_user(ctx)
        if not user:
            await ctx.tree(ctx.t("reply_user"), [])
            return
        await ctx.client.edit_permissions(ctx.event.chat_id, user, view_messages=False)
        await ctx.tree("🚫 Ban", [f"👤 {esc(label(user))}"])

    @api.command("unban", "Lepas ban satu user", "Unban one user", "unban")
    async def unban(ctx):
        user = await target_user(ctx)
        if not user:
            await ctx.tree(ctx.t("reply_user"), [])
            return
        await ctx.client.edit_permissions(ctx.event.chat_id, user, view_messages=True)
        await ctx.tree("✅ Unban", [f"👤 {esc(label(user))}"])
