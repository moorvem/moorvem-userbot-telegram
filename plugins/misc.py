# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""ID dan info chat — Moorvem Project (referensi pola Ultroid, kode original)."""
from moorvem.helpers import esc
from moorvem.plugin_helpers import label


def register(registry, default_category):
    api = registry.plugin_api('misc', 'Official', 'ID dan info chat', 'IDs and chat info')
    @api.command("id", "ID chat/user", "Chat/user IDs", "id")
    async def id_cmd(ctx):
        lines = [f"💬 Chat: <code>{ctx.event.chat_id}</code>"]
        msg = await ctx.reply_msg()
        if msg and msg.sender_id:
            lines.append(f"👤 User: <code>{msg.sender_id}</code>")
        await ctx.tree("🆔 ID", lines)

    @api.command("chatinfo", "Info chat ini", "This chat info", "chatinfo")
    async def chatinfo(ctx):
        chat = await ctx.event.get_chat()
        lines = [f"💬 {esc(label(chat))}", f"🆔 <code>{ctx.event.chat_id}</code>"]
        if getattr(chat, "participants_count", None):
            lines.append(f"👥 {chat.participants_count}")
        await ctx.tree("💬 Chat", lines)
