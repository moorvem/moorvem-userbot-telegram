# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Daftar chat terakhir — Moorvem Project (referensi pola Ultroid, kode original)."""
from moorvem.helpers import esc


def register(registry, default_category):
    api = registry.plugin_api('chats', 'Official', 'Daftar chat terakhir', 'Recent chats list')
    @api.command("chats", "10 chat terakhir", "Last 10 chats", "chats")
    async def chats(ctx):
        lines = []
        async for dialog in ctx.client.iter_dialogs(limit=10):
            lines.append(f"💬 {esc(dialog.name or dialog.id)}")
        await ctx.tree("💬 Chats", lines or [ctx.t("empty")])
