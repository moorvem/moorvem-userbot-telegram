# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Kunci/buka izin chat grup — Moorvem Project (referensi pola Ultroid, kode original)."""
from telethon.tl.types import ChatBannedRights
from telethon.tl.functions.messages import EditChatDefaultBannedRightsRequest


def register(registry, default_category):
    api = registry.plugin_api('locks', 'Official', 'Kunci/buka izin chat grup', 'Lock/unlock group permissions')
    async def _set_lock(ctx, locked):
        rights = ChatBannedRights(until_date=None, send_messages=locked,
                                  send_media=locked, send_stickers=locked,
                                  send_gifs=locked, send_polls=locked)
        chat = await ctx.event.get_input_chat()
        await ctx.client(EditChatDefaultBannedRightsRequest(peer=chat, banned_rights=rights))
        await ctx.tree("🔒 Lock" if locked else "🔓 Unlock", [ctx.t("done")])

    @api.command("lock", "Kunci chat grup", "Lock group chat", "lock")
    async def lock(ctx):
        await _set_lock(ctx, True)

    @api.command("unlock", "Buka kunci chat grup", "Unlock group chat", "unlock")
    async def unlock(ctx):
        await _set_lock(ctx, False)
