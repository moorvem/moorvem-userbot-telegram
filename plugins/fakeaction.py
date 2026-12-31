# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Aksi chat pilihan — Moorvem Project (referensi pola Ultroid, kode original)."""
import asyncio
from moorvem.helpers import esc


def register(registry, default_category):
    api = registry.plugin_api('fakeaction', 'Official', 'Aksi chat pilihan', 'Chosen chat action')
    @api.command("action", "Tampilkan aksi chat", "Show chat action", "action typing|record|upload")
    async def action(ctx):
        kinds = {"typing": "typing", "record": "record-audio", "upload": "document"}
        kind = kinds.get(ctx.args[0].lower() if ctx.args else "typing", "typing")
        await ctx.event.delete()
        async with ctx.client.action(ctx.event.chat_id, kind):
            await asyncio.sleep(3)
