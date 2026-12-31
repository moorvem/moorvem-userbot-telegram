# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Waktu dan uptime — Moorvem Project (referensi pola Ultroid, kode original)."""
from datetime import datetime
from moorvem.helpers import esc


def register(registry, default_category):
    api = registry.plugin_api('tools', 'Official', 'Waktu dan uptime', 'Time and uptime')
    @api.command("time", "Waktu server", "Server time", "time", aliases=("date",))
    async def time_cmd(ctx):
        await ctx.tree("🕐 Time", [esc(datetime.now().strftime("%Y-%m-%d %H:%M:%S"))])

    @api.command("uptime", "Uptime userbot", "Userbot uptime", "uptime")
    async def uptime(ctx):
        await ctx.tree("⏱ Uptime", [ctx.app.uptime()])
