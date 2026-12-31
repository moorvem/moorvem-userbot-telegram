# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Aksi chat: typing/upload — Moorvem Project (referensi pola Ultroid, kode original)."""
import asyncio
from moorvem.helpers import esc


def register(registry, default_category):
    api = registry.plugin_api('chatactions', 'Official', 'Aksi chat: typing/upload', 'Chat actions: typing/upload')
    @api.command("typing", "Tampilkan typing sebentar", "Show typing briefly", "typing [detik]")
    async def typing(ctx):
        seconds = min(int(ctx.args[0]) if ctx.args and ctx.args[0].isdigit() else 3, 10)
        await ctx.event.delete()
        async with ctx.client.action(ctx.event.chat_id, "typing"):
            await asyncio.sleep(seconds)

    @api.command("uploading", "Tampilkan uploading sebentar", "Show uploading briefly", "uploading [detik]")
    async def uploading(ctx):
        seconds = min(int(ctx.args[0]) if ctx.args and ctx.args[0].isdigit() else 3, 10)
        await ctx.event.delete()
        async with ctx.client.action(ctx.event.chat_id, "document"):
            await asyncio.sleep(seconds)
