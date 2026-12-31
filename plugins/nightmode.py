# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Mode malam grup (tutup/buka chat) — Moorvem Project (referensi pola Ultroid, kode original)."""
from telethon.tl.types import ChatBannedRights
from telethon.tl.functions.messages import EditChatDefaultBannedRightsRequest


def register(registry, default_category):
    api = registry.plugin_api('nightmode', 'Official', 'Mode malam grup (tutup/buka chat)', 'Group night mode (close/open chat)')
    @api.command("nightmode", "Tutup/buka chat grup", "Close/open group chat", "nightmode on|off")
    async def nightmode(ctx):
        on = bool(ctx.args and ctx.args[0].lower() == "on")
        rights = ChatBannedRights(until_date=None, send_messages=on)
        chat = await ctx.event.get_input_chat()
        await ctx.client(EditChatDefaultBannedRightsRequest(peer=chat, banned_rights=rights))
        await ctx.tree("🌙 Nightmode", [f"⚙️ {'ON' if on else 'OFF'}"])
